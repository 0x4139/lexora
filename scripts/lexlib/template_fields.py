"""Which profile fields a template uses, and under which conditions.

``jinja2.meta.find_undeclared_variables`` only yields top-level names (``company``),
so this module walks the Jinja2 AST itself and reports full dotted paths:

- ``{{ company.legal_name }}``                 -> ``company.legal_name``
- ``{% for p in processors %}{{ p.name }}``    -> ``processors`` (a list) and ``processors[].name``
- ``{% set d = returns.period_days | default(14) %}{{ d }}`` -> ``returns.period_days``

Every reference carries the conditions that guard it (enclosing ``if`` tests, negated
for ``else`` branches, plus "the list is non-empty" for loop bodies), as a small
expression tree that :func:`evaluate` can check against what is already known.
That is how intake skips e.g. returns questions when ``business.b2c`` is known false.

Expression trees are tuples:
``("field", path)``, ``("const", value)``, ``("not", e)``, ``("and", a, b)``,
``("or", a, b)``, ``("cmp", op, a, b)``, ``("default", e, fallback)``, ``("nonempty", path)``.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable

from jinja2 import Environment, nodes

_ENV = Environment()
UNKNOWN = None  # third truth value: "can't tell yet"

Expr = tuple


@dataclass
class Ref:
    path: str  # dotted; list items as "processors[].name"
    guards: tuple[Expr, ...] = ()
    is_list: bool = False  # iterated by a for loop
    in_test: bool = False  # appears in an if/elif test
    has_fallback: bool = False  # wrapped in `| default(...)`
    template_default: Any = None  # constant default from `| default(<const>)`


@dataclass
class TemplateFields:
    refs: list[Ref] = field(default_factory=list)

    def paths(self) -> set[str]:
        return {r.path for r in self.refs}


class _Unsupported(Exception):
    pass


class _Walker:
    def __init__(self) -> None:
        self.refs: list[Ref] = []

    # --- expressions -> dotted paths -------------------------------------------------

    def _path(self, node: nodes.Node, scope: dict[str, Any]) -> str | None:
        """Dotted path for a Name/Getattr/Getitem chain, or None if it is not a profile path."""
        parts: list[str] = []
        while True:
            if isinstance(node, nodes.Getattr):
                parts.append(node.attr)
                node = node.node
            elif isinstance(node, nodes.Getitem) and isinstance(node.arg, nodes.Const) and isinstance(node.arg.value, str):
                parts.append(node.arg.value)
                node = node.node
            else:
                break
        if not isinstance(node, nodes.Name):
            return None
        root = node.name
        if root == "loop":
            return None
        bound = scope.get(root)
        if isinstance(bound, str):  # loop variable -> "<list>[]"
            base = bound
        elif bound is not None:  # `set` alias -> resolved separately
            return None
        else:
            base = root
        return ".".join([base, *reversed(parts)]) if parts else base

    def expr(self, node: nodes.Node, scope: dict[str, Any]) -> Expr:
        """Convert a test expression to the small tree used by evaluate()."""
        if isinstance(node, (nodes.Name, nodes.Getattr, nodes.Getitem)):
            if isinstance(node, nodes.Name) and isinstance(scope.get(node.name), tuple):
                return scope[node.name]  # set alias
            path = self._path(node, scope)
            return ("field", path) if path else ("const", UNKNOWN)
        if isinstance(node, nodes.Const):
            return ("const", node.value)
        if isinstance(node, nodes.Not):
            return ("not", self.expr(node.node, scope))
        if isinstance(node, nodes.And):
            return ("and", self.expr(node.left, scope), self.expr(node.right, scope))
        if isinstance(node, nodes.Or):
            return ("or", self.expr(node.left, scope), self.expr(node.right, scope))
        if isinstance(node, nodes.Compare) and len(node.ops) == 1:
            return ("cmp", node.ops[0].op, self.expr(node.expr, scope), self.expr(node.ops[0].expr, scope))
        if isinstance(node, nodes.Filter) and node.name == "default" and node.node is not None:
            fb = self.expr(node.args[0], scope) if node.args else ("const", "")
            return ("default", self.expr(node.node, scope), fb)
        return ("const", UNKNOWN)

    # --- recording ------------------------------------------------------------------

    def record(self, node: nodes.Node, scope: dict[str, Any], guards: tuple[Expr, ...], in_test: bool = False,
               fallback: bool = False, tdefault: Any = None) -> None:
        """Record every profile path referenced anywhere inside an expression node."""
        if isinstance(node, (nodes.Name, nodes.Getattr, nodes.Getitem)):
            if isinstance(node, nodes.Name) and isinstance(scope.get(node.name), tuple):
                alias = scope[node.name]
                for path, fb, td in _alias_fields(alias):
                    self.refs.append(Ref(path, guards, in_test=in_test, has_fallback=fb or fallback,
                                         template_default=td if td is not None else tdefault))
                return
            path = self._path(node, scope)
            if path:
                self.refs.append(Ref(path, guards, in_test=in_test, has_fallback=fallback, template_default=tdefault))
                return
        if isinstance(node, nodes.Filter) and node.name == "default" and node.node is not None:
            const = node.args[0].value if node.args and isinstance(node.args[0], nodes.Const) else None
            self.record(node.node, scope, guards, in_test, fallback=True, tdefault=const)
            for a in node.args:
                self.record(a, scope, guards, in_test, fallback)
            return
        for child in node.iter_child_nodes():
            self.record(child, scope, guards, in_test, fallback, tdefault)

    # --- statements -----------------------------------------------------------------

    def walk(self, body: list[nodes.Node], scope: dict[str, Any], guards: tuple[Expr, ...]) -> None:
        scope = dict(scope)
        for node in body:
            if isinstance(node, nodes.Output):
                for child in node.nodes:
                    if not isinstance(child, nodes.TemplateData):
                        self.record(child, scope, guards)
            elif isinstance(node, nodes.If):
                self._if(node, scope, guards)
            elif isinstance(node, nodes.For):
                self._for(node, scope, guards)
            elif isinstance(node, nodes.Assign) and isinstance(node.target, nodes.Name):
                self.record(node.node, scope, guards)
                scope[node.target.name] = self.expr(node.node, scope)
            else:
                for child in node.iter_child_nodes():
                    if isinstance(child, nodes.Stmt):
                        self.walk([child], scope, guards)
                    elif isinstance(child, nodes.Expr):
                        self.record(child, scope, guards)

    def _if(self, node: nodes.If, scope: dict[str, Any], guards: tuple[Expr, ...]) -> None:
        negated: list[Expr] = []
        branches = [(node.test, node.body), *((e.test, e.body) for e in node.elif_)]
        for test, body in branches:
            g = guards + tuple(("not", n) for n in negated)
            self.record(test, scope, g, in_test=True)
            cond = self.expr(test, scope)
            self.walk(body, scope, g + (cond,))
            negated.append(cond)
        if node.else_:
            self.walk(node.else_, scope, guards + tuple(("not", n) for n in negated))

    def _for(self, node: nodes.For, scope: dict[str, Any], guards: tuple[Expr, ...]) -> None:
        list_path = self._path(node.iter, scope)
        if list_path is None:
            self.record(node.iter, scope, guards)
            self.walk(node.body, scope, guards)
            return
        self.refs.append(Ref(list_path, guards, is_list=True))
        inner = dict(scope)
        if isinstance(node.target, nodes.Name):
            inner[node.target.name] = f"{list_path}[]"
        body_guards = guards + (("nonempty", list_path),)
        if node.test is not None:
            self.record(node.test, inner, body_guards, in_test=True)
        self.walk(node.body, inner, body_guards)
        if node.else_:
            self.walk(node.else_, scope, guards + (("not", ("nonempty", list_path)),))


def _alias_fields(e: Expr) -> list[tuple[str, bool, Any]]:
    """Fields inside a `set` alias expression, with (has_fallback, template default)."""
    kind = e[0]
    if kind == "field":
        return [(e[1], False, None)]
    if kind == "default":
        fb = e[2]
        out = [(p, True, fb[1] if fb[0] == "const" else None) for p, _, _ in _alias_fields(e[1])]
        return out + _alias_fields(fb)
    if kind in ("not",):
        return _alias_fields(e[1])
    if kind in ("and", "or"):
        return _alias_fields(e[1]) + _alias_fields(e[2])
    if kind == "cmp":
        return _alias_fields(e[2]) + _alias_fields(e[3])
    return []


def extract(source: str) -> TemplateFields:
    """All profile references in a template body (front matter already stripped)."""
    w = _Walker()
    w.walk(_ENV.parse(source).body, {}, ())
    return TemplateFields(w.refs)


def condition(text: str) -> Expr:
    """Parse a Jinja test expression (``business.marketplace and not company.small_enterprise``)."""
    test = _ENV.parse("{% if " + text + " %}{% endif %}").body[0].test
    return _Walker().expr(test, {})


def extract_file(path: Path) -> TemplateFields:
    from .templating import read_template

    return extract(read_template(path).body)


# --- evaluation --------------------------------------------------------------------


def evaluate(e: Expr, lookup: Callable[[str], tuple[bool, Any]]) -> Any:
    """Three-valued evaluation: True / False / UNKNOWN (None).

    ``lookup(path)`` returns ``(known, value)``. A known-but-absent field (e.g. skipped by
    the user) should be reported as ``(True, None)``: the renderer sees it as falsy.
    """
    kind = e[0]
    if kind == "const":
        return e[1]
    if kind == "field":
        if e[1].split(".", 1)[0].endswith("[]") or "[]" in e[1]:
            return UNKNOWN  # per-item fields: can't decide for the whole template
        known, value = lookup(e[1])
        return value if known else UNKNOWN
    if kind == "nonempty":
        known, value = lookup(e[1])
        return bool(value) if known else UNKNOWN
    if kind == "default":
        v = _value(e[1], lookup)
        if v is _MISSING:
            return evaluate(e[2], lookup)
        return v
    if kind == "not":
        v = truth(evaluate(e[1], lookup))
        return UNKNOWN if v is UNKNOWN else not v
    if kind == "and":
        a, b = truth(evaluate(e[1], lookup)), truth(evaluate(e[2], lookup))
        if a is False or b is False:
            return False
        return True if a and b else UNKNOWN
    if kind == "or":
        a, b = truth(evaluate(e[1], lookup)), truth(evaluate(e[2], lookup))
        if a is True or b is True:
            return True
        return False if a is False and b is False else UNKNOWN
    if kind == "cmp":
        a, b = evaluate(e[2], lookup), evaluate(e[3], lookup)
        if a is UNKNOWN or b is UNKNOWN:
            return UNKNOWN
        try:
            return _CMP[e[1]](a, b)
        except (TypeError, KeyError):
            return UNKNOWN
    return UNKNOWN


_MISSING = object()


def _value(e: Expr, lookup: Callable[[str], tuple[bool, Any]]) -> Any:
    """Like evaluate, but distinguishes 'known to be absent' (_MISSING) for `default`."""
    if e[0] == "field" and "[]" not in e[1]:
        known, value = lookup(e[1])
        if not known:
            return UNKNOWN
        return _MISSING if value is None else value
    return evaluate(e, lookup)


def truth(v: Any) -> Any:
    return UNKNOWN if v is UNKNOWN else bool(v)


_CMP = {
    "eq": lambda a, b: a == b,
    "ne": lambda a, b: a != b,
    "gt": lambda a, b: a > b,
    "gteq": lambda a, b: a >= b,
    "lt": lambda a, b: a < b,
    "lteq": lambda a, b: a <= b,
    "in": lambda a, b: a in b,
    "notin": lambda a, b: a not in b,
}


def to_text(e: Expr) -> str:
    """Readable form of a guard, for the agent (``business.b2c and not dpo.appointed``)."""
    kind = e[0]
    if kind == "field":
        return e[1]
    if kind == "const":
        return repr(e[1])
    if kind == "nonempty":
        return e[1]
    if kind == "not":
        return f"not {_paren(e[1])}"
    if kind in ("and", "or"):
        return f"{_paren(e[1])} {kind} {_paren(e[2])}"
    if kind == "cmp":
        ops = {"eq": "==", "ne": "!=", "gt": ">", "gteq": ">=", "lt": "<", "lteq": "<=", "in": "in", "notin": "not in"}
        return f"{to_text(e[2])} {ops.get(e[1], e[1])} {to_text(e[3])}"
    if kind == "default":
        return f"{to_text(e[1])} | default({to_text(e[2])})"
    return "?"


def _paren(e: Expr) -> str:
    return f"({to_text(e)})" if e[0] in ("and", "or") else to_text(e)


def fields_in(e: Expr) -> set[str]:
    """Profile fields an expression depends on."""
    kind = e[0]
    if kind in ("field", "nonempty"):
        return {e[1]}
    if kind == "const":
        return set()
    return set().union(*(fields_in(x) for x in e[1:] if isinstance(x, tuple)))

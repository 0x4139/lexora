"""Render Lexora templates so that unknown values become visible gaps, never guesses.

Templates are Jinja2 Markdown with YAML front matter (see templates/CONVENTIONS.md).
Any value missing from the profile renders as ``[DE COMPLETAT: <field>]`` and is
recorded, so the compliance report can list every gap per document.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml
from jinja2 import ChainableUndefined, Environment, StrictUndefined  # noqa: F401

GAP_PREFIX = "[DE COMPLETAT: "
GAP_RE = re.compile(r"\[DE COMPLETAT: ((?:[^\[\]]|\[\])+)\]")


_BLANK_RUN = re.compile(r"\n[ \t]*\n(?:[ \t]*\n)+")
_TRAILING_WS = re.compile(r"[ \t]+$", re.M)


def tidy(text: str) -> str:
    """Whitespace left by conditional sections: trailing spaces and runs of blank lines (one blank
    line is all Markdown needs between blocks). The text itself is never changed."""
    text = _TRAILING_WS.sub("", text)
    text = _BLANK_RUN.sub("\n\n", text)
    return text.lstrip("\n").rstrip("\n") + "\n"


def find_gaps(text: str) -> list[str]:
    """Every distinct ``[DE COMPLETAT: …]`` marker in a rendered document, in order of appearance:
    unknown fields (named by their dotted path) and the template's own literal markers alike."""
    return list(dict.fromkeys(m.strip() for m in GAP_RE.findall(text)))


@dataclass
class Template:
    slug: str
    meta: dict[str, Any]
    body: str
    path: Path

    @property
    def title(self) -> str:
        return self.meta.get("title", self.slug)


def read_template(path: Path) -> Template:
    text = path.read_text(encoding="utf-8")
    meta: dict[str, Any] = {}
    body = text
    if text.startswith("---\n"):
        _, fm, body = text.split("---\n", 2)
        meta = yaml.safe_load(fm) or {}
    return Template(slug=meta.get("slug", path.stem), meta=meta, body=body.lstrip("\n"), path=path)


class _Node(dict):
    """A profile mapping that remembers its dotted path, so a missing key can name itself."""

    def __init__(self, data: dict[str, Any], path: str):
        super().__init__(data)
        self.path = path


def _wrap(value: Any, path: str) -> Any:
    if isinstance(value, dict):
        return _Node({k: _wrap(v, f"{path}.{k}" if path else k) for k, v in value.items()}, path)
    if isinstance(value, list):
        return [_wrap(v, f"{path}[]") for v in value]
    return value


class Renderer:
    def __init__(self) -> None:
        gaps: list[str] = []
        self.gaps = gaps

        class Gap(ChainableUndefined):
            """Falsy in conditions, a visible marker when printed (also as the one item of an unknown list)."""

            def __getattr__(self, name: str) -> "Gap":
                if name.startswith("__"):
                    raise AttributeError(name)
                return Gap(name=f"{self._undefined_name}.{name}")

            __getitem__ = __getattr__

            def _unknown_comparison(self, other: Any) -> bool:
                return False  # `{% if returns.period_days >= 20 %}` with no answer: the condition fails

            __lt__ = __le__ = __gt__ = __ge__ = _unknown_comparison

            def __iter__(self):
                """An unknown list loops once over an unknown item, so a table or enumeration shows
                ``[DE COMPLETAT: processors[].name]`` instead of silently rendering empty. A list known
                to be empty (``[]``) still renders nothing."""
                yield Gap(name=f"{self._undefined_name}[]")

            def __str__(self) -> str:
                gaps.append(self._undefined_name or "?")
                return f"{GAP_PREFIX}{self._undefined_name}]"

            __html__ = __str__

        class Env(Environment):
            # A missing key, or one stored without a value (``profile_set.py field=`` writes null), is
            # unknown: never the text "None". An answer of "none" is an empty string or list instead.
            def getattr(self, obj: Any, attribute: str) -> Any:
                if isinstance(obj, _Node) and obj.get(attribute) is None:
                    return Gap(name=f"{obj.path}.{attribute}" if obj.path else attribute)
                return super().getattr(obj, attribute)

            def getitem(self, obj: Any, argument: Any) -> Any:
                if isinstance(obj, _Node) and isinstance(argument, str) and obj.get(argument) is None:
                    return Gap(name=f"{obj.path}.{argument}" if obj.path else argument)
                return super().getitem(obj, argument)

        self.env = Env(undefined=Gap, keep_trailing_newline=True, autoescape=False)

    def render(self, template: Template, context: dict[str, Any]) -> str:
        self.gaps.clear()
        ctx = {k: _wrap(v, k) for k, v in context.items() if not k.startswith("_") and v is not None}
        return tidy(self.env.from_string(template.body).render(**ctx))

    def unique_gaps(self) -> list[str]:
        return list(dict.fromkeys(self.gaps))

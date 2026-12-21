"""Where a run's outputs live inside the target project."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class OutputDir:
    root: Path  # the target project's legal/ folder

    @classmethod
    def at(cls, out: str | Path | None) -> "OutputDir":
        root = Path(out) if out else Path.cwd() / "legal"
        return cls(root.resolve())

    @property
    def work(self) -> Path:
        """Machine files: signals, assessment, screenshots, template cache."""
        return self.root / ".lexora"

    @property
    def md(self) -> Path:
        return self.root / "md"

    @property
    def profile(self) -> Path:
        return self.root / "profile.yaml"

    def signals(self, source: str) -> Path:
        return self.work / f"signals.{source}.json"

    def ensure(self) -> "OutputDir":
        for d in (self.root, self.work, self.md):
            d.mkdir(parents=True, exist_ok=True)
        return self

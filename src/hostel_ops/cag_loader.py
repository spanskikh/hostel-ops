"""Deterministic CAG (cache-augmented generation) bundle loader (FEAT-025 Slice 3).

Offline only: no LLM/embedding calls, no persistence.
"""

from __future__ import annotations

import hashlib
import math
import re
import unicodedata
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, ConfigDict

MAX_CAG_TOKENS = 10_000
TOKEN_ESTIMATOR = "utf8_bytes_div3_v1"

CAGErrorCode = Literal["CAG_BUDGET_EXCEEDED", "CAG_EMPTY", "CAG_DECODE_ERROR", "CAG_PATH_ESCAPE"]

_TRAILING_WS = re.compile(r"[ \t\f\v]+$", re.MULTILINE)


class CAGBudgetError(ValueError):
    """Fail-closed loader error carrying a stable machine-readable code."""

    def __init__(self, code: CAGErrorCode, message: str = "") -> None:
        super().__init__(f"{code}: {message}" if message else code)
        self.code: CAGErrorCode = code


class CAGSection(BaseModel):
    model_config = ConfigDict(strict=True, frozen=True, extra="forbid")

    rel_path: str
    sha256: str
    tokens: int


class CAGBundle(BaseModel):
    model_config = ConfigDict(strict=True, frozen=True, extra="forbid")

    bundle_id: str
    sections: tuple[CAGSection, ...]
    prefix_text: str
    total_tokens: int
    content_sha256: str
    cache_key: str


def estimate_tokens(text: str) -> int:
    """Return ceil(len(utf8 bytes) / 3)."""
    return math.ceil(len(text.encode("utf-8")) / 3)


def _sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def canonicalize(raw: bytes) -> str:
    """Strict UTF-8 -> NFC -> LF -> strip trailing line ws -> single final LF."""
    try:
        text = raw.decode("utf-8", errors="strict")
    except UnicodeDecodeError as exc:
        raise CAGBudgetError("CAG_DECODE_ERROR", str(exc)) from exc
    text = unicodedata.normalize("NFC", text)
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = _TRAILING_WS.sub("", text)
    return text.rstrip("\n") + "\n"


def _collect(root: Path, patterns: tuple[str, ...]) -> dict[str, Path]:
    found: dict[str, Path] = {}
    for pattern in patterns:
        if Path(pattern).is_absolute() or ".." in Path(pattern).parts:
            raise CAGBudgetError("CAG_PATH_ESCAPE", f"bad pattern: {pattern}")
        for path in root.glob(pattern):
            if path.is_symlink():
                raise CAGBudgetError("CAG_PATH_ESCAPE", "symlink rejected")
            if not path.is_file():
                continue
            resolved = path.resolve(strict=True)
            if not resolved.is_relative_to(root):
                raise CAGBudgetError("CAG_PATH_ESCAPE", "path escapes root")
            found[resolved.relative_to(root).as_posix()] = resolved
    return found


def load_cag_bundle(root: Path, bundle_id: str, patterns: tuple[str, ...] = ("*.md",)) -> CAGBundle:
    try:
        root_resolved = Path(root).resolve(strict=True)
    except (FileNotFoundError, RuntimeError) as exc:
        raise CAGBudgetError("CAG_EMPTY", "root not found") from exc
    if not root_resolved.is_dir():
        raise CAGBudgetError("CAG_EMPTY", "root is not a directory")

    files = _collect(root_resolved, patterns)
    if not files:
        raise CAGBudgetError("CAG_EMPTY", "no matching files")

    sections: list[CAGSection] = []
    blocks: list[str] = []
    for rel in sorted(files):
        body = canonicalize(files[rel].read_bytes())
        if not body.strip():
            continue
        block = f"### {rel}\n{body}"
        blocks.append(block)
        sections.append(
            CAGSection(rel_path=rel, sha256=_sha256(body), tokens=estimate_tokens(block))
        )
    if not sections:
        raise CAGBudgetError("CAG_EMPTY", "all matching files are empty")

    prefix_text = "".join(blocks)
    total = estimate_tokens(prefix_text)
    if not total < MAX_CAG_TOKENS:
        raise CAGBudgetError("CAG_BUDGET_EXCEEDED", f"{total} >= {MAX_CAG_TOKENS}")

    content_sha256 = _sha256(prefix_text)
    cache_key = _sha256(f"cag:v1|{bundle_id}|{TOKEN_ESTIMATOR}|{content_sha256}")
    return CAGBundle(
        bundle_id=bundle_id,
        sections=tuple(sections),
        prefix_text=prefix_text,
        total_tokens=total,
        content_sha256=content_sha256,
        cache_key=cache_key,
    )

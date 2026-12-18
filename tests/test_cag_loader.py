"""FEAT-025 Slice 3: CAG loader tests (C1-C7, H5-H6)."""

from __future__ import annotations

import hashlib
import json
import re
import unicodedata
import uuid
from pathlib import Path

import pytest
from hypothesis import HealthCheck, given, settings
from hypothesis import strategies as st

from hostel_ops import cag_loader
from hostel_ops.cag_loader import (
    MAX_CAG_TOKENS,
    TOKEN_ESTIMATOR,
    CAGBudgetError,
    CAGBundle,
    load_cag_bundle,
)

GOLDEN_SCHEMA_SHA256 = "d19a8d0c9d1e85973d7ff6f8ef51c1f555f6cd96917069c1fa021f04c3a6985a"
GOLDEN_CACHE_KEY = "2fab34a744014808a79decaa086591a268cff20553c158d7bdf9bf7c41e2b980"

_HYP = settings(
    max_examples=40,
    deadline=None,
    suppress_health_check=[HealthCheck.function_scoped_fixture],
)


def _sized_doc(rel: str, target_bytes: int) -> str:
    header = f"### {rel}\n"
    n = target_bytes - len(header.encode()) - 1
    return "x" * n + "\n"


def test_c1_constants() -> None:
    assert MAX_CAG_TOKENS == 10_000
    assert TOKEN_ESTIMATOR == "utf8_bytes_div3_v1"


def test_c2_boundary_9999_ok_10000_fails(tmp_path: Path) -> None:
    (tmp_path / "a.md").write_text(_sized_doc("a.md", 29_997))
    bundle = load_cag_bundle(tmp_path, "b")
    assert bundle.total_tokens == 9_999
    (tmp_path / "a.md").write_text(_sized_doc("a.md", 30_000))
    with pytest.raises(CAGBudgetError) as ei:
        load_cag_bundle(tmp_path, "b")
    assert ei.value.code == "CAG_BUDGET_EXCEEDED"


def test_c3_crlf_nfc_invariance(tmp_path: Path) -> None:
    a = tmp_path / "a"
    b = tmp_path / "b"
    a.mkdir()
    b.mkdir()
    (a / "d.md").write_bytes("caf\u00e9  \nline\n".encode())
    (b / "d.md").write_bytes(
        unicodedata.normalize("NFD", "caf\u00e9").encode() + b" \r\nline\r\n\r\n"
    )
    ba = load_cag_bundle(a, "x")
    bb = load_cag_bundle(b, "x")
    assert ba.content_sha256 == bb.content_sha256
    assert ba.cache_key == bb.cache_key
    assert ba.prefix_text == "### d.md\ncaf\u00e9\nline\n"


def test_c4_symlink_and_escape(tmp_path: Path) -> None:
    root = tmp_path / "root"
    root.mkdir()
    outside = tmp_path / "outside.md"
    outside.write_text("secret\n")
    (root / "ok.md").write_text("ok\n")
    (root / "link.md").symlink_to(outside)
    with pytest.raises(CAGBudgetError) as ei:
        load_cag_bundle(root, "b")
    assert ei.value.code == "CAG_PATH_ESCAPE"
    (root / "link.md").unlink()
    with pytest.raises(CAGBudgetError) as ei2:
        load_cag_bundle(root, "b", ("../*.md",))
    assert ei2.value.code == "CAG_PATH_ESCAPE"


def test_c5_fail_closed_codes(tmp_path: Path) -> None:
    with pytest.raises(CAGBudgetError) as e1:
        load_cag_bundle(tmp_path, "b")
    assert e1.value.code == "CAG_EMPTY"
    (tmp_path / "bad.md").write_bytes(b"\xff\xfe\x00bad")
    with pytest.raises(CAGBudgetError) as e2:
        load_cag_bundle(tmp_path, "b")
    assert e2.value.code == "CAG_DECODE_ERROR"
    assert issubclass(CAGBudgetError, ValueError)


def test_c6_golden_cache_key_and_schema(tmp_path: Path) -> None:
    (tmp_path / "a.md").write_text("alpha\n")
    (tmp_path / "b.md").write_text("beta\n")
    bundle = load_cag_bundle(tmp_path, "golden")
    assert bundle.prefix_text == "### a.md\nalpha\n### b.md\nbeta\n"
    expected = hashlib.sha256(
        f"cag:v1|golden|{TOKEN_ESTIMATOR}|{bundle.content_sha256}".encode()
    ).hexdigest()
    assert bundle.cache_key == expected
    assert bundle.cache_key == GOLDEN_CACHE_KEY
    schema = json.dumps(CAGBundle.model_json_schema(), sort_keys=True)
    assert hashlib.sha256(schema.encode()).hexdigest() == GOLDEN_SCHEMA_SHA256


def test_c7_no_home_paths(tmp_path: Path) -> None:
    src = Path(cag_loader.__file__).read_text()
    assert not re.search(r"/(?:home|Users)/[A-Za-z0-9._-]+/", src)
    assert not re.search(r"/(?:home|Users)/[A-Za-z0-9._-]+/", Path(__file__).read_text())
    (tmp_path / "a.md").write_text("x\n")
    bundle = load_cag_bundle(tmp_path, "b")
    assert str(tmp_path) not in bundle.model_dump_json()


_text = st.text(
    alphabet=st.characters(blacklist_categories=["Cs"], blacklist_characters="\r"),
    min_size=1,
    max_size=200,
).filter(lambda s: s.strip() != "")


@_HYP
@given(body=_text, eol=st.sampled_from(["\n", "\r\n", "\r"]))
def test_h5_eol_invariance_and_determinism(tmp_path: Path, body: str, eol: str) -> None:
    p1 = tmp_path / uuid.uuid4().hex
    p2 = tmp_path / uuid.uuid4().hex
    p1.mkdir()
    p2.mkdir()
    (p1 / "a.md").write_bytes(body.encode())
    (p2 / "a.md").write_bytes(body.replace("\n", eol).encode())
    b1 = load_cag_bundle(p1, "h")
    b2 = load_cag_bundle(p2, "h")
    assert b1 == b2
    assert b1 == load_cag_bundle(p1, "h")
    assert b1.prefix_text.endswith("\n")


@_HYP
@given(
    names=st.lists(
        st.from_regex(r"[a-z]{1,6}", fullmatch=True),
        min_size=1,
        max_size=5,
        unique=True,
    )
)
def test_h6_order_independent_sorted(tmp_path: Path, names: list[str]) -> None:
    root = tmp_path / uuid.uuid4().hex
    root.mkdir()
    for n in reversed(names):
        (root / f"{n}.md").write_text(f"{n}\n")
    bundle = load_cag_bundle(root, "h")
    rels = [s.rel_path for s in bundle.sections]
    assert rels == sorted(rels)
    assert bundle.total_tokens < MAX_CAG_TOKENS

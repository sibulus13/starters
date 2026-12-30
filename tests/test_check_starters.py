"""The check passes on the real starters, and names what is wrong with a bad one."""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))  # scripts/ is not a package
import check_starters as check


def test_all_starters_pass():
    """starters-v1/AC-1, starters-v1/AC-2, starters-v1/AC-3, starters-v1/AC-4, starters-v1/AC-5 (takes minutes)"""
    assert check.main() == 0


def test_a_failing_step_is_named():
    """starters-v1/AC-6"""
    with pytest.raises(check.CheckFailed, match="web gate: exit code 3"):
        check.run("web gate", [sys.executable, "-c", "raise SystemExit(3)"], check.ROOT)


def test_a_step_that_hangs_is_stopped_and_named():
    """starters-v1/AC-6"""
    with pytest.raises(check.CheckFailed, match="web gate: no result within 1 s"):
        check.run("web gate", [sys.executable, "-c", "import time; time.sleep(60)"], check.ROOT, timeout=1)


@pytest.mark.parametrize(("name", "text", "failure"), [
    ("config.ts", "const apiKey = '" + "a1b2" * 5 + "'", "secret-looking value"),
    ("db.ts", "postgresql://app:" + "longpassword" + "@db.example.com/app", "secret-looking value"),
    ("page.tsx", "<h1>Certify</h1>", "product-specific string"),
    (".env.example", "LOG_LEVEL=INFO", "env example holds more than a name"),
    ("ci.yml", "on: [push", "invalid YAML"),
])
def test_a_bad_file_is_named(tmp_path, monkeypatch, name, text, failure):
    """starters-v1/AC-7"""
    (tmp_path / name).write_text(text, encoding="utf-8")
    monkeypatch.setattr(check, "ROOT", tmp_path)
    monkeypatch.setattr(check, "starter_files", lambda folder: [tmp_path / name])

    with pytest.raises(check.CheckFailed, match=f"{failure}.*{name}"):
        check.check_files()

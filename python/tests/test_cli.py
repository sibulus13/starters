"""The entry point accepts a valid item and refuses bad input and bad settings by exit code."""
from __future__ import annotations

import json
from pathlib import Path

from starter_service.__main__ import main

EXAMPLE = Path(__file__).resolve().parent.parent / "examples" / "item.json"


def test_valid_item_is_accepted(capsys):
    assert main([str(EXAMPLE)]) == 0
    assert json.loads(capsys.readouterr().out)["id"] == "example-1"


def test_item_with_an_unknown_field_is_refused(tmp_path):
    bad = tmp_path / "bad.json"
    bad.write_text(json.dumps({**json.loads(EXAMPLE.read_text("utf-8")), "extra": 1}), "utf-8")

    assert main([str(bad)]) == 2


def test_invalid_setting_is_refused(monkeypatch):
    monkeypatch.setenv("LOG_LEVEL", "LOUD")

    assert main([str(EXAMPLE)]) == 2

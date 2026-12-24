"""The program must start as the README, the script and the Dockerfile say."""
import re
import runpy
from pathlib import Path

import pytest
from flask import Flask

ROOT = Path(__file__).resolve().parent.parent


@pytest.mark.parametrize("name", ["README.md", "Dockerfile", "scripts/run.sh"])
def test_named_start_file_exists(name):
    files = re.findall(r"python3? (\S+\.py)|\"python\", \"(\S+\.py)\"", (ROOT / name).read_text())
    assert files
    assert all((ROOT / (one or two)).is_file() for one, two in files)


@pytest.mark.parametrize("env, host, debug", [
    ({}, "127.0.0.1", False),
    ({"HOST": "0.0.0.0"}, "0.0.0.0", False),
    ({"HOST": "0.0.0.0", "FLASK_DEBUG": "1"}, "127.0.0.1", True),
])
def test_debugger_is_never_reachable_from_outside(monkeypatch, env, host, debug):
    calls = []
    monkeypatch.setattr(Flask, "run", lambda self, **options: calls.append(options))
    for name in ("HOST", "FLASK_DEBUG"):
        monkeypatch.delenv(name, raising=False)
    for name, value in env.items():
        monkeypatch.setenv(name, value)
    runpy.run_path(str(ROOT / "main.py"), run_name="__main__")
    assert [(call["host"], call["debug"]) for call in calls] == [(host, debug)]

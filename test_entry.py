"""Determinism and window checks for the last-words entry."""

import os
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main import LINE, MAX_LEN, MIN_LEN, render


def test_window():
    assert MIN_LEN <= len(LINE) <= MAX_LEN, len(LINE)
    assert LINE.strip() == LINE
    assert "\n" not in LINE


def test_render_is_deterministic():
    assert render() == LINE
    assert render() == render()


def test_program_writes_entry():
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
        subprocess.run(
            [sys.executable, "-P", "-s", "main.py"],
            cwd=os.path.dirname(os.path.abspath(__file__)),
            env=env,
            check=True,
        )
        with open(os.path.join(tmp, "entry.txt"), encoding="utf-8") as fh:
            assert fh.read() == LINE


if __name__ == "__main__":
    test_window()
    test_render_is_deterministic()
    test_program_writes_entry()
    print("all tests passed")

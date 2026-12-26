#!/usr/bin/env python3
"""Tests for the The Funniest One-Line Excuse for Falling Asleep in a Meeting entry."""
import os, subprocess, sys, tempfile
EXPECTED = "Sorry — I wasn't asleep, I was in listening mode, and the drool was just my feedback form filling itself in."
HERE = os.path.dirname(os.path.abspath(__file__))

def run_entry():
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
        r = subprocess.run([sys.executable, os.path.join(HERE, "main.py")],
                           capture_output=True, text=True, env=env, check=True)
        with open(os.path.join(tmp, "entry.txt"), encoding="utf-8") as f:
            return f.read(), r.stdout.strip()

def test_gate():
    text, printed = run_entry()
    assert 1 <= len(text) <= 160, len(text)
    assert "\n" not in text.strip() and text == text.strip()
    assert text == EXPECTED and printed == EXPECTED

if __name__ == "__main__":
    test_gate()
    print("All tests passed.")

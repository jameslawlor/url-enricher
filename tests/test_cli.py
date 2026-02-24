"""Simple tests for ue-cli."""

import os
import subprocess
import sys


def _ue_cli(*args):
    """Run ue-cli via the venv script (same Python as pytest)."""
    script = os.path.join(os.path.dirname(sys.executable), "ue-cli")
    return subprocess.run(
        [script] + list(args),
        capture_output=True,
        text=True,
        cwd=os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    )


def test_cli_help_exits_zero():
    result = _ue_cli("--help")
    assert result.returncode == 0
    out = result.stdout + result.stderr
    assert "enrich" in out


def test_cli_enrich_help_exits_zero():
    result = _ue_cli("enrich", "--help")
    assert result.returncode == 0
    out = result.stdout + result.stderr
    assert "url" in out.lower()

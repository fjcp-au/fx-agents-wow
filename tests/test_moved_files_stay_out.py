"""
063609: the ways of working moved to fx-agentic-wow; none may come back here.
"""

from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent

MOVED = ["docs", "release", "scripts", "pyproject.toml", ".microspace/AGENTS.md", ".microspace/MEMORY.md"]


@pytest.mark.parametrize("name", MOVED)
def test_a_moved_file_is_gone(name: str) -> None:
    assert not (ROOT / name).exists(), f"{name} moved to fx-agentic-wow"


def test_the_flow_lead_alias_reaches_arch() -> None:
    config = (ROOT / ".microspace" / "config.toml").read_text(encoding="utf-8")
    assert 'flow-lead  = "arch/flow-lead"' in config

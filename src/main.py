"""Top-level runner entry points for launching archived pygame programs."""

from __future__ import annotations

import runpy
from pathlib import Path


def _run_file(relative_path: str) -> None:
    repo_root = Path(__file__).resolve().parents[1]
    runpy.run_path(str(repo_root / relative_path), run_name="__main__")


def ds_snake() -> None:
    _run_file("src/ds/snake.py")


def ds_space_invaders() -> None:
    _run_file("src/ds/spaceinvaders.py")


def ds_roguelike() -> None:
    _run_file("src/ds/roguelike.py")


def ds_roguelike2() -> None:
    _run_file("src/ds/roguelike2.py")


def o1_snake() -> None:
    _run_file("src/o1/snake.py")


def o1_space_invaders() -> None:
    _run_file("src/o1/space_invaders.py")


def o1_roglik() -> None:
    _run_file("src/o1/roglik.py")


def o1_roglik2() -> None:
    _run_file("src/o1/roglik2.py")


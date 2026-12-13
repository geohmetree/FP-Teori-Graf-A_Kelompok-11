# tests/test_open.py

import sys
from pathlib import Path

import pytest

# Memungkinkan pengujian menemukan modul di folder soal2-knights-tour
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from open_tour import open_tour
from knight import is_knight_move


def validate_tour(board):
    """Memastikan hasil tour valid dan seluruh kotak dikunjungi."""

    n = len(board)
    positions = {}

    for row in range(n):
        for col in range(n):
            step = board[row][col]

            if step in positions:
                return False

            positions[step] = (row, col)

    if sorted(positions.keys()) != list(range(1, n * n + 1)):
        return False

    for step in range(1, n * n):
        current = positions[step]
        following = positions[step + 1]

        if not is_knight_move(current, following):
            return False

    return True


def test_single_square():
    """Papan 1x1 hanya memiliki satu kotak."""
    result = open_tour(1, (0, 0))

    assert result == [[1]]
    assert validate_tour(result)



@pytest.mark.parametrize(
    "n, start",
    [
        (2, (0, 0)),
        (3, (0, 0)),
        (4, (0, 0)),
    ]
)
def test_no_solution(n, start):
    """Papan kecil tersebut tidak memiliki Open Knight's Tour."""
    assert open_tour(n, start) is None


@pytest.mark.parametrize(
    "start",
    [
        (0, 0),
        (4, 4),
    ]
)
def test_open_tour_multiple_starts(start):
    """Menguji Open Tour 5x5 dari posisi awal yang memungkinkan."""
    result = open_tour(5, start)

    assert result is not None
    assert validate_tour(result)
    assert result[start[0]][start[1]] == 1


@pytest.mark.parametrize(
    "start",
    [
        (0, 3),
        (3, 0),
    ]
)
def test_impossible_start(start):
    """Posisi awal berparitas ganjil tidak memungkinkan Open Tour 5x5."""
    assert open_tour(5, start) is None

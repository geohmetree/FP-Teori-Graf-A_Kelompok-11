import time
import pytest
from closed_tour import closed_tour
from knight import in_board, is_knight_move
from main import solver


# Memeriksa apakah rute closed tour valid
def validate_closed_tour(path, n, start):
    assert path is not None

    assert len(path) == n * n
    assert len(set(path)) == n * n
    assert path[0] == start

    for position in path:
        assert in_board(position, n)

    for i in range(len(path) - 1):
        assert is_knight_move(path[i], path[i + 1])

    assert is_knight_move(path[-1], path[0])


# Menguji seluruh posisi awal
@pytest.mark.parametrize("n", [6, 8, 10])
def test_all_start(n):
    execution_times = []

    for row in range(n):
        for col in range(n):
            start = (row, col)

            start_time = time.perf_counter()

            path = closed_tour(n, start)

            end_time = time.perf_counter()

            elapsed = end_time - start_time
            execution_times.append(elapsed)

            validate_closed_tour(path, n, start)

    total_time = sum(execution_times)
    average_time = total_time / len(execution_times)

    print(f"\nUkuran papan    : {n} x {n}")
    print(f"Posisi diuji    : {n * n}")
    print(f"Berhasil        : {len(execution_times)}")
    print(f"Total waktu     : {total_time:.6f} detik")
    print(f"Rata-rata waktu : {average_time:.6f} detik")
    print(f"Waktu tercepat  : {min(execution_times):.6f} detik")
    print(f"Waktu terlambat : {max(execution_times):.6f} detik")


# Menguji papan ganjil
@pytest.mark.parametrize("n", [3, 5, 7, 9])
def test_odd_board(n):
    assert closed_tour(n, (0, 0)) is None


# Menguji papan genap yang terlalu kecil
@pytest.mark.parametrize("n", [2, 4])
def test_small_board(n):
    assert closed_tour(n, (0, 0)) is None


# Menguji posisi awal di luar papan
@pytest.mark.parametrize("start", [
    (-1, 0),
    (0, -1),
    (8, 0),
    (0, 8)
])
def test_invalid_start(start):
    with pytest.raises(ValueError):
        closed_tour(8, start)


# Menguji ukuran papan tidak valid
@pytest.mark.parametrize("n", [0, -2, 6.5])
def test_invalid_board_size(n):
    with pytest.raises(ValueError):
        closed_tour(n, (0, 0))


# Menguji integrasi closed tour
def test_solver_closed():
    path = solver(8, (0, 0), "closed")

    validate_closed_tour(path, 8, (0, 0))


# Menguji integrasi open tour
def test_solver_open():
    n = 8
    start = (0, 0)

    path = solver(n, start, "open")

    assert path is not None
    assert len(path) == n * n
    assert len(set(path)) == n * n
    assert path[0] == start

    for position in path:
        assert in_board(position, n)

    for i in range(len(path) - 1):
        assert is_knight_move(path[i], path[i + 1])


# Menguji integrasi kondisi tanpa solusi
def test_solver_no_solution():
    assert solver(5, (0, 0), "closed") is None
    assert solver(4, (0, 0), "closed") is None
    assert solver(4, (0, 0), "open") is None


# Menguji jenis tour tidak valid
def test_invalid_mode():
    with pytest.raises(ValueError):
        solver(8, (0, 0), "invalid")
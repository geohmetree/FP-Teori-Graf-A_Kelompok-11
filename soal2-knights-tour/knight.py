# knight.py

# Delapan kemungkinan gerakan kuda (row, col)
MOVES = [
    (-2, -1),
    (-2, 1),
    (-1, -2),
    (-1, 2),
    (1, -2),
    (1, 2),
    (2, -1),
    (2, 1),
]


def in_board(position, n):
    """Memeriksa apakah posisi berada di dalam papan n x n."""
    row, col = position
    return 0 <= row < n and 0 <= col < n


def is_knight_move(pos1, pos2):
    """Memeriksa apakah perpindahan pos1 ke pos2 merupakan gerakan kuda."""
    row_diff = abs(pos1[0] - pos2[0])
    col_diff = abs(pos1[1] - pos2[1])

    return sorted([row_diff, col_diff]) == [1, 2]


def next_moves(board, position):
    """
    Menghasilkan posisi berikutnya yang:
    1. Masih berada di dalam papan.
    2. Belum pernah dikunjungi.
    """
    n = len(board)
    row, col = position
    candidates = []

    for dr, dc in MOVES:
        new_position = (row + dr, col + dc)
        new_row, new_col = new_position

        if (
            in_board(new_position, n)
            and board[new_row][new_col] == 0
        ):
            candidates.append(new_position)

    return candidates


def degree(board, position):
    """Menghitung jumlah langkah legal berikutnya dari suatu posisi."""
    return len(next_moves(board, position))

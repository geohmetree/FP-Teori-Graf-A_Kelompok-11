# open_tour.py

from knight import next_moves, degree, in_board


def open_tour(n, start):
    """
    Mencari Open Knight's Tour pada papan n x n.

    Parameters:
        n     : ukuran papan
        start : posisi awal dalam format (row, col)

    Returns:
        List 2D berisi urutan kunjungan 1 sampai n*n,
        atau None jika tidak ditemukan solusi.
    """

    if not isinstance(n, int) or isinstance(n, bool) or n <= 0:
        raise ValueError("Ukuran papan harus berupa bilangan bulat positif.")

    if (
        not isinstance(start, (tuple, list))
        or len(start) != 2
        or any(not isinstance(x, int) or isinstance(x, bool) for x in start)
    ):
        raise ValueError("Posisi awal harus berupa pasangan integer (row, col).")

    start = tuple(start)

    if not in_board(start, n):
        raise ValueError("Posisi awal berada di luar papan.")

    # 0 berarti belum dikunjungi
    board = [[0 for _ in range(n)] for _ in range(n)]

    # Tandai kotak awal sebagai langkah pertama
    board[start[0]][start[1]] = 1

    total_squares = n * n

    def backtrack(position, step):
        # Semua kotak berhasil dikunjungi
        if step == total_squares:
            return True

        # Ambil semua langkah yang masih memungkinkan
        candidates = next_moves(board, position)

        # Warnsdorff: prioritaskan kotak dengan degree terkecil
        candidates.sort(key=lambda move: degree(board, move))

        for next_position in candidates:
            row, col = next_position

            # Tandai kotak sebagai telah dikunjungi
            board[row][col] = step + 1

            # Lanjutkan pencarian
            if backtrack(next_position, step + 1):
                return True

            # Jika gagal, batalkan langkah (backtracking)
            board[row][col] = 0

        return False

    if backtrack(start, 1):
        return board

    return None

import tkinter as tk
from gui import KnightGUI
from open_tour import open_tour
from closed_tour import closed_tour


# Mengubah matriks nomor kunjungan menjadi list koordinat
def board_to_path(board):
    n = len(board)
    path = [None] * (n * n)

    for row in range(n):
        for col in range(n):
            step = board[row][col]
            path[step - 1] = (row, col)

    return path


# Memilih algoritma berdasarkan jenis tour
def solver(n, start, mode):
    if mode == "open":

        # Open tour tidak mungkin pada papan 2x2 sampai 4x4
        if 2 <= n <= 4:
            return None

        # Pada papan ganjil, posisi awal harus
        # berada pada warna kotak yang jumlahnya lebih banyak
        if n % 2 == 1 and (start[0] + start[1]) % 2 == 1:
            return None

        board = open_tour(n, start)

        if board is None:
            return None

        return board_to_path(board)

    elif mode == "closed":

        # Closed tour tidak mungkin pada papan ganjil
        # atau papan dengan ukuran kurang dari 6x6
        if n % 2 == 1 or n < 6:
            return None

        return closed_tour(n, start)

    else:
        raise ValueError("Jenis tour tidak valid.")


def main():
    root = tk.Tk()
    KnightGUI(root, solver)
    root.mainloop()


if __name__ == "__main__":
    main()
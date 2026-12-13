import random
from knight import in_board, next_moves, degree, is_knight_move


def closed_tour(n, start, max_attempts=500):
    if not isinstance(n, int) or isinstance(n, bool) or n <= 0:
        raise ValueError("Ukuran papan harus berupa bilangan bulat positif.")

    if (
        not isinstance(start, (tuple, list))
        or len(start) != 2
        or any(not isinstance(x, int) or isinstance(x, bool) for x in start)
    ):
        raise ValueError("Posisi awal harus berupa pasangan integer.")

    start = tuple(start)

    if not in_board(start, n):
        raise ValueError("Posisi awal berada di luar papan.")

    if n % 2 == 1 or n < 6:
        return None

    rng = random.Random(42)

    for attempt in range(max_attempts):

        if attempt < 10:
            first = start
        else:
            first = (0, 0)

        board = [[0 for _ in range(n)] for _ in range(n)]

        row, col = first
        board[row][col] = 1

        path = [first]

        last = rng.choice(next_moves(board, first))
        board[last[0]][last[1]] = -1

        for step in range(2, n * n + 1):

            if step == n * n:
                board[last[0]][last[1]] = 0

            candidates = next_moves(board, path[-1])

            if not candidates:
                break

            rng.shuffle(candidates)

            position = min(candidates, key=lambda move: degree(board, move))

            row, col = position
            board[row][col] = step
            path.append(position)

        if len(path) == n * n and is_knight_move(path[-1], first):
            index = path.index(start)
            return path[index:] + path[:index]

    return None
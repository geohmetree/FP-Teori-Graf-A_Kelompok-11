
from typing import NamedTuple


class Node:
    """Satu node pada tree. Root punya value None."""

    def __init__(self, value=None, index=-1):
        self.value = value
        self.index = index      # posisi angka ini pada deret asli
        self.children = []


class LISResult(NamedTuple):
    length: int        # panjang LIS
    values: list       # satu contoh LIS (jalur terpanjang pertama)
    indices: list      # indeks elemen contoh LIS pada deret asli
    all_paths: list    # semua LIS yang berbeda (list of list nilai)
    root: Node         # root tree
    on_lis: set        # id() node yang dilalui salah satu LIS (untuk disorot)


def _is_next(prev, cur, strict):
    return cur > prev if strict else cur >= prev


def build_tree(arr, strict=True):
    """Bangun tree dari deret arr dan kembalikan root-nya."""
    root = Node()

    def grow(node, start):
        for i in range(start, len(arr)):
            if node.value is None or _is_next(node.value, arr[i], strict):
                child = Node(arr[i], i)
                node.children.append(child)
                grow(child, i + 1)

    grow(root, 0)
    return root


def count_nodes(root):
    """Jumlah node pada tree, root tidak dihitung."""
    total, stack = 0, [root]
    while stack:
        node = stack.pop()
        total += 1
        stack.extend(node.children)
    return total - 1


def find_lis(arr, strict=True):
    """Cari jalur terpanjang dari root ke daun. Kembalikan LISResult."""
    root = build_tree(arr, strict)
    best_len = 0
    best_paths = []     # tiap elemen: list of Node

    def dfs(node, path):
        nonlocal best_len, best_paths
        if node.value is not None:
            path.append(node)
        if not node.children and path:
            if len(path) > best_len:
                best_len, best_paths = len(path), [list(path)]
            elif len(path) == best_len:
                best_paths.append(list(path))
        for child in node.children:
            dfs(child, path)
        if node.value is not None:
            path.pop()

    dfs(root, [])

    if not best_paths:
        return LISResult(0, [], [], [], root, set())

    # Buang jalur yang isinya sama persis (bisa terjadi jika ada angka kembar)
    seen, all_paths = set(), []
    for p in best_paths:
        vals = tuple(n.value for n in p)
        if vals not in seen:
            seen.add(vals)
            all_paths.append(list(vals))

    first = best_paths[0]
    on_lis = {id(n) for p in best_paths for n in p}
    return LISResult(best_len, [n.value for n in first],
                     [n.index for n in first], all_paths, root, on_lis)
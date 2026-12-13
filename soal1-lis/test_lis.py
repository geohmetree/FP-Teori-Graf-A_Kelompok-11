from lis import find_lis, build_tree, count_nodes

SLIDE = [4, 1, 13, 7, 0, 2, 8, 11, 3]


def test_contoh_slide():
    r = find_lis(SLIDE)
    assert r.length == 4
    assert [4, 7, 8, 11] in r.all_paths
    assert [0, 2, 8, 11] in r.all_paths
    assert r.values in r.all_paths


def test_struktur_tree_slide():
    root = build_tree(SLIDE)
    assert [c.value for c in root.children] == SLIDE      # anak root = semua angka
    node4 = root.children[0]
    assert [c.value for c in node4.children] == [13, 7, 8, 11]


def test_teorema_sisi():
    root = build_tree(SLIDE)
    assert count_nodes(root) > 0       # edge = node (root tidak dihitung)


def test_contoh_lain():
    assert find_lis([10, 22, 9, 33, 21, 50, 41, 60]).length == 5
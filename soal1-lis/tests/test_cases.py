from lis import find_lis
from output import show_result, show_tree, show_dp_table


# T01 - Contoh slide
def test_slide_example():
    arr = [4, 1, 13, 7, 0, 2, 8, 11, 3]
    result = find_lis(arr, strict=True)

    expected_paths = {
        (4, 7, 8, 11),
        (1, 7, 8, 11),
        (1, 2, 8, 11),
        (0, 2, 8, 11)
    }

    assert result.length == 4
    assert len(result.all_paths) == 4
    assert set(map(tuple, result.all_paths)) == expected_paths


# T02 - Deret menurun
def test_decreasing_sequence():
    arr = [5, 4, 3, 2, 1]
    result = find_lis(arr)

    assert result.length == 1
    assert len(result.all_paths) == 5


# T03 - Semua angka sama (strict)
def test_equal_numbers_strict():
    arr = [7, 7, 7]
    result = find_lis(arr, strict=True)

    assert result.length == 1
    assert result.all_paths == [[7]]


# T04 - Semua angka sama (non-strict)
def test_equal_numbers_non_strict():
    arr = [7, 7, 7]
    result = find_lis(arr, strict=False)

    assert result.length == 3
    assert result.values == [7, 7, 7]


# T05 - Angka negatif
def test_negative_numbers():
    arr = [-5, -2, -3, -1]
    result = find_lis(arr)

    expected_paths = {
        (-5, -2, -1),
        (-5, -3, -1)
    }

    assert result.length == 3
    assert set(map(tuple, result.all_paths)) == expected_paths


# T06 - Satu elemen
def test_single_element():
    result = find_lis([10])

    assert result.length == 1
    assert result.values == [10]


# T07 - Deret kosong
def test_empty_sequence():
    result = find_lis([])

    assert result.length == 0
    assert result.all_paths == []


# T08 - Tampilan hasil LIS
def test_show_result(capsys):
    arr = [4, 1, 13, 7, 0, 2, 8, 11, 3]
    result = find_lis(arr)

    show_result(arr, result)
    captured = capsys.readouterr().out

    assert "Deret       : 4 1 13 7 0 2 8 11 3" in captured
    assert "Disorot     : [4] 1 13 [7] 0 2 [8] [11] 3" in captured
    assert "Panjang LIS : 4" in captured
    assert "Jumlah LIS  : 4" in captured

    assert "4 -> 7 -> 8 -> 11" in captured
    assert "1 -> 7 -> 8 -> 11" in captured
    assert "1 -> 2 -> 8 -> 11" in captured
    assert "0 -> 2 -> 8 -> 11" in captured


# T09 - Visualisasi tree
def test_show_tree(capsys):
    result = find_lis([1, 2, 3])

    show_tree(result.root, result.on_lis)
    captured = capsys.readouterr().out

    expected_tree = (
        "Root\n"
        "├── 1 *\n"
        "│   ├── 2 *\n"
        "│   │   └── 3 *\n"
        "│   └── 3\n"
        "├── 2\n"
        "│   └── 3\n"
        "└── 3\n"
    )

    assert expected_tree in captured


# T10 - Highlight angka duplikat
def test_duplicate_highlight(capsys):
    arr = [7, 7, 7]
    result = find_lis(arr, strict=True)

    show_result(arr, result)
    captured = capsys.readouterr().out

    assert "Disorot     : [7] 7 7" in captured
    assert "Panjang LIS : 1" in captured


# T11 - Tabel DP contoh slide
def test_dp_slide_example(capsys):
    arr = [4, 1, 13, 7, 0, 2, 8, 11, 3]

    result = find_lis(arr, strict=True)
    dp_length = show_dp_table(arr, strict=True)
    captured = capsys.readouterr().out

    assert dp_length == result.length == 4
    assert "Panjang LIS (DP): 4" in captured


# T12 - Tabel DP strict
def test_dp_strict():
    arr = [7, 7, 7]

    result = find_lis(arr, strict=True)
    dp_length = show_dp_table(arr, strict=True)

    assert dp_length == result.length == 1


# T13 - Tabel DP non-strict
def test_dp_non_strict():
    arr = [7, 7, 7]

    result = find_lis(arr, strict=False)
    dp_length = show_dp_table(arr, strict=False)

    assert dp_length == result.length == 3


# T14 - Tabel DP deret kosong
def test_dp_empty():
    result = find_lis([])
    dp_length = show_dp_table([])

    assert dp_length == result.length == 0
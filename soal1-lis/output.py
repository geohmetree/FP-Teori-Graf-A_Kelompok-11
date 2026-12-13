def show_result(arr, result):
    print("\nDeret       :", " ".join(map(str, arr)))

    highlighted = []

    for i, number in enumerate(arr):
        if i in result.indices:
            highlighted.append(f"[{number}]")
        else:
            highlighted.append(str(number))

    print("Disorot     :", " ".join(highlighted))

    print("Panjang LIS :", result.length)
    print(f"Jumlah LIS  : {len(result.all_paths)} (semua jalur terpanjang)")

    for i, path in enumerate(result.all_paths, start=1):
        print(f"  {i}.", " -> ".join(map(str, path)))


def show_tree(root, highlight_path=None):
    if highlight_path is None:
        highlight_path = set()

    print("\nVisualisasi Tree")
    print("Keterangan: * = node pada jalur LIS")
    print("Root")

    def draw(node, prefix="", is_last=True):
        if is_last:
            connector = "└── "
        else:
            connector = "├── "

        if id(node) in highlight_path:
            label = f"{node.value} *"
        else:
            label = str(node.value)

        print(prefix + connector + label)

        if is_last:
            new_prefix = prefix + "    "
        else:
            new_prefix = prefix + "│   "

        for i, child in enumerate(node.children):
            last_child = i == len(node.children) - 1
            draw(child, new_prefix, last_child)

    for i, child in enumerate(root.children):
        last_child = i == len(root.children) - 1
        draw(child, "", last_child)
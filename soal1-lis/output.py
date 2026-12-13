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
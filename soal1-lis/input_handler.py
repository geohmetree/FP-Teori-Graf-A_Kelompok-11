import csv
import random
from pathlib import Path


def parse_numbers(raw):
    """
    Mengubah input string menjadi list integer.

    Separator yang didukung:
    - Spasi
    - Koma
    - Titik koma
    - Baris baru
    """

    if not raw or not raw.strip():
        raise ValueError("Input tidak boleh kosong.")

    raw = raw.replace(",", " ")
    raw = raw.replace(";", " ")
    raw = raw.replace("\n", " ")

    tokens = raw.split()
    numbers = []

    for token in tokens:
        try:
            numbers.append(int(token))
        except ValueError:
            raise ValueError(
                f"'{token}' bukan bilangan bulat yang valid."
            ) from None

    return numbers


def input_manual():
    """Menerima deret angka yang dimasukkan pengguna."""

    while True:
        raw = input(
            "\nMasukkan deret angka "
            "(pisahkan dengan spasi atau koma): "
        )

        try:
            return parse_numbers(raw)

        except ValueError as error:
            print(f"Input tidak valid: {error}")
            print("Silakan masukkan ulang.")


def input_random(n, low, high):
    """
    Menghasilkan n bilangan bulat acak
    dalam rentang low sampai high.
    """

    if n <= 0:
        raise ValueError(
            "Jumlah angka harus lebih dari 0."
        )

    if low > high:
        raise ValueError(
            "Nilai minimum tidak boleh lebih besar "
            "dari nilai maksimum."
        )

    return [
        random.randint(low, high)
        for _ in range(n)
    ]


def input_file(path):
    """
    Membaca angka dari file TXT atau CSV.
    Mengembalikan list integer.
    """

    file_path = Path(path)

    if not file_path.exists() or not file_path.is_file():
        raise FileNotFoundError(
            f"File '{path}' tidak ditemukan."
        )

    extension = file_path.suffix.lower()

    if extension not in [".txt", ".csv"]:
        raise ValueError(
            "Format file tidak didukung. "
            "Gunakan TXT atau CSV."
        )

    try:
        content = file_path.read_text(
            encoding="utf-8-sig"
        )

    except UnicodeDecodeError:
        raise ValueError(
            "File tidak dapat dibaca. "
            "Gunakan encoding UTF-8."
        ) from None

    if extension == ".txt":
        return parse_numbers(content)

    if extension == ".csv":
        rows = csv.reader(content.splitlines())

        values = []

        for row in rows:
            for cell in row:
                if cell.strip():
                    values.append(cell.strip())

        return parse_numbers(" ".join(values))


def ask_strict():
    """
    Meminta pilihan jenis subsequence.

    True  = Strict (elemen berikutnya harus lebih besar).
    False = Non-strict (elemen berikutnya boleh sama).
    """

    while True:
        print("\nPilih jenis subsequence:")
        print("1. Strict")
        print("2. Non-strict")

        choice = input("Pilihan (1/2): ").strip()

        if choice == "1":
            return True

        elif choice == "2":
            return False

        else:
            print(
                "Pilihan tidak valid. "
                "Masukkan 1 atau 2."
            )

from input_handler import (
    input_manual,
    input_random,
    input_file,
    ask_strict
)

# Import fungsi dari Anggota A
from lis import find_lis

# Import fungsi dari Anggota C
from output import show_result, show_dp_table


def display_menu():
    """Menampilkan menu utama program."""

    print("\n" + "=" * 50)
    print(" LARGEST MONOTONICALLY INCREASING SUBSEQUENCE ")
    print("=" * 50)

    print("1. Input manual")
    print("2. Input angka random")
    print("3. Input dari file TXT/CSV")
    print("0. Exit")

    print("=" * 50)


def choose_input():
    """Memilih metode input dari pengguna."""

    while True:

        display_menu()

        choice = input("Pilih menu: ").strip()

        if choice == "1":

            return input_manual()

        elif choice == "2":

            try:
                n = int(input("Jumlah angka: "))

                low = int(input("Nilai minimum: "))

                high = int(input("Nilai maksimum: "))

                numbers = input_random(n, low, high)

                print("\nAngka random berhasil dibuat:")
                print(numbers)

                return numbers

            except ValueError as error:

                print(f"\nInput tidak valid: {error}")
                print("Silakan coba kembali.")

        elif choice == "3":

            path = input(
                "Masukkan path file TXT/CSV: "
            ).strip()

            try:
                numbers = input_file(path)

                print("\nFile berhasil dibaca:")
                print(numbers)

                return numbers

            except (ValueError, FileNotFoundError) as error:

                print(f"\nGagal membaca file: {error}")
                print("Silakan coba kembali.")

        elif choice == "0":

            return None

        else:

            print(
                "\nPilihan tidak tersedia. "
                "Masukkan pilihan 0-3."
            )


def main():
    """Menjalankan program utama LIS."""

    print("\nSelamat datang di program LIS!")

    while True:

        numbers = choose_input()

        if numbers is None:
            print("\nProgram selesai.")
            break

        # Memilih jenis subsequence
        strict = ask_strict()

        # Memanggil algoritma dari Anggota A
        result = find_lis(numbers, strict=strict)

        # Menampilkan hasil dari Anggota C
        show_result(numbers, result)
        show_dp_table(numbers, result)

        # Menanyakan apakah pengguna ingin mengulang
        while True:

            again = input(
                "\nHitung deret lain? (y/n): "
            ).strip().lower()

            if again in ("y", "yes"):
                break

            elif again in ("n", "no"):
                print("\nTerima kasih telah menggunakan program!")
                return

            else:
                print(
                    "Pilihan tidak valid. "
                    "Masukkan y atau n."
                )


if __name__ == "__main__":
    main()

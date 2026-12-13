# FP-Teori-Graf-A_Kelompok-11

## Tugas Praktikum: LIS dan Knight's Tour

## Anggota dan pembagian

 | Nama | Soal 1 (LIS) | Soal 2 (Knight's Tour) |
|---|---|---|
| Rafifah Nabil Rahmadian (5025251103) | Algoritma  | GUI dan animasi |
| Jessica Febiola (5025251276)| Input dan validasi | Open tour |
| Zainab Ammar Zahra (5025251172)| Output dan pengujian | Closed tour dan fitur uji |

## Struktur file

| File |  Fungsi |
|---|---|
| `soal1-lis/lis.py` |  Pembangunan tree, pencarian jalur terpanjang |
| `soal1-lis/input_handler.py` | Input manual, acak, file, dan validasi |
| `soal1-lis/output.py` | Tampilan hasil dan tree |
| `soal1-lis/main.py` | Menu utama Soal 1 |
| `soal2-knights-tour/knight.py` | Fungsi dasar papan dan gerakan kuda |
| `soal2-knights-tour/open_tour.py` | Algoritma open tour |
| `soal2-knights-tour/closed_tour.py` | Algoritma closed tour |
| `soal2-knights-tour/gui.py` | Tampilan Tkinter dan animasi |
| `soal2-knights-tour/main.py` | Peluncur program Soal 2 |

## Cara menjalankan

| Program | Perintah |
|---|---|
| Soal 1 | `cd soal1-lis && python main.py` |
| Soal 2 | `cd soal2-knights-tour && python main.py` |
| Test | `cd <folder soal> && python -m pytest` |

Kebutuhan: Python 3.x (Tkinter sudah bawaan).

## Pendekatan Soal 1 (Largest Monotonically Increasing Subsequence)

![Soal 1](images/soal%201.1.png)
![Soal 1](images/soal%201.2.png)

Mencari **subsequence terpanjang** yang nilainya naik dari sebuah deret angka. Elemen boleh dilompati, tetapi urutannya tidak boleh diubah. Sesuai halaman 3, masalah diselesaikan dengan **tree**.

### Representasi
- Deret berupa list angka (bilangan bulat atau desimal, boleh negatif).
- Setiap node menyimpan `value`, `index` (posisi pada deret asli), dan `children`. Root bernilai kosong.
- Hasil berupa `LISResult`: panjang LIS, satu contoh LIS, semua jalur terpanjang, root tree, dan penanda node yang dilalui LIS.

### Algoritma
**1. Membangun tree**
1. Root adalah node kosong.
2. Anak root adalah semua angka pada deret, karena subsequence boleh dimulai dari angka mana saja.
3. Anak sebuah node adalah angka yang muncul **setelahnya** pada deret dan **lebih besar** darinya (mode non-strict: lebih besar atau sama).
4. Ulangi untuk setiap anak sampai tidak ada angka yang bisa ditambahkan.

**2. Mencari LIS**
1. Setiap jalur dari root ke sebuah node adalah satu subsequence naik.
2. Telusuri tree dengan **DFS**, lalu catat jalur dari root ke daun yang paling panjang.
3. Panjang jalur itu adalah panjang LIS. Jalur yang panjangnya sama dikumpulkan semua, sebab LIS tidak selalu tunggal.

### Contoh pada slide
Deret `4 1 13 7 0 2 8 11 3` menghasilkan tree 48 node.
- Anak root: 4, 1, 13, 7, 0, 2, 8, 11, 3.
- Anak node 4: 13, 7, 8, 11. Angka 1, 0, 2, dan 3 tidak ikut, karena lebih kecil dari 4.
- Panjang LIS **4**, dengan 4 jalur: `4 7 8 11`, `1 7 8 11`, `1 2 8 11`, dan `0 2 8 11`.

Keluaran program:

```
Deret       : 4 1 13 7 0 2 8 11 3
Disorot     : [4] 1 13 [7] 0 2 [8] [11] 3
Panjang LIS : 4
Jumlah LIS  : 4 (semua jalur terpanjang)
  1. 4 -> 7 -> 8 -> 11
  2. 1 -> 7 -> 8 -> 11
  3. 1 -> 2 -> 8 -> 11
  4. 0 -> 2 -> 8 -> 11
```

### Fitur
- Input **manual**, **acak** (atur jumlah dan rentang), **dari file** (.txt/.csv), atau **contoh slide**.
- Pilihan **strict** (naik murni) atau **non-strict** (boleh ada angka sama).
- **Validasi** input: kosong, bukan angka, dan file tidak ditemukan ditangani dengan pesan, tanpa error.
- Elemen LIS **disorot** pada deret asli, dan **semua** jalur terpanjang ditampilkan.
- **Tree ditampilkan** berindentasi, node yang dilalui LIS ditandai `*`.
- **Peringatan** jika angka lebih dari 18, karena tree bisa tumbuh hingga 2ⁿ node.

### Kasus khusus

| Kasus | Hasil |
|---|---|
| Deret menurun (`5 4 3 2 1`) | LIS = 1 |
| Semua angka sama, strict | LIS = 1 |
| Semua angka sama, non-strict | LIS = panjang deret |
| Satu elemen | LIS = 1 |
| Deret kosong | LIS = 0 |

### Kompleksitas
Tree memuat semua subsequence naik, sehingga pada kasus terburuk (deret yang sudah naik seluruhnya) ada 2ⁿ − 1 node. Karena itu pendekatan ini cocok untuk deret pendek dan sangat mudah divisualkan.

## Contoh input dan output (Soal 1)

| Input | Mode | Panjang LIS | Contoh hasil |
|---|---|---|---|
| `10 22 9 33 21 50 41 60` | strict | 5 | `10 22 33 50 60` |
| `5 4 3 2 1` | strict | 1 | `5` |
| `7 7 7` | strict | 1 | `7` |
| `7 7 7` | non-strict | 3 | `7 7 7` |

## Pendekatan Soal 2 (The Knight's Tour)

![Soal 2](images/soal2.png)

Seekor kuda diletakkan pada sebarang kotak papan catur, lalu bergerak dengan gerakan kuda (huruf L) sehingga **mengunjungi semua kotak tepat satu kali**. Program mendukung dua jenis tour:
- **Open tour:** perjalanan boleh berakhir di kotak mana saja.
- **Closed tour:** langkah terakhir harus berada di **attacking square**, yaitu kotak yang bisa menyerang kotak awal, sehingga rute membentuk lingkaran tertutup.

### Representasi
- Papan berukuran n x n, posisi ditulis `(baris, kolom)` mulai dari 0.
- Kuda punya 8 arah gerakan: `(±2, ±1)` dan `(±1, ±2)`.
- Hasil berupa list `(baris, kolom)` sesuai urutan langkah, atau `None` jika tidak ada solusi.

### Algoritma Open Tour
Menggunakan **heuristik Warnsdorff** dengan **backtracking** sebagai cadangan:
1. Mulai dari kotak awal dan tandai sebagai dikunjungi.
2. Dari kotak saat ini, daftar semua kotak tujuan yang masih di dalam papan dan belum dikunjungi.
3. Urutkan tujuan berdasarkan jumlah langkah lanjutan yang tersisa. **Dahulukan kotak dengan pilihan paling sedikit** (aturan Warnsdorff), supaya kotak yang sulit dijangkau dikunjungi lebih dulu sebelum terisolasi.
4. Pindah ke kotak pertama pada urutan itu. Jika buntu sebelum semua kotak terkunjungi, **mundur (backtrack)** dan coba kotak lain.
5. Selesai jika n x n kotak sudah terkunjungi.

### Algoritma Closed Tour
Sama seperti open tour, dengan syarat tambahan: kotak terakhir harus bisa menyerang kotak awal.
1. Jalankan Warnsdorff dengan **pemilihan acak** jika ada beberapa kotak yang nilainya sama.
2. Setelah semua kotak terkunjungi, periksa apakah langkah terakhir adalah langkah kuda dari kotak awal.
3. Jika bukan, ulangi dengan urutan acak yang berbeda sampai ketemu, atau berhenti setelah batas percobaan tercapai.

### Kapan tidak ada solusi
Program memberi pesan yang jelas, tidak berhenti dengan error.

| Kasus | Keterangan |
|---|---|
| Closed tour pada n ganjil | Tidak mungkin |
| Closed tour pada n < 6 | Tidak ada |
| Open tour pada papan 2x2, 3x3, 4x4 | Tidak ada |
| Open tour pada 5x5 | Hanya bisa dari kotak awal tertentu |

### Tampilan (GUI)
Dibuat dengan Tkinter:
1. Papan digambar dengan kotak berwarna selang-seling.
2. Pengguna **mengklik kotak awal** dan memilih ukuran papan serta jenis tour.
3. Rute digambar sebagai **garis antar kotak** berurutan dengan nomor langkah, seperti pada gambar di soal.
4. Rute dapat dianimasikan dengan tombol **play**, **pause**, dan pengaturan **kecepatan**.

## Contoh input dan output (Soal 2)

| Input | Ukuran papan | Jenis tour | Kotak awal | Output |
|---|---|---|---|---|
| Klik kotak awal di GUI | 8x8 | open | (0,0) | Rute 64 langkah, digambar sebagai garis antar kotak, berakhir di kotak mana saja |
| Klik kotak awal di GUI | 8x8 | closed | (0,0) | Rute 64 langkah, langkah terakhir menyerang (0,0) |
| Klik kotak awal di GUI | 6x6 | closed | (0,0) | Rute 36 langkah, langkah terakhir menyerang (0,0) |
| Klik kotak awal di GUI | 5x5 | closed | (0,0) | Pesan: closed tour tidak mungkin pada papan ganjil |
| Klik kotak awal di GUI | 4x4 | open | (0,0) | Pesan: tidak ada solusi |

Format hasil di dalam program: list `(baris, kolom)` sesuai urutan langkah, atau `None` jika tidak ada solusi.


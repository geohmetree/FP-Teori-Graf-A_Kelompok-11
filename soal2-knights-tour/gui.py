"""gui.py - Tampilan Tkinter untuk The Knight's Tour.

GUI tidak tahu cara mencari rute. Ia hanya memanggil solver dan menggambar hasilnya:
    solver(n, start, mode) -> list[(baris, kolom)] atau None
    mode: "open" atau "closed"; start: (baris, kolom) mulai dari 0.
"""
import threading
import tkinter as tk
from tkinter import ttk, messagebox

UKURAN_CANVAS = 640
UKURAN_MIN, UKURAN_MAKS = 3, 12
# jeda antar langkah (ms) untuk kecepatan 1..10
JEDA = [900, 700, 500, 350, 250, 180, 120, 80, 50, 25]

WARNA_TERANG, WARNA_GELAP = "#f0d9b5", "#b58863"
WARNA_TERANG_V, WARNA_GELAP_V = "#d8e8b0", "#9bb870"   # kotak yang sudah dikunjungi
WARNA_AWAL = "#f2c94c"
WARNA_RUTE = "#c0392b"
WARNA_TUTUP = "#1f6feb"


def _langkah_kuda(a, b):
    return (abs(a[0] - b[0]), abs(a[1] - b[1])) in ((1, 2), (2, 1))


def _tour_valid(tour, n, start, closed):
    """Cek hasil solver: semua kotak sekali, tiap langkah gerakan kuda, mulai dari start."""
    if len(tour) != n * n or len(set(tour)) != n * n or tour[0] != start:
        return False
    if any(not (0 <= r < n and 0 <= c < n) for r, c in tour):
        return False
    if any(not _langkah_kuda(tour[i], tour[i + 1]) for i in range(len(tour) - 1)):
        return False
    return not closed or _langkah_kuda(tour[-1], tour[0])


class KnightGUI:
    def __init__(self, root, solver):
        self.root = root
        self.solver = solver
        root.title("The Knight's Tour")
        root.resizable(False, False)

        self.n_var = tk.IntVar(value=8)
        self.mode_var = tk.StringVar(value="open")
        self.speed_var = tk.IntVar(value=6)
        self.numbers_var = tk.BooleanVar(value=True)

        self.tour = None        # list (baris, kolom) hasil solver
        self.closed = False
        self.step = 0           # indeks langkah yang sedang ditampilkan
        self.playing = False
        self.busy = False
        self.after_id = None

        self._buat_widget()
        self._atur_ulang_papan()
        root.protocol("WM_DELETE_WINDOW", self._tutup)

    # ---------- susunan widget ----------
    def _buat_widget(self):
        self.canvas = tk.Canvas(self.root, highlightthickness=0, bg="#444")
        self.canvas.grid(row=0, column=0, padx=10, pady=10)
        self.canvas.bind("<Button-1>", self.on_klik)

        panel = ttk.Frame(self.root, padding=(0, 10, 10, 10))
        panel.grid(row=0, column=1, sticky="n")

        atur = ttk.LabelFrame(panel, text="Pengaturan", padding=8)
        atur.pack(fill="x")
        ttk.Label(atur, text="Ukuran papan (n x n):").grid(row=0, column=0, sticky="w")
        self.spin = ttk.Spinbox(atur, from_=UKURAN_MIN, to=UKURAN_MAKS, width=4,
                                textvariable=self.n_var, state="readonly",
                                command=self.on_pengaturan_berubah)
        self.spin.grid(row=0, column=1, padx=(6, 0))
        self.rb_open = ttk.Radiobutton(atur, text="Open tour", value="open",
                                       variable=self.mode_var,
                                       command=self.on_pengaturan_berubah)
        self.rb_closed = ttk.Radiobutton(atur, text="Closed tour", value="closed",
                                         variable=self.mode_var,
                                         command=self.on_pengaturan_berubah)
        self.rb_open.grid(row=1, column=0, columnspan=2, sticky="w", pady=(6, 0))
        self.rb_closed.grid(row=2, column=0, columnspan=2, sticky="w")
        ttk.Checkbutton(atur, text="Tampilkan nomor langkah", variable=self.numbers_var,
                        command=self.gambar).grid(row=3, column=0, columnspan=2,
                                                  sticky="w", pady=(6, 0))

        anim = ttk.LabelFrame(panel, text="Animasi", padding=8)
        anim.pack(fill="x", pady=10)
        tombol = ttk.Frame(anim)
        tombol.pack(fill="x")
        self.btn_prev = ttk.Button(tombol, text="◀", width=3, command=self.langkah_mundur)
        self.btn_play = ttk.Button(tombol, text="▶ Play", width=9, command=self.play_pause)
        self.btn_next = ttk.Button(tombol, text="▶|", width=3, command=self.langkah_maju)
        self.btn_prev.pack(side="left")
        self.btn_play.pack(side="left", padx=4)
        self.btn_next.pack(side="left")
        ttk.Label(anim, text="Kecepatan:").pack(anchor="w", pady=(8, 0))
        ttk.Scale(anim, from_=1, to=10, orient="horizontal", length=170,
                  command=self.on_kecepatan).pack(anchor="w")
        self.skala = anim.winfo_children()[-1]
        self.skala.set(self.speed_var.get())
        ttk.Button(anim, text="Reset", command=self.reset).pack(fill="x", pady=(8, 0))

        self.status = ttk.Label(panel, text="", wraplength=190, justify="left")
        self.status.pack(fill="x", pady=(4, 0))

    # ---------- helper ----------
    def _n(self):
        return int(self.n_var.get())

    def _ukuran_kotak(self):
        return UKURAN_CANVAS // self._n()

    def _pusat(self, pos):
        cs = self._ukuran_kotak()
        return pos[1] * cs + cs / 2, pos[0] * cs + cs / 2

    def _set_status(self, teks, error=False):
        self.status.config(text=teks, foreground="#b00020" if error else "")

    def _kontrol_aktif(self, aktif):
        for w in (self.spin, self.rb_open, self.rb_closed,
                  self.btn_prev, self.btn_play, self.btn_next):
            w.config(state="normal" if aktif else "disabled")
        if aktif:
            self.spin.config(state="readonly")

    # ---------- event ----------
    def on_pengaturan_berubah(self):
        if self.busy:
            return
        self._atur_ulang_papan()

    def on_kecepatan(self, nilai):
        self.speed_var.set(max(1, min(10, int(round(float(nilai))))))

    def on_klik(self, event):
        if self.busy:
            return
        n, cs = self._n(), self._ukuran_kotak()
        kolom, baris = event.x // cs, event.y // cs
        if not (0 <= baris < n and 0 <= kolom < n):
            return
        mode = self.mode_var.get()
        if mode == "closed" and (n % 2 == 1 or n < 6):
            alasan = ("papan ganjil" if n % 2 == 1 else "papan lebih kecil dari 6x6")
            self._set_status(f"Closed tour tidak mungkin pada {alasan}.", error=True)
            messagebox.showwarning("Tidak mungkin",
                                   f"Closed tour tidak mungkin pada {alasan}.")
            return
        self._berhenti()
        self._cari_rute(n, (baris, kolom), mode)

    # ---------- mencari rute (di thread agar jendela tidak macet) ----------
    def _cari_rute(self, n, start, mode):
        self.busy = True
        self.tour = None
        self.gambar()
        self._kontrol_aktif(False)
        self._set_status("Mencari rute...")
        hasil = {}

        def kerja():
            try:
                hasil["tour"] = self.solver(n, start, mode)
            except Exception as e:      # jangan biarkan thread mati diam-diam
                hasil["error"] = str(e)
            hasil["selesai"] = True

        threading.Thread(target=kerja, daemon=True).start()
        self._tunggu(hasil, n, start, mode)

    def _tunggu(self, hasil, n, start, mode):
        if not hasil.get("selesai"):
            self.root.after(100, self._tunggu, hasil, n, start, mode)
            return
        self.busy = False
        self._kontrol_aktif(True)
        if "error" in hasil:
            self._set_status(f"Solver error: {hasil['error']}", error=True)
            return
        tour = hasil.get("tour")
        if not tour:
            self._set_status(f"Tidak ada solusi {mode} tour untuk papan {n}x{n} "
                             f"dari kotak {start}.", error=True)
            messagebox.showinfo("Tidak ada solusi",
                                f"Tidak ditemukan {mode} tour untuk papan {n}x{n} "
                                f"dari kotak {start}.")
            return
        tour = [tuple(p) for p in tour]
        if not _tour_valid(tour, n, start, mode == "closed"):
            self._set_status("Hasil solver tidak valid (cek open_tour/closed_tour).",
                             error=True)
            return
        self.tour, self.closed, self.step = tour, mode == "closed", 0
        self.gambar()
        self.play()

    # ---------- animasi ----------
    def play_pause(self):
        if self.busy:
            return
        if not self.tour:
            self._set_status("Klik sebuah kotak pada papan untuk memilih kotak awal.")
            return
        if self.playing:
            self._berhenti()
            self.gambar()
        else:
            if self.step >= len(self.tour) - 1:
                self.step = 0
            self.play()

    def play(self):
        self.playing = True
        self.btn_play.config(text="❚❚ Pause")
        self._tick()

    def _tick(self):
        if not self.playing:
            return
        if self.step < len(self.tour) - 1:
            self.step += 1
            self.gambar()
            self.after_id = self.root.after(JEDA[self.speed_var.get() - 1], self._tick)
        else:
            self._berhenti()
            self.gambar()

    def _berhenti(self):
        self.playing = False
        if self.after_id is not None:
            self.root.after_cancel(self.after_id)
            self.after_id = None
        self.btn_play.config(text="▶ Play")

    def langkah_maju(self):
        if self.busy or not self.tour:
            return
        self._berhenti()
        self.step = min(self.step + 1, len(self.tour) - 1)
        self.gambar()

    def langkah_mundur(self):
        if self.busy or not self.tour:
            return
        self._berhenti()
        self.step = max(self.step - 1, 0)
        self.gambar()

    def reset(self):
        if self.busy:
            return
        self._atur_ulang_papan()

    def _atur_ulang_papan(self):
        self._berhenti()
        self.tour, self.step = None, 0
        sisi = self._ukuran_kotak() * self._n()
        self.canvas.config(width=sisi, height=sisi)
        self._set_status("Pilih ukuran papan dan jenis tour, lalu klik sebuah kotak "
                         "sebagai kotak awal.")
        self.gambar()

    def _tutup(self):
        self._berhenti()
        self.root.destroy()

    # ---------- menggambar ----------
    def gambar(self):
        c, n, cs = self.canvas, self._n(), self._ukuran_kotak()
        c.delete("all")
        dikunjungi = set(self.tour[: self.step + 1]) if self.tour else set()

        for r in range(n):
            for k in range(n):
                terang = (r + k) % 2 == 0
                if (r, k) in dikunjungi:
                    warna = WARNA_TERANG_V if terang else WARNA_GELAP_V
                else:
                    warna = WARNA_TERANG if terang else WARNA_GELAP
                c.create_rectangle(k * cs, r * cs, (k + 1) * cs, (r + 1) * cs,
                                   fill=warna, outline="")
        if not self.tour:
            return

        # kotak awal
        x, y = self._pusat(self.tour[0])
        c.create_oval(x - cs * 0.38, y - cs * 0.38, x + cs * 0.38, y + cs * 0.38,
                      outline=WARNA_AWAL, width=4)

        # garis rute dari langkah 0 sampai langkah saat ini
        for i in range(self.step):
            x1, y1 = self._pusat(self.tour[i])
            x2, y2 = self._pusat(self.tour[i + 1])
            c.create_line(x1, y1, x2, y2, fill=WARNA_RUTE, width=3, capstyle="round")

        # garis penutup closed tour (langkah terakhir kembali menyerang kotak awal)
        if self.closed and self.step == len(self.tour) - 1:
            x1, y1 = self._pusat(self.tour[-1])
            x2, y2 = self._pusat(self.tour[0])
            c.create_line(x1, y1, x2, y2, fill=WARNA_TUTUP, width=3, dash=(8, 5))

        # nomor langkah
        if self.numbers_var.get() and cs >= 40:
            ukuran = max(7, cs // 6)
            for i in range(self.step + 1):
                r, k = self.tour[i]
                c.create_text(k * cs + 4, r * cs + 2, text=str(i + 1), anchor="nw",
                              fill="#222", font=("TkDefaultFont", ukuran, "bold"))

        # kuda di posisi saat ini
        x, y = self._pusat(self.tour[self.step])
        rad = cs * 0.3
        c.create_oval(x - rad, y - rad, x + rad, y + rad, fill="#222", outline="white", width=2)
        c.create_text(x, y, text="♞", fill="white", font=("Segoe UI Symbol", int(cs * 0.38)))

        total = len(self.tour)
        info = f"Langkah {self.step + 1} / {total}"
        if self.step == total - 1:
            info += "\nSelesai: semua kotak terkunjungi."
            if self.closed:
                info += "\nGaris putus-putus biru = langkah penutup ke kotak awal."
        self._set_status(info)
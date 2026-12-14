# main_gui.py
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import random
import logika_tiket as logika

try:
    from PIL import Image, ImageTk
    PIL_TERSEDIA = True
except ImportError:
    PIL_TERSEDIA = False


class AplikasiBioskopLandscape:
    def __init__(self, root):
        self.root = root
        self.root.title("TicketIn - Sistem Pemesanan Tiket Bioskop")
        self.root.geometry("1200x725")
        self.root.resizable(False, False)

        self.poster_refs = []
        self.film_terpilih = None
        self.kursi_dipilih = []
        self.tombol_kursi = {}

        self.var_jam = tk.StringVar()
        self.var_cari = tk.StringVar()
        self.var_metode = tk.StringVar(value="Cash")

        self.container = tk.Frame(self.root)
        self.container.pack(fill="both", expand=True)

        # Mulai dari Halaman Awal (Landing Page)
        self.tampilkan_halaman_awal()

    def bersihkan_halaman(self):
        self.root.unbind_all("<MouseWheel>")
        for widget in self.container.winfo_children():
            widget.destroy()

    # =========================================================================
    # HALAMAN 1: HALAMAN AWAL (WELCOME / LANDING PAGE LANDSCAPE)
    # =========================================================================
    def tampilkan_halaman_awal(self):
        self.bersihkan_halaman()

        # Coba muat gambar background jika ada
        if PIL_TERSEDIA:
            try:
                bg_img = Image.open("bg_bioskop.jpeg").resize((1200, 725))
                self.bg_photo = ImageTk.PhotoImage(bg_img)
                lbl_bg = tk.Label(self.container, image=self.bg_photo)
                lbl_bg.place(x=0, y=0, relwidth=1, relheight=1)
            except FileNotFoundError:
                pass

        frame_tengah = tk.Frame(self.container, bg="#1c1c1c", padx=50, pady=40, bd=2, relief="ridge")
        frame_tengah.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(
            frame_tengah, text="🎬 SELAMAT DATANG DI BIOSKOP ",
            font=("ALGERIAN", 20, "bold"), bg="#1c1c1c", fg="#FFD700"
        ).pack(pady=(0, 10))

        tk.Label(
            frame_tengah,
            text="Anggota Kelompok :\n Elfirda Zahrah Faradiba, Dewi Tawang Wulan, Raufi Hanif Cahya Putri",
            font=("ALGERIAN", 13), bg="#1c1c1c", fg="#dddddd", justify="center"
        ).pack(pady=(0, 30))

        frame_btn = tk.Frame(frame_tengah, bg="#1c1c1c")
        frame_btn.pack()

        tk.Button(
            frame_btn, text="🎟 MULAI PESAN TIKET", bg="#007BFF", fg="white",
            font=("Arial", 12, "bold"), width=22, height=2, cursor="hand2",
            command=self.tampilkan_halaman_katalog
        ).pack(side="left", padx=10)

        tk.Button(
            frame_btn, text="📋 RIWAYAT TRANSAKSI", bg="#28A745", fg="white",
            font=("Arial", 12, "bold"), width=22, height=2, cursor="hand2",
            command=self.buka_jendela_riwayat
        ).pack(side="left", padx=10)

    # HALAMAN 2: KATALOG 20 FILM (GRID 5 KOLOM LANDSCAPE)
    def tampilkan_halaman_katalog(self):
        self.bersihkan_halaman()
        self.var_cari.set("")

        # Header Top Bar
        header = tk.Frame(self.container, bg="#101010", pady=12, padx=20)
        header.pack(fill="x")

        tk.Button(
            header, text="← Halaman Awal", bg="#444444", fg="white",
            font=("Arial", 9, "bold"), command=self.tampilkan_halaman_awal
        ).pack(side="left")

        tk.Label(
            header, text="PILIH FILM (KLIK POSTER UNTUK MEMESAN)",
            font=("Arial", 13, "bold"), bg="#101010", fg="#FFD700"
        ).pack(side="left", padx=25)

        # Search Bar di kanan atas
        tk.Button(
            header, text="Reset", bg="#555555", fg="white",
            font=("Arial", 9, "bold"), command=self.reset_pencarian
        ).pack(side="right", padx=(5, 0))

        entry_cari = tk.Entry(header, textvariable=self.var_cari, width=25, font=("Arial", 10))
        entry_cari.pack(side="right", padx=5)
        entry_cari.bind("<KeyRelease>", lambda e: self.render_grid_film())

        tk.Label(
            header, text="Cari Film:", font=("Arial", 9, "bold"),
            bg="#101010", fg="white"
        ).pack(side="right")

        # Canvas Scrollable untuk 20 Film (5 Kolom Landscape)
        self.canvas_katalog = tk.Canvas(self.container, bg="#141414", highlightthickness=0)
        scrollbar = ttk.Scrollbar(self.container, orient="vertical", command=self.canvas_katalog.yview)
        self.frame_grid = tk.Frame(self.canvas_katalog, bg="#141414", padx=20, pady=10)

        self.frame_grid.bind(
            "<Configure>",
            lambda e: self.canvas_katalog.configure(scrollregion=self.canvas_katalog.bbox("all"))
        )
        self.canvas_katalog.create_window((0, 0), window=self.frame_grid, anchor="nw")
        self.canvas_katalog.configure(yscrollcommand=scrollbar.set)

        self.canvas_katalog.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.root.bind_all("<MouseWheel>", lambda e: self.canvas_katalog.yview_scroll(int(-1 * (e.delta / 120)), "units"))
        self.render_grid_film()

    def reset_pencarian(self):
        self.var_cari.set("")
        self.render_grid_film()

    def render_grid_film(self):
        for widget in self.frame_grid.winfo_children():
            widget.destroy()
        self.poster_refs.clear()

        daftar_film = logika.cari_film(self.var_cari.get())
        self.canvas_katalog.yview_moveto(0)

        if not daftar_film:
            tk.Label(
                self.frame_grid, text="Film tidak ditemukan.",
                font=("Times New Roman", 12, "bold"), bg="#141414", fg="#ff6b6b", pady=40
            ).pack()
            return

        kolom_maks = 5  # 5 Kolom melebar cocok untuk layar Landscape
        for idx, judul in enumerate(daftar_film):
            baris = idx // kolom_maks
            kolom = idx % kolom_maks

            card = tk.Frame(self.frame_grid, bg="#222222", padx=8, pady=8, bd=1, relief="ridge")
            card.grid(row=baris, column=kolom, padx=10, pady=10)

            nama_file = logika.ambil_poster_film(judul)
            gambar_berhasil = False

            if PIL_TERSEDIA:
                try:
                    img = Image.open(nama_file).resize((185, 225))
                    photo = ImageTk.PhotoImage(img)
                    self.poster_refs.append(photo)
                    btn_poster = tk.Button(
                        card, image=photo, bg="black", cursor="hand2",
                        command=lambda f=judul: self.tampilkan_halaman_pesan(f)
                    )
                    gambar_berhasil = True
                except FileNotFoundError:
                    pass

            if not gambar_berhasil:
                btn_poster = tk.Button(
                    card, text=judul, width=18, height=10, wraplength=130,
                    bg="#2f2f2f", fg="white", font=("Arial", 9, "bold"), cursor="hand2",
                    command=lambda f=judul: self.tampilkan_halaman_pesan(f)
                )
            btn_poster.pack()

            judul_pendek = judul if len(judul) <= 20 else judul[:18] + "..."
            harga = logika.ambil_harga_satuan(judul)
            tk.Label(
                card, text=judul_pendek, font=("Arial", 9, "bold"),
                bg="#222222", fg="white"
            ).pack(pady=(5, 0))
            tk.Label(
                card, text=f"Rp {harga:,}", font=("Arial", 8),
                bg="#222222", fg="#FFD700"
            ).pack()

    # =========================================================================
    # HALAMAN 3: PILIH JAM, KURSI & PEMBAYARAN (SPLIT KIRI - KANAN LANDSCAPE)
    # =========================================================================
    def tampilkan_halaman_pesan(self, judul_film):
        self.bersihkan_halaman()
        self.film_terpilih = judul_film
        self.kursi_dipilih = []
        self.tombol_kursi = {}
        self.var_metode.set("Cash")

        # Header Atas
        top_bar = tk.Frame(self.container, bg="#101010", pady=10, padx=20)
        top_bar.pack(fill="x")

        tk.Button(
            top_bar, text="← Ganti Film", bg="#444444", fg="white",
            font=("Arial", 9, "bold"), command=self.tampilkan_halaman_katalog
        ).pack(side="left")

        harga_tiket = logika.ambil_harga_satuan(judul_film)
        tk.Label(
            top_bar, text=f"{judul_film}  |  Harga Tiket: Rp {harga_tiket:,}/kursi",
            font=("Arial", 12, "bold"), bg="#101010", fg="#FFD700"
        ).pack(side="left", padx=20)

        # Frame Utama dibagi 2 Kolom (Kiri: Jam & Kursi | Kanan: Form & Pembayaran)
        main_split = tk.Frame(self.container, bg="#141414", padx=20, pady=15)
        main_split.pack(fill="both", expand=True)

        # --- PANEL KIRI: JADWAL & PETA KURSI ---
        panel_kiri = tk.Frame(main_split, bg="#1e1e1e", padx=20, pady=15, bd=1, relief="ridge")
        panel_kiri.pack(side="left", fill="both", expand=True, padx=(0, 10))

        tk.Label(
            panel_kiri, text="1. PILIH JAM TAYANG",
            font=("Arial", 10, "bold"), bg="#1e1e1e", fg="#FFD700"
        ).pack(anchor="w")

        daftar_jam = logika.ambil_jadwal_film(judul_film)
        self.var_jam.set(daftar_jam[0])

        frame_jam = tk.Frame(panel_kiri, bg="#1e1e1e")
        frame_jam.pack(anchor="w", pady=(5, 15))
        for jam in daftar_jam:
            tk.Radiobutton(
                frame_jam, text=jam, variable=self.var_jam, value=jam,
                indicatoron=0, width=8, pady=5, bg="#333333", fg="white",
                selectcolor="#007BFF", font=("Arial", 9, "bold"),
                command=self.reset_tampilan_kursi
            ).pack(side="left", padx=4)

        tk.Label(
            panel_kiri, text="2. PILIH KURSI BIOSKOP",
            font=("Arial", 10, "bold"), bg="#1e1e1e", fg="#FFD700"
        ).pack(anchor="w", pady=(0, 8))

        tk.Label(
            panel_kiri, text="[   LAYAR BIOSKOP   ]",
            bg="#555555", fg="white", width=46, font=("Arial", 9, "bold")
        ).pack(pady=(0, 12))

        frame_kursi = tk.Frame(panel_kiri, bg="#1e1e1e")
        frame_kursi.pack()

        # Grid Kursi 7 Baris x 10 Kolom (70 Kursi)
        for r, baris in enumerate(["A", "B", "C", "D", "E", "F", "G"]):
            for c in range(1, 11):
                kode = f"{baris}{c}"
                btn = tk.Button(
                    frame_kursi, text=kode, width=5, height=2, bg="lightgreen",
                    font=("Arial", 9, "bold"), command=lambda k=kode: self.klik_kursi(k)
                )
                # Beri jarak lorong tengah antara kolom 3 dan 4
                jarak_kiri = 15 if c == 6 else 4
                btn.grid(row=r, column=c, padx=(jarak_kiri, 4), pady=5)
                self.tombol_kursi[kode] = btn

        # Legenda Warna Kursi
        frame_legenda = tk.Frame(panel_kiri, bg="#1e1e1e")
        frame_legenda.pack(pady=(15, 0))
        tk.Label(frame_legenda, text="■ Tersedia", fg="lightgreen", bg="#1e1e1e", font=("Arial", 9, "bold")).pack(side="left", padx=10)
        tk.Label(frame_legenda, text="■ Dipilih", fg="yellow", bg="#1e1e1e", font=("Arial", 9, "bold")).pack(side="left", padx=10)
        tk.Label(frame_legenda, text="■ Sudah Ditempati", fg="#ff4d4d", bg="#1e1e1e", font=("Arial", 9, "bold")).pack(side="left", padx=10)

        # --- PANEL KANAN: DATA PEMESAN & PEMBAYARAN (CASH / QRIS) ---
        panel_kanan = tk.Frame(main_split, bg="#1e1e1e", padx=20, pady=15, bd=1, relief="ridge", width=360)
        panel_kanan.pack(side="right", fill="both")
        panel_kanan.pack_propagate(False)

        tk.Label(
            panel_kanan, text="3. DATA & PEMBAYARAN",
            font=("Arial", 10, "bold"), bg="#1e1e1e", fg="#FFD700"
        ).pack(anchor="w", pady=(0, 8))

        tk.Label(panel_kanan, text="Nama Pemesan:", font=("Arial", 9, "bold"), bg="#1e1e1e", fg="white").pack(anchor="w")
        self.entry_nama = tk.Entry(panel_kanan, font=("Arial", 10))
        self.entry_nama.pack(fill="x", pady=(2, 10))

        # Ringkasan Kursi & Total
        self.label_kursi_pilih = tk.Label(panel_kanan, text="Kursi Dipilih: -", font=("Arial", 9), bg="#1e1e1e", fg="#cccccc", wraplength=310, justify="left")
        self.label_kursi_pilih.pack(anchor="w")

        self.label_total = tk.Label(panel_kanan, text="Total Tagihan: Rp 0", font=("Arial", 13, "bold"), bg="#1e1e1e", fg="#00d2ff")
        self.label_total.pack(anchor="w", pady=(2, 10))

        # Pilihan Metode Bayar (Cash / QRIS)
        tk.Label(panel_kanan, text="Metode Pembayaran:", font=("Arial", 9, "bold"), bg="#1e1e1e", fg="white").pack(anchor="w")
        frame_radio = tk.Frame(panel_kanan, bg="#1e1e1e")
        frame_radio.pack(anchor="w", pady=4)

        tk.Radiobutton(
            frame_radio, text="💵 Tunai (Cash)", variable=self.var_metode, value="Cash",
            bg="#1e1e1e", fg="white", selectcolor="#333333", font=("Arial", 9, "bold"),
            command=self.ganti_tampilan_metode
        ).pack(side="left", padx=(0, 15))

        tk.Radiobutton(
            frame_radio, text="📱 QRIS Online", variable=self.var_metode, value="QRIS",
            bg="#1e1e1e", fg="white", selectcolor="#333333", font=("Arial", 9, "bold"),
            command=self.ganti_tampilan_metode
        ).pack(side="left")

        # Container Dinamis (Isinya berubah antara Input Cash atau Gambar QRIS)
        self.frame_dinamis_bayar = tk.Frame(panel_kanan, bg="#282828", padx=10, pady=10, height=180)
        self.frame_dinamis_bayar.pack(fill="x", pady=8)
        self.frame_dinamis_bayar.pack_propagate(False)

        # Tombol Konfirmasi Bayar
        tk.Button(
            panel_kanan, text="✔ KONFIRMASI & BAYAR", bg="#28A745", fg="white",
            font=("Arial", 11, "bold"), height=2, cursor="hand2",
            command=self.proses_bayar
        ).pack(fill="x", side="bottom", pady=(5, 0))

        self.ganti_tampilan_metode()
        self.reset_tampilan_kursi()

    def ganti_tampilan_metode(self):
        for w in self.frame_dinamis_bayar.winfo_children():
            w.destroy()

        metode = self.var_metode.get()
        if metode == "Cash":
            tk.Label(self.frame_dinamis_bayar, text="Masukkan Uang Tunai (Rp):", font=("Arial", 9, "bold"), bg="#282828", fg="white").pack(anchor="w", pady=(5, 2))
            self.entry_bayar = tk.Entry(self.frame_dinamis_bayar, font=("Arial", 11, "bold"), justify="center")
            self.entry_bayar.pack(fill="x", pady=4)
            self.entry_bayar.bind("<KeyRelease>", lambda e: self.perbarui_info_harga())

            self.label_kembalian = tk.Label(self.frame_dinamis_bayar, text="Kembalian: Rp 0", font=("Arial", 11, "bold"), bg="#282828", fg="lightgreen")
            self.label_kembalian.pack(anchor="w", pady=(10, 0))
        else:
            tk.Label(self.frame_dinamis_bayar, text="Scan Kode QRIS di Bawah Ini:", font=("Arial", 9, "bold"), bg="#282828", fg="#FFD700").pack()
            qr_loaded = False
            if PIL_TERSEDIA:
                try:
                    img_qr = Image.open("qris.jpg").resize((125, 125))
                    self.qr_photo = ImageTk.PhotoImage(img_qr)
                    tk.Label(self.frame_dinamis_bayar, image=self.qr_photo, bg="white").pack(pady=4)
                    qr_loaded = True
                except FileNotFoundError:
                    pass

            if not qr_loaded:
                canvas_qr = tk.Canvas(self.frame_dinamis_bayar, width=125, height=125, bg="white", highlightthickness=1)
                canvas_qr.pack(pady=4)
                for x in range(5, 120, 8):
                    for y in range(5, 120, 8):
                        if random.choice([True, False]):
                            canvas_qr.create_rectangle(x, y, x + 8, y + 8, fill="black", outline="")

        self.perbarui_info_harga()

    def reset_tampilan_kursi(self):
        self.kursi_dipilih.clear()
        terisi = logika.ambil_kursi_terisi(self.film_terpilih, self.var_jam.get())

        for kode, btn in self.tombol_kursi.items():
            if kode in terisi:
                btn.config(bg="#ff4d4d", fg="white", state="disabled")  # Merah terkunci
            else:
                btn.config(bg="lightgreen", fg="black", state="normal")  # Hijau tersedia

        self.perbarui_info_harga()

    def klik_kursi(self, kode):
        if kode in self.kursi_dipilih:
            self.kursi_dipilih.remove(kode)
            self.tombol_kursi[kode].config(bg="lightgreen")
        else:
            self.kursi_dipilih.append(kode)
            self.tombol_kursi[kode].config(bg="yellow")

        self.perbarui_info_harga()

    def perbarui_info_harga(self):
        total = logika.hitung_total_harga(self.film_terpilih, len(self.kursi_dipilih))
        teks_kursi = ", ".join(self.kursi_dipilih) if self.kursi_dipilih else "-"
        self.label_kursi_pilih.config(text=f"Kursi Dipilih ({len(self.kursi_dipilih)}): {teks_kursi}")
        self.label_total.config(text=f"Total Tagihan: Rp {total:,}")

        if self.var_metode.get() == "Cash" and hasattr(self, "entry_bayar"):
            valid, hasil = logika.hitung_kembalian(total, self.entry_bayar.get(), "Cash")
            if valid:
                self.label_kembalian.config(text=f"Kembalian: Rp {hasil:,}", fg="lightgreen")
            else:
                self.label_kembalian.config(text="Kembalian: Nominal belum cukup", fg="#ff6b6b")

    def proses_bayar(self):
        nama = self.entry_nama.get()
        metode = self.var_metode.get()
        uang_str = self.entry_bayar.get() if metode == "Cash" else "0"

        sukses, pesan, kode_booking, struk = logika.proses_transaksi_lengkap(
            nama, self.film_terpilih, self.var_jam.get(), self.kursi_dipilih, metode, uang_str
        )

        if sukses:
            self.tampilkan_halaman_sukses(kode_booking, nama, struk)
        else:
            messagebox.showwarning("Peringatan", pesan)

    # =========================================================================
    # HALAMAN 4: SELESAI & DAPATKAN KODE TIKET (LANDSCAPE)
    # =========================================================================
    def tampilkan_halaman_sukses(self, kode_booking, nama_pemesan, teks_struk):
        self.bersihkan_halaman()

        split_sukses = tk.Frame(self.container, bg="#141414", padx=40, pady=30)
        split_sukses.pack(fill="both", expand=True)

        # Kolom Kiri: Kode Booking Besar & Tombol Aksi
        kiri = tk.Frame(split_sukses, bg="#1e1e1e", padx=25, pady=25, bd=2, relief="ridge")
        kiri.pack(side="left", fill="both", expand=True, padx=(0, 15))

        tk.Label(
            kiri, text="✔ PEMESANAN SELESAI!",
            font=("Arial", 18, "bold"), bg="#1e1e1e", fg="#28A745"
        ).pack(pady=(10, 5))

        tk.Label(
            kiri, text="Kursi pilihanmu telah berhasil dikunci.\nTunjukkan kode booking di bawah ini saat masuk studio:",
            font=("Arial", 10), bg="#1e1e1e", fg="#dddddd", justify="center"
        ).pack(pady=(0, 20))

        # Kotak Kode Tiket Unik
        box_kode = tk.Frame(kiri, bg="#111111", padx=25, pady=15, bd=2, relief="solid")
        box_kode.pack(pady=10)
        tk.Label(box_kode, text="KODE BOOKING TIKET ANDA:", font=("Arial", 9, "bold"), bg="#111111", fg="#aaaaaa").pack()
        tk.Label(box_kode, text=kode_booking, font=("Consolas", 26, "bold"), bg="#111111", fg="#FFD700").pack(pady=5)

        def unduh_tiket():
            file_tersimpan = logika.simpan_etiket_txt(kode_booking, nama_pemesan, teks_struk)
            messagebox.showinfo("Berhasil", f"E-Tiket berhasil disimpan ke file:\n{file_tersimpan}")

        tk.Button(
            kiri, text="⬇ Simpan E-Tiket (.txt)", bg="#28A745", fg="white",
            font=("Arial", 10, "bold"), width=26, height=2, cursor="hand2", command=unduh_tiket
        ).pack(pady=(20, 8))

        tk.Button(
            kiri, text="🏠 Kembali ke Halaman Awal", bg="#007BFF", fg="white",
            font=("Arial", 10, "bold"), width=26, height=2, cursor="hand2",
            command=self.tampilkan_halaman_awal
        ).pack()

        kanan = tk.Frame(split_sukses, bg="#1e1e1e", padx=20, pady=20, bd=2, relief="ridge")
        kanan.pack(side="right", fill="both", expand=True)

        tk.Label(kanan, text="RINCIAN E-TIKET", font=("Arial", 11, "bold"), bg="#1e1e1e", fg="#FFD700").pack(pady=(0, 10))
        tk.Label(
            kanan, text=teks_struk, font=("Consolas", 10),
            bg="#111111", fg="white", padx=15, pady=15, justify="left"
        ).pack(fill="both", expand=True)

    # =========================================================================
    # POP-UP RIWAYAT TRANSAKSI
    # =========================================================================
    def buka_jendela_riwayat(self):
        jendela = tk.Toplevel(self.root)
        jendela.title("Riwayat Transaksi Bioskop")
        jendela.geometry("560x450")
        jendela.resizable(True, True)

        data = logika.ambil_semua_riwayat()
        total_pendapatan = sum(item["total_harga"] for item in data)

        tk.Label(
            jendela,
            text=f"Total Transaksi: {len(data)}  |  Total Pemasukan: Rp {total_pendapatan:,}",
            font=("Arial", 10, "bold"), fg="#0056b3"
        ).pack(pady=10)

        area_teks = scrolledtext.ScrolledText(jendela, font=("Consolas", 9))
        area_teks.pack(fill="both", expand=True, padx=12, pady=(0, 12))

        if not data:
            area_teks.insert(tk.END, "Belum ada riwayat transaksi tersimpan.")
        else:
            for idx, item in enumerate(reversed(data), start=1):
                daftar_kursi = ", ".join(item["kursi"])
                kode = item.get("kode_booking", "-")
                teks = (
                    f"[{idx}] Kode: {kode} | {item['waktu']}\n"
                    f"    Pemesan : {item['nama']}\n"
                    f"    Film    : {item['film']} ({item['jam']})\n"
                    f"    Kursi   : {daftar_kursi}\n"
                    f"    Bayar   : Rp {item['total_harga']:,} ({item['metode_bayar']})\n"
                    f"----------------------------------------------------------\n"
                )
                area_teks.insert(tk.END, teks)

        area_teks.config(state="disabled")


if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiBioskopLandscape(root)
    root.mainloop()
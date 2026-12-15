<div align="center">

# 🎬 TicketIn

### Aplikasi Pemesanan Tiket Bioskop Berbasis Python

Pilih film, tentukan jadwal dan kursi, lalu dapatkan kode booking serta E-Tiket dalam satu aplikasi desktop.

<img src="https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white" alt="Python">
<img src="https://img.shields.io/badge/GUI-Tkinter-green" alt="Tkinter">
<img src="https://img.shields.io/badge/Storage-JSON-orange" alt="JSON">
<img src="https://img.shields.io/badge/Project-Pemrograman%20Dasar-purple" alt="Project Pemrograman Dasar">

</div>

---

## 📌 Tentang Proyek

**TicketIn** adalah aplikasi desktop pemesanan tiket bioskop yang dikembangkan menggunakan Python dan Tkinter. Aplikasi ini dirancang untuk membuat proses pemesanan lebih mudah dan teratur, mulai dari memilih film hingga memperoleh bukti transaksi digital.

TicketIn menyediakan katalog 20 film, pilihan jadwal tayang, denah kursi interaktif, perhitungan tagihan otomatis, pilihan pembayaran Cash dan QRIS, serta penyimpanan data transaksi menggunakan file JSON.

## ✨ Fitur Utama

- 🎞️ **Katalog 20 Film** — menampilkan daftar film, poster, dan harga tiket.
- 🔎 **Pencarian Film** — mencari judul film melalui kolom pencarian.
- 🕒 **Pilihan Jadwal Tayang** — memilih jam tayang sesuai film.
- 💺 **Kursi Interaktif** — tersedia 70 kursi (A1–G10) dengan penanda status:
  - 🟩 Hijau: kursi tersedia
  - 🟨 Kuning: kursi sedang dipilih
  - 🟥 Merah: kursi sudah dipesan
- 🧾 **Total Tagihan Otomatis** — harga tiket Rp40.000 per kursi dikalikan jumlah kursi yang dipilih.
- 💵 **Pembayaran Cash** — memasukkan uang tunai dan menghitung kembalian otomatis.
- 📱 **Pilihan QRIS** — menampilkan gambar QRIS pada halaman pembayaran.
- 🎟️ **Kode Booking** — membuat kode booking dengan format `TIX-XXXXXX`.
- 📄 **E-Tiket Digital** — menyimpan rincian tiket sebagai file `.txt`.
- 🗂️ **Riwayat Transaksi** — menyimpan dan menampilkan data transaksi yang telah dilakukan.

## 🖥️ Teknologi yang Digunakan

| Teknologi / Modul | Penggunaan |
|---|---|
| Python 3 | Bahasa pemrograman utama |
| Tkinter | Membuat antarmuka desktop (GUI) |
| Pillow (PIL) | Memuat dan mengatur ukuran poster, latar, dan gambar QR |
| JSON | Menyimpan data kursi dan riwayat transaksi |
| OS | Memeriksa keberadaan file data |
| Datetime | Mencatat waktu transaksi |
| Random | Membuat kode booking |

## 📥 Persiapan dan Instalasi

Pastikan Python 3 telah terpasang di komputer.

**1. Install Pillow**

```bash
pip install pillow
```

**2. Siapkan file proyek**

Pastikan file Python dan aset gambar berada dalam satu folder sesuai struktur proyek.

**3. Jalankan aplikasi**

Buka terminal pada folder proyek, lalu jalankan:

```bash
python main_gui.py
```

## 🎬 Panduan Penggunaan

1. Jalankan aplikasi TicketIn.
2. Pada halaman awal, klik **MULAI PESAN TIKET**.
3. Pilih film dari katalog atau gunakan kolom pencarian.
4. Pilih jam tayang yang tersedia.
5. Klik kursi berwarna hijau untuk memilih. Kursi terpilih berubah menjadi kuning.
6. Masukkan nama pemesan.
7. Pilih metode pembayaran **Cash** atau **QRIS**.
8. Jika memilih Cash, masukkan nominal uang yang dibayarkan.
9. Klik **KONFIRMASI & BAYAR** untuk memproses transaksi.
10. Setelah berhasil, catat kode booking atau klik **Simpan E-Tiket (.txt)**.
11. Untuk melihat transaksi sebelumnya, pilih **RIWAYAT TRANSAKSI** di halaman awal.

## 🗃️ Struktur Folder

```text
proyek_bioskop/
├── data_film.py                # Data film dan fungsi pengelolaan JSON
├── logika_tiket.py             # Logika pemesanan dan transaksi
├── main_gui.py                 # Antarmuka aplikasi Tkinter
├── bg_bioskop.jpeg              # Background halaman awal
├── qris.jpg                     # Gambar QRIS
├── poster_1.jpeg                # Poster film 1
├── poster_2.jpeg                # Poster film 2
├── ...                          # Poster film lainnya
├── poster_20.jpeg               # Poster film 20
├── data_kursi.json              # Data kursi yang sudah dipesan
├── riwayat_transaksi.json       # Data riwayat transaksi
└── TIX-XXXXXX_Nama_Pemesan.txt  # File E-Tiket hasil transaksi
```

> File JSON dan E-Tiket dapat dibuat atau diperbarui ketika aplikasi melakukan transaksi.

## 🔄 Alur Pemesanan

```mermaid
flowchart TD
    A([Mulai]) --> B[Halaman Awal]
    B --> C{Pilih Menu}
    C -->|Pesan Tiket| D[Katalog 20 Film]
    C -->|Riwayat| R[Tampilkan Riwayat Transaksi]
    D --> E[Pilih Film]
    E --> F[Pilih Jadwal dan Kursi]
    F --> G[Isi Nama dan Metode Pembayaran]
    G --> H{Data dan Pembayaran Valid?}
    H -->|Tidak| I[Tampilkan Peringatan]
    I --> G
    H -->|Ya| J[Hitung Tagihan dan Simpan Data JSON]
    J --> K[Kode Booking dan E-Tiket]
    K --> L{Pesan Lagi?}
    L -->|Ya| D
    L -->|Tidak| M([Selesai])
    R --> B
```

## 🧩 Pembagian Modul

### `data_film.py` — Lapisan Data
Berisi dictionary `DATA_FILM` untuk menyimpan informasi 20 film, harga, jadwal, dan nama poster. Modul ini juga mengatur pembacaan serta penyimpanan data kursi dan riwayat transaksi pada file JSON.

### `logika_tiket.py` — Lapisan Logika
Mengelola proses pencarian film, pengambilan harga dan jadwal, perhitungan total tagihan, validasi pembayaran, pemrosesan transaksi, pembuatan kode booking, dan penyimpanan E-Tiket.

### `main_gui.py` — Lapisan Antarmuka
Berisi class `AplikasiBioskopLandscape` yang mengatur tampilan aplikasi, halaman katalog, pemilihan jadwal dan kursi, input pemesan, pembayaran, halaman sukses, serta jendela riwayat transaksi.

## 📝 Catatan

- Harga tiket pada aplikasi adalah **Rp40.000 per kursi**.
- Data kursi dan transaksi disimpan secara lokal dalam file JSON.
- QRIS ditampilkan menggunakan gambar yang disediakan dalam folder proyek. Laporan proyek tidak menyebut integrasi dengan penyedia pembayaran online.
- TicketIn dibuat sebagai proyek akhir Mata Kuliah Pemrograman Dasar.

## 👥 Tim Pengembang

Proyek Akhir Mata Kuliah Pemrograman Dasar  
Program Studi Sains Data  
Fakultas Matematika dan Ilmu Pengetahuan Alam  
Universitas Negeri Surabaya — Tahun Ajaran 2025/2026

- Elfirda Zahrah Faradiba
- Raufi Hanif Cahya Putri
- Dewi Tawang Wulan

---

<div align="center">

**TicketIn — Pesan Tiket Bioskop dengan Mudah 🎥**

</div>

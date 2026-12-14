# logika_tiket.py
from datetime import datetime
import random
from data_film import (
    DATA_FILM, FILE_KURSI, FILE_RIWAYAT,
    kursi_terpesan, riwayat_transaksi, simpan_json
)

def ambil_daftar_film():
    return list(DATA_FILM.keys())

def cari_film(kata_kunci):
    kata = kata_kunci.strip().lower()
    if not kata:
        return list(DATA_FILM.keys())
    return [judul for judul in DATA_FILM.keys() if kata in judul.lower()]

def ambil_harga_satuan(judul_film):
    return DATA_FILM[judul_film]["harga"]

def ambil_jadwal_film(judul_film):
    return DATA_FILM[judul_film]["jadwal"]

def ambil_poster_film(judul_film):
    return DATA_FILM[judul_film]["poster"]

def ambil_kursi_terisi(judul_film, jam):
    kunci = f"{judul_film}_{jam}"
    return kursi_terpesan.get(kunci, [])

def ambil_semua_riwayat():
    return riwayat_transaksi

def hitung_total_harga(judul_film, jumlah_kursi):
    return DATA_FILM[judul_film]["harga"] * jumlah_kursi

def hitung_kembalian(total_harga, uang_bayar_str, metode):
    if metode == "QRIS":
        return True, 0
    try:
        uang_bayar = int(uang_bayar_str)
        if uang_bayar < total_harga:
            return False, "Uang tunai kurang dari total tagihan!"
        return True, uang_bayar - total_harga
    except ValueError:
        return False, "Masukkan nominal uang tunai berupa angka!"

def buat_kode_booking():
    angka_acak = random.randint(100000, 999999)
    return f"TIX-{angka_acak}"

def proses_transaksi_lengkap(nama_pemesan, judul_film, jam, daftar_kursi_baru, metode, uang_bayar_str):
    if not nama_pemesan.strip():
        return False, "Nama pemesan wajib diisi!", "", ""
    if not daftar_kursi_baru:
        return False, "Pilih minimal 1 kursi terlebih dahulu!", "", ""

    total = hitung_total_harga(judul_film, len(daftar_kursi_baru))
    valid_bayar, hasil_kembalian = hitung_kembalian(total, uang_bayar_str, metode)
    
    if not valid_bayar:
        return False, hasil_kembalian, "", ""

    uang_dibayar = total if metode == "QRIS" else int(uang_bayar_str)
    waktu_sekarang = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    kode_booking = buat_kode_booking()

    # 1. Kunci kursi agar berubah merah permanen di JSON
    kunci = f"{judul_film}_{jam}"
    if kunci not in kursi_terpesan:
        kursi_terpesan[kunci] = []
    kursi_terpesan[kunci].extend(daftar_kursi_baru)
    simpan_json(FILE_KURSI, kursi_terpesan)

    # 2. Simpan riwayat transaksi lengkap
    data_baru = {
        "kode_booking": kode_booking,
        "waktu": waktu_sekarang,
        "nama": nama_pemesan.strip(),
        "film": judul_film,
        "jam": jam,
        "kursi": list(daftar_kursi_baru),
        "total_harga": total,
        "metode_bayar": metode,
        "uang_bayar": uang_dibayar,
        "kembalian": hasil_kembalian
    }
    riwayat_transaksi.append(data_baru)
    simpan_json(FILE_RIWAYAT, riwayat_transaksi)

    struk = (
        f"========================================\n"
        f"           E-TIKET BIOSKOP              \n"
        f"========================================\n"
        f"Kode Tiket : {kode_booking}\n"
        f"Waktu      : {waktu_sekarang}\n"
        f"Nama       : {nama_pemesan.strip()}\n"
        f"Film       : {judul_film}\n"
        f"Jam Tayang : {jam}\n"
        f"Kursi      : {', '.join(daftar_kursi_baru)}\n"
        f"----------------------------------------\n"
        f"Total      : Rp {total:,}\n"
        f"Metode     : {metode}\n"
        f"Bayar      : Rp {uang_dibayar:,}\n"
        f"Kembalian  : Rp {hasil_kembalian:,}\n"
        f"========================================"
    )
    return True, "Transaksi Berhasil!", kode_booking, struk

def simpan_etiket_txt(kode_booking, nama_pemesan, teks_struk):
    nama_bersih = "".join(c for c in nama_pemesan if c.isalnum() or c in (" ", "_")).strip().replace(" ", "_")
    if not nama_bersih:
        nama_bersih = "Penonton"
    nama_file = f"{kode_booking}_{nama_bersih}.txt"

    with open(nama_file, "w", encoding="utf-8") as file:
        file.write(teks_struk)

    return nama_file
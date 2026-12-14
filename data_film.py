# data_film.py
import json
import os

FILE_KURSI = "data_kursi.json"
FILE_RIWAYAT = "riwayat_transaksi.json"

DATA_FILM = {
    "1. The Hunger Games: Sunrise on the Reaping": {"harga": 40000, "jadwal": ["13:00", "16:00", "19:30"], "poster": "poster_1.jpeg"},
    "2. Hamka: Awal Mula": {"harga": 40000, "jadwal": ["14:00", "17:30", "21:00"], "poster": "poster_2.jpeg"},
    "3. Ramayana - Director's Cut": {"harga": 40000, "jadwal": ["12:00", "15:00", "18:00"], "poster": "poster_3.jpeg"},
    "4. People Pleaser: Si Paling Gak Enakan": {"harga": 40000, "jadwal": ["13:15", "16:15", "19:45"], "poster": "poster_4.jpeg"},
    "5. Seporsi Mie Ayam Sebelum Mati": {"harga": 40000, "jadwal": ["15:00", "18:30", "21:30"], "poster": "poster_5.jpeg"},
    "6. Godzilla Minus Zero": {"harga": 40000, "jadwal": ["12:30", "16:30", "20:30"], "poster": "poster_6.jpeg"},
    "7. Gak Ada Matinya": {"harga": 40000, "jadwal": ["11:00", "14:00", "17:00"], "poster": "poster_7.jpeg"},
    "8. Look Back": {"harga": 40000, "jadwal": ["18:00", "20:15", "22:30"], "poster": "poster_8.jpeg"},
    "9. Laut Bercerita": {"harga": 40000, "jadwal": ["13:00", "15:30", "19:00"], "poster": "poster_9.jpeg"},
    "10. Fjord": {"harga": 40000, "jadwal": ["14:30", "17:30", "20:30"], "poster": "poster_10.jpeg"},
    "11. The Cat In The Hat": {"harga": 40000, "jadwal": ["15:00", "19:00"], "poster": "poster_11.jpeg"},
    "12. 3726 MDPL": {"harga": 40000, "jadwal": ["11:30", "14:30", "17:30"], "poster": "poster_12.jpeg"},
    "13. HEXED": {"harga": 40000, "jadwal": ["13:45", "17:00", "20:15"], "poster": "poster_13.jpeg"},
    "14. EBENEZER": {"harga": 40000, "jadwal": ["12:45", "15:45", "18:45"], "poster": "poster_14.jpeg"},
    "15. Avengers: Doomsday": {"harga": 40000, "jadwal": ["17:00", "19:30", "22:00"], "poster": "poster_15.jpeg"},
    "16. Dune: Part Three": {"harga": 40000, "jadwal": ["12:00", "14:30", "17:00"], "poster": "poster_16.jpeg"},
    "17. 12 Mile : Guiding The Archipelago": {"harga": 40000, "jadwal": ["13:30", "16:30", "19:30"], "poster": "poster_17.jpeg"},
    "18. Hungry Ghost Festival": {"harga": 40000, "jadwal": ["12:15", "15:15", "18:15"], "poster": "poster_18.jpeg"},
    "19. Focker In Law": {"harga": 40000, "jadwal": ["16:00", "19:00", "21:45"], "poster": "poster_19.jpeg"},
    "20. Sumpah Darah": {"harga": 40000, "jadwal": ["11:15", "14:15", "17:15"], "poster": "poster_20.jpeg"},
}

def muat_json(nama_file, default_kosong):
    if os.path.exists(nama_file):
        try:
            with open(nama_file, "r", encoding="utf-8") as file:
                return json.load(file)
        except json.JSONDecodeError:
            return default_kosong
    return default_kosong

def simpan_json(nama_file, data):
    with open(nama_file, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

kursi_terpesan = muat_json(FILE_KURSI, {})
riwayat_transaksi = muat_json(FILE_RIWAYAT, [])
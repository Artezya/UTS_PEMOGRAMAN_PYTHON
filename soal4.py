def jadwal_hari(hari):
    jadwal = {
        "senin": ["Algoritma", "Matematika Dasar"],
        "selasa": ["Basis Data", "Bahasa Inggris"],
        "rabu": ["Pemrograman Visual", "Statistika"],
        "kamis": ["Kecerdasan Buatan", "pemograman Python"],
        "jumat": ["Pemrograman Web", "Aljabar Linier"]
    }

    hari = hari.lower()

    if hari in jadwal:
        print(f"Jadwal hari {hari.capitalize()}: {jadwal[hari]}")
    else:
        print("Hari tidak ditemukan dalam jadwal.")

hari_input = input("Masukkan nama hari (contoh: Senin): ")
jadwal_hari(hari_input)
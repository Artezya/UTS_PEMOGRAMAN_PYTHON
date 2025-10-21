import os
import csv
import json
import logging

# Konfigurasi logging
logging.basicConfig(
    level=logging.INFO,
    format='%(levelname)s: %(message)s'
)

try:
    logging.info("Program dimulai...")

    # Membuat folder data 
    os.makedirs("data", exist_ok=True)

    # Menulis file CSV data
    with open("data/presensi.csv", mode="w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["nim", "nama", "hadir_uts"])
        writer.writerow(["230101001", "Hanif", 1])
        writer.writerow(["230101002", "Putra", 0])
        writer.writerow(["230101003", "Yoma", 1])
        writer.writerow(["230101004", "Yordan", 1])
        writer.writerow(["230101005", "Reza", 0])
        writer.writerow(["230101006", "Desta", 1])
        writer.writerow(["230101007", "Dian", 1])
        writer.writerow(["230101008", "Eka", 0])
        writer.writerow(["230101009", "Kevin", 1])
        writer.writerow(["230101010", "Budi", 1])
    logging.info("File presensi.csv berhasil dibuat.")

    # Membaca kembali CSV dan menghitung ringkasan
    with open("data/presensi.csv", mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        data = list(reader)

    total = len(data)
    hadir = sum(int(row["hadir_uts"]) for row in data)
    persentase = (hadir / total) * 100

    ringkasan = {
        "total_mahasiswa": total,
        "hadir": hadir,
        "persentase_hadir": persentase
    }

    # Simpan hasil ke file JSON
    with open("data/ringkasan.json", mode="w", encoding="utf-8") as f:
        json.dump(ringkasan, f, indent=4)
    logging.info("File ringkasan.json berhasil disimpan.")

    logging.info("Program selesai dengan sukses.")

except Exception as e:
    logging.error(f"Terjadi kesalahan: {e}")

# Soal Praktik 4: Sistem Logging dengan Rotasi Harian
# Nama: [Isi Namamu]
# NIM: [Isi NIM-mu]

import os
from datetime import datetime

def tulis_log(pesan, level="INFO"):
    """Menulis pesan log ke file. File akan berganti otomatis setiap hari."""
    
    # 1. Ambil waktu saat ini
    sekarang = datetime.now()
    
    # 2. Buat nama file berdasarkan tanggal (Format: log_2026-12-25.txt)
    # Ini adalah konsep rotasi file sederhana. Besok file-nya akan jadi log_2026-12-26.txt
    nama_file = f"log_{sekarang.strftime('%Y-%m-%d')}.txt"
    
    # 3. Format pesan log sesuai permintaan soal: [timestamp][LEVEL] pesan
    timestamp = sekarang.strftime('%Y-%m-%d %H:%M:%S')
    format_log = f"[{timestamp}][{level}] {pesan}\n"
    
    # 4. Tulis ke file
    # PENTING: Gunakan mode "a" (append) agar log lama tidak tertimpa/hilang!
    try:
        with open(nama_file, mode="a", encoding="utf-8") as file:
            file.write(format_log)
        print(f"✅ Log berhasil ditulis ke '{nama_file}'")
    except Exception as e:
        print(f"❌ Gagal menulis log: {e}")

# Jalankan program
if __name__ == "__main__":
    print("=== Sistem Logging Sederhana ===\n")
    
    # Simulasi berbagai aktivitas sistem
    tulis_log("Sistem berhasil dinyalakan (startup).", "INFO")
    tulis_log("User 'Aisma' berhasil login ke dashboard.", "INFO")
    tulis_log("Gagal terhubung ke database utama (timeout).", "ERROR")
    tulis_log("Melakukan backup data otomatis ke cloud.", "WARNING")
    tulis_log("User 'Aisma' logout dari sistem.", "INFO")
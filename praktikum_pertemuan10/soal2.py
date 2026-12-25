# Soal Praktik 2: Update Konfigurasi JSON dengan Error Handling
# Nama: [Isi Namamu]
# NIM: [Isi NIM-mu]

import json

def update_konfigurasi(nama_file):
    print("=== Program Update Konfigurasi Sistem ===\n")
    
    # Blok Try-Except untuk menangani error (Sesuai Bab 7 Modul)
    try:
        # 1. Membaca file JSON
        with open(nama_file, "r", encoding="utf-8") as file:
            config = json.load(file) # Mengubah JSON menjadi Dictionary Python
            
        print("✅ File konfigurasi berhasil dibaca.")
        print(f"Mode debug awal: {config['debug_mode']}")
        print(f"Port database awal: {config['database']['port']}\n")
        
        # 2. Memodifikasi nilai konfigurasi di memori
        config["debug_mode"] = False # Matikan mode debug
        config["database"]["port"] = 5433 # Ganti port database
        config["last_updated"] = "2026-12-25" # Tambah key baru
        
        print("🔧 Konfigurasi berhasil dimodifikasi di memori.")
        
        # 3. Menyimpan kembali ke file JSON
        with open(nama_file, "w", encoding="utf-8") as file:
            # indent=2 agar rapi, ensure_ascii=False agar karakter khusus aman
            json.dump(config, file, indent=2, ensure_ascii=False)
            
        print(f"💾 Konfigurasi baru berhasil disimpan ke '{nama_file}'.")
        
    # Menangani Error jika file tidak ditemukan
    except FileNotFoundError:
        print(f"❌ Error: File '{nama_file}' tidak ditemukan! Pastikan file sudah dibuat.")
        
    # Menangani Error jika format JSON rusak/tidak valid
    except json.JSONDecodeError:
        print(f"❌ Error: File '{nama_file}' bukan format JSON yang valid atau isinya rusak!")
        
    # Menangani error lain yang tidak terduga
    except Exception as e:
        print(f"❌ Terjadi kesalahan tak terduga: {e}")

# Jalankan program
if __name__ == "__main__":
    update_konfigurasi("config.json")
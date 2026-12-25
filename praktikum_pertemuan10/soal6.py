# Soal Praktik 6: Kelas FileManager dengan pathlib
# Nama: [Isi Namamu]
# NIM: [Isi NIM-mu]

import csv
import json
import shutil
from pathlib import Path

class FileManager:
    """Kelas utilitas untuk manajemen file CSV dan JSON."""
    
    def __init__(self, base_folder="data_folder"):
        # Menggunakan pathlib untuk membuat folder otomatis jika belum ada
        self.base_dir = Path(base_folder)
        self.base_dir.mkdir(exist_ok=True)
        print(f"📂 FileManager siap di folder: {self.base_dir.absolute()}\n")

    # 1. Read CSV
    def read_csv(self, filename):
        filepath = self.base_dir / filename
        try:
            # Best practice: newline="" dan encoding="utf-8"
            with open(filepath, mode="r", newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                return list(reader)
        except FileNotFoundError:
            print(f"❌ Error: File '{filename}' tidak ditemukan!")
            return []
        except Exception as e:
            print(f"❌ Gagal membaca CSV: {e}")
            return []

    # 2. Write CSV
    def write_csv(self, filename, data, fieldnames):
        filepath = self.base_dir / filename
        try:
            with open(filepath, mode="w", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(file, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(data)
            print(f"✅ Berhasil menulis CSV: '{filename}'")
        except Exception as e:
            print(f"❌ Gagal menulis CSV: {e}")

    # 3. Read JSON
    def read_json(self, filename):
        filepath = self.base_dir / filename
        try:
            with open(filepath, mode="r", encoding="utf-8") as file:
                return json.load(file)
        except FileNotFoundError:
            print(f"❌ Error: File '{filename}' tidak ditemukan!")
            return {}
        except json.JSONDecodeError:
            print(f"❌ Error: Format JSON '{filename}' rusak!")
            return {}

    # 4. Write JSON
    def write_json(self, filename, data):
        filepath = self.base_dir / filename
        try:
            with open(filepath, mode="w", encoding="utf-8") as file:
                # Best practice: indent=4 dan ensure_ascii=False
                json.dump(data, file, indent=4, ensure_ascii=False)
            print(f"✅ Berhasil menulis JSON: '{filename}'")
        except Exception as e:
            print(f"❌ Gagal menulis JSON: {e}")

    # 5. Backup File
    def backup(self, filename):
        src = self.base_dir / filename
        dst = self.base_dir / f"{filename}.backup"
        try:
            if src.exists():
                shutil.copy2(src, dst) # copy2 mempertahankan metadata file
                print(f"💾 Backup berhasil dibuat: '{dst.name}'")
            else:
                print(f"⚠️ File '{filename}' tidak ada, tidak bisa di-backup.")
        except Exception as e:
            print(f"❌ Gagal backup: {e}")

    # 6. Restore File
    def restore(self, filename):
        src = self.base_dir / f"{filename}.backup"
        dst = self.base_dir / filename
        try:
            if src.exists():
                shutil.copy2(src, dst)
                print(f"♻️ Restore berhasil dari '{src.name}' ke '{filename}'")
            else:
                print(f"⚠️ File backup '{filename}.backup' tidak ditemukan!")
        except Exception as e:
            print(f"❌ Gagal restore: {e}")


# --- BLOK TESTING ---
if __name__ == "__main__":
    print("=== Testing Kelas FileManager ===\n")
    
    # Inisialisasi kelas (otomatis buat folder 'data_folder')
    fm = FileManager("data_folder")

    # 1. Test Write & Read CSV
    data_csv = [
        {"NIM": "22001", "Nama": "Andi"},
        {"NIM": "22002", "Nama": "Budi"}
    ]
    fm.write_csv("mhs.csv", data_csv, ["NIM", "Nama"])
    print(f"Isi CSV: {fm.read_csv('mhs.csv')}\n")

    # 2. Test Write & Read JSON
    data_json = {"status": "aktif", "user": "Aisma"}
    fm.write_json("config.json", data_json)
    print(f"Isi JSON: {fm.read_json('config.json')}\n")

    # 3. Test Backup & Restore
    fm.backup("config.json")
    
    # Kita "rusak" file aslinya dulu untuk simulasi
    fm.write_json("config.json", {"status": "rusak"}) 
    print(f"Isi JSON setelah dirusak: {fm.read_json('config.json')}\n")
    
    # Kembalikan dari backup
    fm.restore("config.json")
    print(f"Isi JSON setelah di-restore: {fm.read_json('config.json')}\n")
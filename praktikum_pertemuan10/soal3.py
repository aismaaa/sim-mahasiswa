# Soal Praktik 3: Konversi CSV ke JSON
# Nama: [Isi Namamu]
# NIM: [Isi NIM-mu]

import csv
import json

def convert_csv_to_json(csv_file, json_file):
    """Membaca file CSV dan menyimpannya sebagai file JSON."""
    print(f"🔄 Memproses konversi dari '{csv_file}' ke '{json_file}'...")
    
    try:
        # 1. Membaca file CSV
        # newline='' dan encoding='utf-8' adalah best practice untuk CSV
        with open(csv_file, mode="r", newline="", encoding="utf-8") as file_csv:
            reader = csv.DictReader(file_csv)
            
            # Mengubah DictReader menjadi List of Dictionaries
            data_mahasiswa = list(reader) 
            
        print(f"✅ Berhasil membaca {len(data_mahasiswa)} data dari CSV.\n")
        
        # 2. Menulis ke file JSON
        # ensure_ascii=False agar karakter Indonesia tidak di-escape jadi \uXXXX
        # indent=4 agar format JSON rapi (pretty-print)
        with open(json_file, mode="w", encoding="utf-8") as file_json:
            json.dump(data_mahasiswa, file_json, indent=4, ensure_ascii=False)
            
        print(f"💾 Berhasil menyimpan data ke '{json_file}'!")
        
    except FileNotFoundError:
        print(f"❌ Error: File '{csv_file}' tidak ditemukan!")
    except Exception as e:
        print(f"❌ Terjadi kesalahan tak terduga: {e}")

# Jalankan program
if __name__ == "__main__":
    convert_csv_to_json("data_mahasiswa.csv", "output_mahasiswa.json")
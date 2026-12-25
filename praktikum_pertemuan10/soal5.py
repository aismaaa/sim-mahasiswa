# Soal Praktik 5: Menggabungkan Data CSV dan Validasi ke JSON
# Nama: [Isi Namamu]
# NIM: [Isi NIM-mu]

import csv
import json

def baca_csv_aman(nama_file):
    """Membaca CSV dengan error handling."""
    try:
        with open(nama_file, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            return list(reader)
    except FileNotFoundError:
        print(f"❌ Error: File '{nama_file}' tidak ditemukan!")
        return None
    except Exception as e:
        print(f"❌ Gagal membaca '{nama_file}': {e}")
        return None

def gabung_dan_validasi(data_mhs, data_nilai):
    """Menggabungkan data berdasarkan NIM dan melakukan validasi."""
    print("\n🔍 Memproses dan memvalidasi data...")
    
    # Ubah data nilai menjadi dictionary agar pencarian cepat (O(1))
    # Key = NIM, Value = Dictionary data nilai
    dict_nilai = {row["NIM"]: row for row in data_nilai}
    
    data_gabungan = []
    data_valid = 0
    data_invalid = 0

    for mhs in data_mhs:
        nim = mhs["NIM"]
        
        # Validasi 1: Cek apakah NIM ada di kedua file
        if nim not in dict_nilai:
            print(f"⚠️ Peringatan: NIM {nim} ({mhs['Nama']}) tidak memiliki data nilai. Dilewati.")
            data_invalid += 1
            continue
            
        nilai = dict_nilai[nim]
        
        # Validasi 2: Cek tipe data/range IPK (Fail-fast principle)
        try:
            ipk = float(nilai["IPK"])
            if not (0.0 <= ipk <= 4.0):
                raise ValueError("IPK di luar rentang 0.0 - 4.0")
        except ValueError as e:
            print(f"❌ Data NIM {nim} tidak valid (IPK): {e}")
            data_invalid += 1
            continue

        # Jika lolos validasi, gabungkan dictionary
        # Kita gabungkan data mahasiswa dan data nilai
        record_lengkap = {
            "NIM": nim,
            "Nama": mhs["Nama"],
            "Prodi": mhs["Prodi"],
            "IPK": ipk,
            "Semester": int(nilai["Semester"])
        }
        data_gabungan.append(record_lengkap)
        data_valid += 1

    print(f"✅ Pemrosesan selesai. {data_valid} data valid, {data_invalid} data dilewati.\n")
    return data_gabungan

def simpan_ke_json(data, nama_file):
    """Menyimpan data ke format JSON."""
    try:
        with open(nama_file, mode="w", encoding="utf-8") as file:
            # indent=4 agar rapi, ensure_ascii=False agar aman untuk teks Indonesia
            json.dump(data, file, indent=4, ensure_ascii=False)
        print(f"💾 Data berhasil disimpan ke '{nama_file}'!")
    except Exception as e:
        print(f"❌ Gagal menyimpan JSON: {e}")

# Jalankan program
if __name__ == "__main__":
    print("=== Program Integrasi Data Mahasiswa & Nilai ===\n")
    
    # 1. Baca kedua file CSV
    data_mhs = baca_csv_aman("data_mahasiswa.csv")
    data_nilai = baca_csv_aman("data_nilai.csv")
    
    # Jika salah satu file gagal dibaca, hentikan program
    if data_mhs is None or data_nilai is None:
        print("🛑 Program dihentikan karena ada file yang hilang.")
    else:
        # 2. Gabungkan dan validasi
        hasil_gabungan = gabung_dan_validasi(data_mhs, data_nilai)
        
        # 3. Simpan ke JSON (hanya jika ada data valid)
        if hasil_gabungan:
            simpan_ke_json(hasil_gabungan, "output_mahasiswa_lengkap.json")
        else:
            print("Tidak ada data valid untuk disimpan.")
# Soal Praktik 1: Rata-rata Gaji per Jabatan (CSV)
# Nama: [Isi Namamu]
# NIM: [Isi NIM-mu]

import csv

def hitung_rata_rata_gaji(nama_file):
    """Membaca CSV dan menghitung rata-rata gaji per jabatan."""
    
    # Dictionary untuk menyimpan total gaji dan jumlah orang per jabatan
    data_jabatan = {}
    
    # Best Practice: Selalu gunakan newline='' dan encoding='utf-8' untuk CSV
    try:
        with open(nama_file, mode="r", newline="", encoding="utf-8") as file:
            # Menggunakan DictReader agar bisa akses data berdasarkan nama kolom (Header)
            reader = csv.DictReader(file)
            
            for baris in reader:
                jabatan = baris["Jabatan"]
                # Ubah string gaji menjadi integer/float
                gaji = int(baris["Gaji"]) 
                
                # Akumulasi data ke dalam dictionary
                if jabatan in data_jabatan:
                    data_jabatan[jabatan]["total"] += gaji
                    data_jabatan[jabatan]["jumlah"] += 1
                else:
                    data_jabatan[jabatan] = {"total": gaji, "jumlah": 1}
                    
    except FileNotFoundError:
        print(f"Error: File '{nama_file}' tidak ditemukan!")
        return

    # Menampilkan Hasil
    print("=== Laporan Rata-Rata Gaji per Jabatan ===\n")
    print(f"{'Jabatan':<15} | {'Total Gaji':<15} | {'Jumlah Karyawan':<15} | {'Rata-Rata'}")
    print("-" * 65)
    
    for jabatan, info in data_jabatan.items():
        rata_rata = info["total"] / info["jumlah"]
        # Format angka dengan pemisah ribuan
        print(f"{jabatan:<15} | Rp{info['total']:<13,} | {info['jumlah']:<15} | Rp{rata_rata:,.0f}")

# Jalankan program
if __name__ == "__main__":
    hitung_rata_rata_gaji("data_karyawan.csv")
# Soal Praktik 1: Simulasi Nilai Ujian dengan NumPy & Matplotlib
# Nama: Aisma Haidy Putri
# NPM: 20241320001

import numpy as np
import matplotlib.pyplot as plt

def main():
    print("=== Simulasi Distribusi Nilai Ujian ===\n")
    
    # 1. Simulasi 10.000 nilai ujian (Distribusi Normal)
    # mean = 75, std (standar deviasi) = 10
    np.random.seed(42) # Agar hasil simulasi konsisten setiap dijalankan
    nilai_ujian = np.random.normal(loc=75, scale=10, size=10000)
    
    # Batasi nilai maksimal 100 dan minimal 0 (biar realistis)
    nilai_ujian = np.clip(nilai_ujian, 0, 100)
    
    total_mahasiswa = len(nilai_ujian)
    
    # 2. Hitung persentase per kategori
    # Menggunakan Boolean Indexing NumPy (sangat cepat!)
    nilai_A = np.sum(nilai_ujian > 85)
    nilai_B = np.sum((nilai_ujian >= 70) & (nilai_ujian <= 85))
    nilai_C = np.sum((nilai_ujian >= 55) & (nilai_ujian < 70))
    nilai_D = np.sum(nilai_ujian < 55)
    
    persentase_A = (nilai_A / total_mahasiswa) * 100
    persentase_B = (nilai_B / total_mahasiswa) * 100
    persentase_C = (nilai_C / total_mahasiswa) * 100
    persentase_D = (nilai_D / total_mahasiswa) * 100
    
    print(f"Total Data Simulasi: {total_mahasiswa} mahasiswa\n")
    print(f"Persentase Nilai A (>85)  : {persentase_A:.2f}%")
    print(f"Persentase Nilai B (70-85): {persentase_B:.2f}%")
    print(f"Persentase Nilai C (55-70): {persentase_C:.2f}%")
    print(f"Persentase Nilai D (<55)  : {persentase_D:.2f}%")
    
    # 3. Visualisasi dengan Histogram
    plt.figure(figsize=(10, 6))
    
    # Membuat histogram
    plt.hist(nilai_ujian, bins=30, color='skyblue', edgecolor='black', alpha=0.7)
    
    # Menambahkan garis batas kategori agar visual lebih informatif
    plt.axvline(85, color='green', linestyle='--', label='Batas A (>85)')
    plt.axvline(70, color='blue', linestyle='--', label='Batas B (70)')
    plt.axvline(55, color='orange', linestyle='--', label='Batas C (55)')
    
    # Kustomisasi plot
    plt.title("Distribusi Nilai Ujian (Simulasi 10.000 Mahasiswa)", fontsize=14, fontweight='bold')
    plt.xlabel("Nilai Ujian", fontsize=12)
    plt.ylabel("Frekuensi (Jumlah Mahasiswa)", fontsize=12)
    plt.legend()
    plt.grid(axis='y', alpha=0.5)
    
    plt.tight_layout()
    plt.show() # Memunculkan jendela grafik

if __name__ == "__main__":
    main()
# Soal Praktik 4: Merge Data, Hitung IPK, dan Visualisasi
# Nama: Aisma Haidy Putri
# NPM: 20241320001

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

def main():
    print("=== Analisis IPK Mahasiswa Berdasarkan Prodi ===\n")
    
    # 1. Membaca kedua file CSV
    df_mhs = pd.read_csv("data_mahasiswa.csv")
    df_nilai = pd.read_csv("data_nilai.csv")
    
    print(f"📥 Data Mahasiswa: {len(df_mhs)} baris")
    print(f"📥 Data Nilai: {len(df_nilai)} baris\n")
    
    # 2. Merge (Join) kedua DataFrame berdasarkan 'NIM'
    # how='inner' artinya hanya mengambil NIM yang ada di KEDUA tabel
    df_merged = pd.merge(df_mhs, df_nilai, on="NIM", how="inner")
    print(f"🔗 Hasil Merge: {len(df_merged)} baris (setiap baris adalah 1 nilai MK)\n")
    
    # 3. Menghitung IPK per Mahasiswa (Rata-rata Nilai)
    df_ipk = df_merged.groupby(["NIM", "Nama", "Prodi"])["Nilai"].mean().reset_index()
    df_ipk.rename(columns={"Nilai": "IPK"}, inplace=True)
    # Konversi skala nilai (0-100) menjadi IPK skala (0-4)
    df_ipk["IPK"] = (df_ipk["IPK"] / 100 * 4).round(2)
    
    print("📊 Daftar IPK Mahasiswa:")
    print(df_ipk[["Nama", "Prodi", "IPK"]])
    print("\n")
    
    # 4. Mengidentifikasi Top 10 Mahasiswa (Urutkan IPK tertinggi)
    top_10 = df_ipk.sort_values(by="IPK", ascending=False).head(10)
    print("🏆 Top 10 Mahasiswa Terbaik:")
    for i, row in enumerate(top_10.itertuples(), 1):
        print(f"   {i}. {row.Nama} ({row.Prodi}) - IPK: {row.IPK}")
    print("\n")
    
    # 5. Visualisasi Distribusi IPK per Prodi menggunakan Seaborn
    sns.set_theme(style="whitegrid")
    plt.figure(figsize=(10, 6))
    
    # Boxplot sangat bagus untuk melihat sebaran IPK antar Prodi
    sns.boxplot(data=df_ipk, x="Prodi", y="IPK", palette="Set2", width=0.5)
    
    # Tambahkan titik-titik stripplot agar kita bisa lihat data individualnya
    sns.stripplot(data=df_ipk, x="Prodi", y="IPK", color="black", size=6, jitter=True, alpha=0.7)
    
    plt.title("Distribusi IPK Mahasiswa per Program Studi", fontsize=14, fontweight="bold")
    plt.xlabel("Program Studi", fontsize=12)
    plt.ylabel("Indeks Prestasi Kumulatif (IPK)", fontsize=12)
    plt.ylim(0, 4.0) # Batasi sumbu Y dari 0 sampai 4.0
    
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    main()
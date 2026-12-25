# Soal Praktik 6: Pipeline Analisis Data Otomatis (generate_report)
# Nama: Aisma Haidy Putri
# NPM: 20241320001

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

NAMA_FILE = "data_kinerja.csv"

def buat_data_dummy():
    """Membuat file CSV dummy jika belum ada."""
    if os.path.exists(NAMA_FILE):
        return
    print(f"📝 File '{NAMA_FILE}' belum ada. Membuat data dummy...")
    np.random.seed(42)
    n = 100
    df = pd.DataFrame({
        "NIM": [f"22{i:03d}" for i in range(1, n+1)],
        "Prodi": np.random.choice(["SI", "SK", "TI"], n),
        "Kehadiran": np.random.uniform(50, 100, n).round(1),
        "Jam_Belajar": np.random.uniform(1, 10, n).round(1),
        "IPK": np.random.uniform(2.0, 4.0, n).round(2)
    })
    # Sengaja buat beberapa data duplikat dan missing value
    df = pd.concat([df, df.iloc[:5]]) # Tambah 5 duplikat
    df.loc[10, "IPK"] = np.nan # Buat missing value
    df.loc[20, "Jam_Belajar"] = np.nan
    df.to_csv(NAMA_FILE, index=False)
    print(f"✅ Data dummy dibuat: {len(df)} baris.\n")

def generate_report(data_path, output_dir):
    """Pipeline lengkap: Baca -> Bersihkan -> Analisis -> Visualisasi -> Simpan."""
    print("=== MEMULAI PIPELINE ANALISIS DATA ===\n")
    
    try:
        # 1. BACA DATA
        df = pd.read_csv(data_path)
        print(f"📥 Data dibaca: {len(df)} baris.")
        
        # 2. BERSIHKAN DATA (Cleaning)
        baris_awal = len(df)
        df = df.drop_duplicates()
        df = df.dropna()
        print(f"🧹 Data dibersihkan: {baris_awal} -> {len(df)} baris (duplikat & missing value dihapus).")
        
        # Buat folder output jika belum ada
        os.makedirs(output_dir, exist_ok=True)
        
        # 3. ANALISIS DESKRIPTIF & GROUPING
        summary = df.describe()
        group_prodi = df.groupby("Prodi")["IPK"].mean().sort_values(ascending=False)
        
        # Simpan Summary Text
        with open(os.path.join(output_dir, "summary_laporan.txt"), "w", encoding="utf-8") as f:
            f.write("=== LAPORAN ANALISIS DATA KINERJA ===\n\n")
            f.write(f"Total data valid: {len(df)}\n\n")
            f.write("--- Statistik Deskriptif ---\n")
            f.write(summary.to_string())
            f.write("\n\n--- Rata-rata IPK per Prodi ---\n")
            f.write(group_prodi.to_string())
        print("📄 Summary text berhasil dibuat.")
        
        # 4. VISUALISASI & SIMPAN GAMBAR
        sns.set_theme(style="whitegrid")
        
        # A. Heatmap Korelasi (Hanya kolom numerik)
        plt.figure(figsize=(8, 6))
        sns.heatmap(df.select_dtypes(include=[np.number]).corr(), annot=True, cmap="coolwarm", fmt=".2f")
        plt.title("Heatmap Korelasi Variabel Numerik")
        plt.tight_layout()
        plt.savefig(os.path.join(output_dir, "heatmap_korelasi.png"))
        plt.close()
        
        # B. Pairplot (Scatter matrix untuk melihat hubungan antar variabel)
        pairplot = sns.pairplot(df.select_dtypes(include=[np.number]))
        pairplot.savefig(os.path.join(output_dir, "pairplot.png"))
        plt.close()
        
        # C. Bar Plot Agregasi (Rata-rata IPK per Prodi)
        plt.figure(figsize=(8, 5))
        sns.barplot(x=group_prodi.index, y=group_prodi.values, palette="viridis")
        plt.title("Rata-rata IPK per Program Studi")
        plt.ylabel("IPK")
        plt.tight_layout()
        plt.savefig(os.path.join(output_dir, "barplot_ipk.png"))
        plt.close()
        
        print(f"💾 3 Gambar visualisasi berhasil disimpan di folder '{output_dir}'!")
        print("\n✅ PIPELINE SELESAI!")
        
    except FileNotFoundError:
        print(f"❌ Error: File '{data_path}' tidak ditemukan!")
    except Exception as e:
        print(f"❌ Terjadi kesalahan tak terduga: {e}")

# Jalankan program
if __name__ == "__main__":
    buat_data_dummy()
    generate_report(NAMA_FILE, "laporan_output")
# Soal Praktik 2: Analisis Data Karyawan dengan Pandas & Seaborn
# Nama: Aisma Haidy Putri
# NPM: 20241320001

import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

def main():
    print("=== Analisis Data Karyawan Sistem Informasi ===\n")
    
    # 1. Simulasi Data 50 Karyawan
    np.random.seed(42) # Agar data konsisten saat di-run berulang
    n = 50
    departemen_list = ['IT', 'HR', 'Finance', 'Marketing', 'Operations']
    
    data = {
        'NIP': [f"KRY{i:03d}" for i in range(1, n+1)],
        'Nama': [f"Karyawan_{i}" for i in range(1, n+1)],
        'Departemen': np.random.choice(departemen_list, n),
        'Gaji': np.random.randint(5000000, 25000000, n), # Gaji 5jt - 25jt
        'Tahun_Masuk': np.random.randint(2010, 2026, n)  # Masuk tahun 2010-2025
    }
    
    # Membuat DataFrame Pandas
    df = pd.DataFrame(data)
    
    # Menambahkan kolom 'Masa_Kerja' (Tahun sekarang 2026 - Tahun Masuk)
    df['Masa_Kerja'] = 2026 - df['Tahun_Masuk']
    
    # 2. Analisis Data
    # (a) Rata-rata gaji per departemen
    print("📊 Rata-rata Gaji per Departemen:")
    rata_gaji = df.groupby('Departemen')['Gaji'].mean()
    print(rata_gaji.round(2))
    
    # (b) Karyawan dengan gaji tertinggi
    idx_max = df['Gaji'].idxmax()
    top_gaji = df.loc[idx_max]
    print(f"\n🏆 Karyawan dengan Gaji Tertinggi:")
    print(f"   Nama: {top_gaji['Nama']} | Departemen: {top_gaji['Departemen']} | Gaji: Rp{top_gaji['Gaji']:,}")
    
    # (c) Distribusi masa kerja
    print(f"\n📅 Statistik Masa Kerja:")
    print(f"   Rata-rata: {df['Masa_Kerja'].mean():.1f} tahun")
    print(f"   Tertinggi: {df['Masa_Kerja'].max()} tahun | Terendah: {df['Masa_Kerja'].min()} tahun")
    
    # 3. Visualisasi dengan Seaborn
    # Mengatur tema agar grafik terlihat rapi
    sns.set_theme(style="whitegrid")
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    
    # Grafik 1: Bar Plot Rata-rata Gaji per Departemen
    sns.barplot(x=rata_gaji.index, y=rata_gaji.values, palette='viridis', ax=axes[0])
    axes[0].set_title('Rata-rata Gaji per Departemen', fontsize=14, fontweight='bold')
    axes[0].set_ylabel('Gaji (Rp)', fontsize=12)
    axes[0].tick_params(axis='x', rotation=45)
    
    # Grafik 2: Box Plot Distribusi Masa Kerja per Departemen
    sns.boxplot(data=df, x='Departemen', y='Masa_Kerja', palette='Set2', ax=axes[1])
    axes[1].set_title('Distribusi Masa Kerja per Departemen', fontsize=14, fontweight='bold')
    axes[1].set_ylabel('Masa Kerja (Tahun)', fontsize=12)
    axes[1].tick_params(axis='x', rotation=45)
    
    plt.tight_layout()
    plt.show() # Memunculkan jendela grafik

if __name__ == "__main__":
    main()
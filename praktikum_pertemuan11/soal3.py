# Soal Praktik 3: Analisis Data Penjualan & Dashboard 2x2
# Nama: Aisma Haidy Putri
# NPM: 20241320001

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def analisis_data(csv_path):
    print("=== Membaca dan Membersihkan Data ===")
    
    # 1. Baca CSV
    df = pd.read_csv(csv_path)
    print(f"📥 Data awal: {len(df)} baris.")
    
    # 2. Bersihkan Missing Values (Hapus baris yang ada data kosongnya)
    df_clean = df.dropna()
    print(f"🧹 Setelah hapus missing values: {len(df_clean)} baris.")
    
    # 3. Hapus Duplikat
    df_clean = df_clean.drop_duplicates()
    print(f"🗑️ Setelah hapus duplikat: {len(df_clean)} baris.\n")
    
    # 4. Hitung Total Pendapatan (Jumlah * Harga_Satuan)
    df_clean['Pendapatan'] = df_clean['Jumlah'] * df_clean['Harga_Satuan']
    
    # Konversi Tanggal ke format datetime agar bisa di-extract bulannya
    df_clean['Tanggal'] = pd.to_datetime(df_clean['Tanggal'])
    df_clean['Bulan'] = df_clean['Tanggal'].dt.to_period('M')
    
    # 5. Agregasi Data (GroupBy)
    pendapatan_bulan = df_clean.groupby('Bulan')['Pendapatan'].sum()
    pendapatan_kategori = df_clean.groupby('Kategori')['Pendapatan'].sum()
    
    print("--- Total Pendapatan per Bulan ---")
    print(pendapatan_bulan)
    print("\n--- Total Pendapatan per Kategori ---")
    print(pendapatan_kategori)
    
    # 6. Visualisasi Dashboard 2x2
    sns.set_theme(style="whitegrid")
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Dashboard Analisis Penjualan', fontsize=16, fontweight='bold')
    
    # Plot 1: Line Plot Tren Pendapatan Bulanan
    axes[0, 0].plot(pendapatan_bulan.index.astype(str), pendapatan_bulan.values, marker='o', color='b')
    axes[0, 0].set_title('Tren Pendapatan Bulanan')
    axes[0, 0].set_ylabel('Total Pendapatan (Rp)')
    axes[0, 0].tick_params(axis='x', rotation=45)
    
    # Plot 2: Bar Plot Pendapatan per Kategori
    sns.barplot(x=pendapatan_kategori.index, y=pendapatan_kategori.values, palette='viridis', ax=axes[0, 1])
    axes[0, 1].set_title('Pendapatan per Kategori Produk')
    axes[0, 1].set_ylabel('Total Pendapatan (Rp)')
    axes[0, 1].tick_params(axis='x', rotation=45)
    
    # Plot 3: Pie Chart Proporsi Kategori
    axes[1, 0].pie(pendapatan_kategori.values, labels=pendapatan_kategori.index, autopct='%1.1f%%', startangle=90, colors=sns.color_palette('viridis'))
    axes[1, 0].set_title('Proporsi Pendapatan per Kategori')
    
    # Plot 4: Scatter Plot Jumlah vs Harga Satuan
    sns.scatterplot(data=df_clean, x='Jumlah', y='Harga_Satuan', hue='Kategori', ax=axes[1, 1], palette='Set2')
    axes[1, 1].set_title('Hubungan Jumlah Penjualan dan Harga Satuan')
    
    plt.tight_layout()
    plt.show()

# Jalankan program
if __name__ == "__main__":
    analisis_data("data_penjualan.csv")
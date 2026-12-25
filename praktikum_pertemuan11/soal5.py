# Soal Praktik 5: Analisis Time-Series Transaksi Harian
# Nama: Aisma Haidy Putri
# NPM: 20241320001

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

NAMA_FILE = "data_transaksi.csv"

def generate_data_jika_belum_ada():
    """Membuat file CSV data transaksi harian (90 hari) jika belum ada."""
    if os.path.exists(NAMA_FILE):
        return
    
    print(f"📝 File '{NAMA_FILE}' belum ada. Membuat data dummy...")
    np.random.seed(42)
    n_hari = 90
    tanggal = pd.date_range(start="2026-01-01", periods=n_hari, freq="D")
    
    # Simulasi: transaksi lebih ramai di akhir pekan + tren naik pelan
    hari = tanggal.dayofweek  # 0=Senin, 6=Minggu
    base = 20 + np.arange(n_hari) * 0.3  # tren naik
    weekend_boost = np.where(hari >= 5, 15, 0)  # akhir pekan ramai
    
    jumlah = np.random.poisson(base + weekend_boost)
    nilai = jumlah * np.random.uniform(50000, 150000, n_hari)
    
    df = pd.DataFrame({
        "Tanggal": tanggal.strftime("%Y-%m-%d"),
        "Jumlah_Transaksi": jumlah,
        "Total_Nilai": nilai.round(0).astype(int)
    })
    df.to_csv(NAMA_FILE, index=False)
    print(f"✅ Data dummy berhasil dibuat: {len(df)} hari\n")

def analisis_time_series(csv_path):
    """Pipeline analisis time-series: baca, resample, rolling, visualisasi."""
    print("=== Analisis Time-Series Transaksi Harian ===\n")
    
    # 1. BACA DATA
    df = pd.read_csv(csv_path, parse_dates=["Tanggal"])
    df = df.set_index("Tanggal")  # Set kolom Tanggal sebagai index temporal
    print(f"📥 Data dibaca: {len(df)} hari ({df.index.min().date()} s/d {df.index.max().date()})")
    print(f"   Total transaksi: {df['Jumlah_Transaksi'].sum()}")
    print(f"   Total nilai: Rp{df['Total_Nilai'].sum():,.0f}\n")
    
    # 2. RESAMPLING ke Mingguan (W) dan Bulanan (M)
    mingguan = df.resample("W").sum()
    bulanan = df.resample("M").sum()
    
    print("📅 Resampling Mingguan (5 minggu pertama):")
    print(mingguan.head())
    print(f"\n📅 Resampling Bulanan:")
    print(bulanan)
    
    # 3. MOVING AVERAGE 7 HARI + Confidence Interval
    df["MA_7"] = df["Total_Nilai"].rolling(window=7).mean()
    df["STD_7"] = df["Total_Nilai"].rolling(window=7).std()
    df["CI_atas"] = df["MA_7"] + df["STD_7"]
    df["CI_bawah"] = df["MA_7"] - df["STD_7"]
    
    # 4. VISUALISASI DASHBOARD
    sns.set_theme(style="whitegrid")
    fig, axes = plt.subplots(2, 2, figsize=(16, 10))
    fig.suptitle("Dashboard Analisis Time-Series Transaksi", 
                 fontsize=16, fontweight="bold")
    
    # --- Plot 1: Data Harian + Moving Average + Confidence Interval ---
    ax = axes[0, 0]
    ax.plot(df.index, df["Total_Nilai"], alpha=0.3, color="gray", 
            label="Nilai Harian", linewidth=1)
    ax.plot(df.index, df["MA_7"], color="#1B6B7A", linewidth=2.5, 
            label="Moving Average 7 Hari")
    ax.fill_between(df.index, df["CI_bawah"], df["CI_atas"], 
                    color="#1B6B7A", alpha=0.2, label="Confidence Interval (±1σ)")
    ax.set_title("Tren Harian + Moving Average 7 Hari")
    ax.set_ylabel("Total Nilai (Rp)")
    ax.legend(loc="upper left", fontsize=9)
    ax.tick_params(axis="x", rotation=45)
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"{x/1e6:.0f}jt"))
    
    # --- Plot 2: Jumlah Transaksi Harian ---
    ax = axes[0, 1]
    ax.bar(df.index, df["Jumlah_Transaksi"], color="#FF9800", alpha=0.7, width=0.8)
    ax.set_title("Volume Transaksi Harian")
    ax.set_ylabel("Jumlah Transaksi")
    ax.tick_params(axis="x", rotation=45)
    
    # --- Plot 3: Resampling Mingguan ---
    ax = axes[1, 0]
    ax.bar(mingguan.index, mingguan["Total_Nilai"], color="#4CAF50", alpha=0.8)
    ax.set_title("Pendapatan Mingguan (Resample 'W')")
    ax.set_ylabel("Total Nilai (Rp)")
    ax.tick_params(axis="x", rotation=45)
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"{x/1e6:.0f}jt"))
    
    # --- Plot 4: Resampling Bulanan ---
    ax = axes[1, 1]
    ax.bar(bulanan.index, bulanan["Total_Nilai"], color="#9C27B0", alpha=0.8, width=20)
    ax.set_title("Pendapatan Bulanan (Resample 'M')")
    ax.set_ylabel("Total Nilai (Rp)")
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"{x/1e6:.0f}jt"))
    # Tambahkan label angka di atas bar
    for i, (idx, val) in enumerate(bulanan["Total_Nilai"].items()):
        ax.text(idx, val, f"Rp{val/1e6:.1f}jt", ha="center", va="bottom", fontsize=10)
    
    plt.tight_layout()
    plt.show()
    
    # 5. EKSPOR HASIL ANALISIS KE CSV
    hasil = df[["Total_Nilai", "MA_7", "CI_atas", "CI_bawah"]].round(0)
    hasil.to_csv("hasil_analisis_timeseries.csv")
    print("\n💾 Hasil analisis disimpan ke 'hasil_analisis_timeseries.csv'")

# Jalankan program
if __name__ == "__main__":
    generate_data_jika_belum_ada()
    analisis_time_series(NAMA_FILE)
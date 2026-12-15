# Analisis Harga Historis Bitcoin (BTC/USDT) 2018 – 2026

Exploratory Data Analysis (EDA) terhadap harga historis Bitcoin dari Januari 2018 sampai Maret 2026. Fokusnya adalah memahami pola harga, tren, dan volatilitas BTC, serta mengukur risiko dan imbal hasil harian.

> **Status:** notebook analisis sedang dibuat ulang dari awal di `btc_fix.ipynb`. Notebook lama `btc_eda_all.ipynb` disimpan sebagai referensi.

## Dataset

Data berupa candlestick (kline) BTC/USDT dengan empat resolusi waktu, diambil dari Kaggle:

| File | Interval | Jumlah baris |
|---|---|---|
| `btc_1d_data_2018_to_2025.csv` | 1 hari | ± 3.000 |
| `btc_4h_data_2018_to_2025.csv` | 4 jam | ± 18.000 |
| `btc_1h_data_2018_to_2025.csv` | 1 jam | ± 72.000 |
| `btc_15m_data_2018_to_2025.csv` | 15 menit | ± 287.000 |

Meski nama file memuat "2018_to_2025", baris datanya berlanjut sampai **16 Maret 2026**.

**Kolom data**

| Kolom | Keterangan |
|---|---|
| `Open time` / `Close time` | Waktu buka / tutup candle |
| `Open`, `High`, `Low`, `Close` | Harga buka, tertinggi, terendah, tutup (USDT) |
| `Volume` | Volume dalam BTC |
| `Quote asset volume` | Volume dalam USDT |
| `Number of trades` | Jumlah transaksi |
| `Taker buy base asset volume` | Volume BTC yang dibeli oleh taker |
| `Taker buy quote asset volume` | Volume USDT yang dibeli oleh taker |
| `Ignore` | Kolom tidak terpakai |

Folder `data/` **tidak ikut di-push** ke GitHub (lihat `.gitignore`). Unduh sendiri sesuai langkah di bawah.

## Cakupan Analisis

Analisis utama memakai data harian (`1d`). Bagian-bagiannya:

1. **Pengecekan dataset**: tipe data, missing value, duplikat, dan rentang tanggal.
2. **Analisis harga dan tren**: ATH dan ATL, proporsi hari naik dan turun, serta peringkat tahun berdasarkan rata-rata harga.
3. **Analisis volatilitas**
   - Daily return dengan `pct_change()`:
     `Daily Return = (harga hari ini − harga kemarin) / harga kemarin`
   - Hari dengan kenaikan dan penurunan terbesar
   - Statistik deskriptif, skewness, dan kurtosis dari daily return
   - Standar deviasi daily return dan rolling volatility
4. **Analisis deret waktu**: ACF dan PACF untuk melihat autokorelasi pada return.

## Struktur Folder

```
.
├── data/                  # dataset CSV (tidak di-push, unduh dari Kaggle)
├── btc_fix.ipynb          # notebook baru (dalam pengerjaan)
├── btc_eda_all.ipynb      # notebook lama (referensi)
├── .gitignore
└── README.md
```

## Cara Menjalankan

### 1. Clone repositori

```bash
git clone https://github.com/Archants/EDA-BTC-2018---2026.git
cd EDA-BTC-2018---2026
```

### 2. Siapkan environment

Notebook dibuat dengan Python 3.12.

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # macOS / Linux

pip install numpy pandas matplotlib seaborn scipy statsmodels jupyter kaggle
```

### 3. Unduh dataset dari Kaggle

1. Buat token API di pengaturan akun Kaggle (*Settings → API → Create New Token*).
2. Simpan token di `~/.kaggle/access_token`. Di Windows PowerShell:
   ```powershell
   mkdir -p ~\.kaggle
   [System.IO.File]::WriteAllText("$HOME\.kaggle\access_token", "TOKEN_KAGGLE_KAMU")
   ```
   Pakai `WriteAllText` agar file tersimpan dalam UTF-8. `echo` di PowerShell bisa menyimpan UTF-16 dan membuat token terbaca salah.
3. Cek instalasi dengan `kaggle --version`.
4. Unduh dataset ke folder `data/`:
   ```bash
   kaggle datasets download -d <pemilik>/<nama-dataset> -p data --unzip
   ```
   Ganti `<pemilik>/<nama-dataset>` dengan slug dataset Kaggle yang kamu pakai. Arsip aslinya bernama `bitcoin-historical-datasets-2018-2024.zip`.

> Token Kaggle bersifat rahasia. `.gitignore` sudah mengecualikan `access_token`, `kaggle.json`, dan `.env`, tetapi tetap jangan menaruh token di dalam notebook.

### 4. Jalankan notebook

```bash
jupyter lab
```

Buka `btc_fix.ipynb` lalu jalankan sel dari atas.

## Library

`numpy`, `pandas`, `matplotlib`, `seaborn`, `scipy`, `statsmodels`

## Catatan

- Data berasal dari pasangan BTC/USDT, jadi harganya dalam USDT, bukan USD murni.
- Ini analisis historis untuk tujuan belajar. Isinya bukan saran investasi.

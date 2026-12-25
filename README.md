# Analisis Harga Historis Bitcoin (BTC/USDT) 2018 – 2026

Exploratory Data Analysis (EDA) terhadap harga historis Bitcoin dari Januari 2018 sampai Maret 2026. Fokusnya adalah memahami pola harga, tren, dan volatilitas BTC, serta mengukur risiko dan imbal hasil harian.

> **Status:** analisis (bagian 0–8) selesai di `btc_fix.ipynb`. Dashboard belum dikerjakan.

## Temuan Utama

Berlaku untuk BTC/USDT di Binance, 1 Januari 2018 sampai 15 Maret 2026.

1. **Return besar, tetapi bergantung pada segelintir hari.** BTC naik 430,41% (22,54% per tahun), tetapi hanya 30,50% tanpa 10 hari terbaik.
2. **Kerugiannya dalam, dan pulihnya lama.** Harga pernah turun 81,18% dari puncak dan butuh 1.046 hari untuk kembali.
3. **Volatilitas 2023–2025 sekitar 40% lebih rendah daripada 2018–2022.** Namun gejolak tetap datang beruntun.
4. **Volume, tekanan beli, dan waktu menandai aktivitas, bukan arah harga berikutnya.** Korelasi tekanan beli dengan return 0,393 pada hari yang sama, tetapi hanya 0,022 untuk besok.
5. **Tidak ada strategi yang terbukti paling baik.** Mengikuti tren MA200 menurunkan drawdown maksimum (−64,04% dibandingkan −76,63% untuk beli sekali, sejak 19 Juli 2018), tetapi keunggulan Sharpe-nya tidak terbukti.

Kekuatan bukti dan keterbatasannya dibahas di bagian 8 notebook.

## Dataset

Data berupa candlestick (kline) BTC/USDT dengan empat resolusi waktu, diambil dari Kaggle:

| File | Interval | Jumlah baris |
|---|---|---|
| `btc_1d_data_2018_to_2025.csv` | 1 hari | ± 3.000 |
| `btc_4h_data_2018_to_2025.csv` | 4 jam | ± 18.000 |
| `btc_1h_data_2018_to_2025.csv` | 1 jam | ± 72.000 |
| `btc_15m_data_2018_to_2025.csv` | 15 menit | ± 287.000 |

Meski nama file memuat "2018_to_2025", baris datanya berlanjut sampai pertengahan Maret 2026. Data bersih yang dipakai analisis (resample dari file `1h`) berakhir pada **15 Maret 2026 pukul 22:00 UTC**. File `1d` memang punya baris 16 Maret 2026, tetapi file itu rusak sejak Juli 2025 dan tidak dipakai.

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

Folder `data/` **ikut di-push** ke GitHub, jadi setelah clone data sudah tersedia. Langkah mengunduh ulang dari Kaggle (lihat bawah) hanya perlu kalau ingin memperbarui data.

## Cakupan Analisis

Analisis memakai data harian hasil resample dari file `1h` yang sudah dibersihkan. File `btc_1d_data_2018_to_2025.csv` **tidak dipakai** karena isinya rusak sejak Juli 2025. Semua waktu dianggap UTC.

| # | Bagian | Pertanyaan utama |
|---|---|---|
| 0 | Pengecekan dan pembersihan | Apakah data bisa dipercaya dan keempat file konsisten? |
| 1 | Harga dan siklus | Kapan bull dan bear market terjadi, dan berapa lama? |
| 2 | Return | Berapa return per tahun? Berapa sisanya tanpa 10 hari terbaik? |
| 3 | Risiko | Sedalam apa drawdown? Berapa VaR, CVaR, Sharpe, dan Sortino? |
| 4 | Volatilitas | Apakah BTC makin stabil? Apakah volatilitas tinggi datang beruntun? |
| 5 | Volume dan taker | Apakah tekanan beli taker mendahului pergerakan harga? |
| 6 | Pola waktu | Jam dan hari apa yang paling aktif, dan apakah polanya signifikan? |
| 7 | Uji strategi | Mana yang lebih baik: DCA, beli sekali, atau mengikuti tren? |
| 8 | Kesimpulan | Apa lima temuan utama dan keterbatasannya? |

Setelah analisis selesai, hasilnya disajikan dalam dashboard Streamlit di `dashboard/`.

## Struktur Folder

```
.
├── data/                  # dataset CSV mentah (ikut di-push)
│   └── processed/         # data bersih: btc_15m_clean.csv, btc_1h_clean.csv, btc_1d_from_1h.csv; tabel fase: btc_fase_pasar.csv
├── dashboard/             # dashboard Streamlit (belum dikerjakan)
├── btc_fix.ipynb          # notebook analisis
├── .gitignore
└── README.md
```

## Cara Menjalankan

### 1. Clone repositori

```bash
git clone https://github.com/Archants/BTC-EDA-2018-2026.git
cd BTC-EDA-2018-2026
```

### 2. Siapkan environment

Notebook dibuat dengan Python 3.12.

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # macOS / Linux

pip install numpy pandas matplotlib seaborn scipy statsmodels jupyter kaggle streamlit
```

### 3. (Opsional) Unduh ulang dataset dari Kaggle

Lewati langkah ini kalau cukup memakai data yang sudah ada di folder `data/`.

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
   kaggle datasets download -d novandraanugrah/bitcoin-historical-datasets-2018-2024 -p data --unzip
   ```
   Sumber: [Bitcoin Historical Datasets (Binance API)](https://www.kaggle.com/datasets/novandraanugrah/bitcoin-historical-datasets-2018-2024) oleh `novandraanugrah`. Arsip aslinya bernama `bitcoin-historical-datasets-2018-2024.zip`.

> Token Kaggle bersifat rahasia. `.gitignore` sudah mengecualikan `access_token`, `kaggle.json`, dan `.env`, tetapi tetap jangan menaruh token di dalam notebook.

### 4. Jalankan notebook

```bash
jupyter lab
```

Buka `btc_fix.ipynb` lalu jalankan sel dari atas.

## Library

`numpy`, `pandas`, `matplotlib`, `seaborn`, `scipy`, `statsmodels`, `streamlit` (untuk dashboard)

## Catatan

- Data berasal dari pasangan BTC/USDT, jadi harganya dalam USDT, bukan USD murni.
- Ini analisis historis untuk tujuan belajar. Isinya bukan saran investasi.

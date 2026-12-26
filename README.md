# Analisis Harga Historis Bitcoin (BTC/USDT) 2018 – 2026

Exploratory Data Analysis (EDA) terhadap harga historis Bitcoin dari Januari 2018 sampai Maret 2026. Fokusnya adalah memahami pola harga, tren, dan volatilitas BTC, serta mengukur risiko dan imbal hasil harian.

Hasilnya ada dalam dua bentuk:
- **Dashboard Streamlit** di `dashboard/`: ringkasan interaktif yang bisa dibaca tanpa latar belakang keuangan.
- **Notebook** `btc_fix.ipynb`: analisis lengkap beserta kode dan uji statistiknya.

## Temuan Utama

Berlaku untuk BTC/USDT di Binance, 1 Januari 2018 sampai 15 Maret 2026.

1. **Return besar, tetapi bergantung pada segelintir hari.** BTC naik 430,41% (22,54% per tahun), tetapi hanya 30,50% tanpa 10 hari terbaik.
2. **Kerugiannya dalam, dan pulihnya lama.** Harga pernah turun 81,18% dari puncak dan butuh 1.046 hari untuk kembali.
3. **Volatilitas 2023–2025 sekitar 40% lebih rendah daripada 2018–2022.** Namun gejolak tetap datang beruntun.
4. **Volume, tekanan beli, dan waktu menandai aktivitas, bukan arah harga berikutnya.** Korelasi tekanan beli dengan return 0,393 pada hari yang sama, tetapi hanya 0,022 untuk besok.
5. **Tidak ada strategi yang terbukti paling baik.** Mengikuti tren MA200 menurunkan drawdown maksimum (−64,04% dibandingkan −76,63% untuk beli sekali, sejak 19 Juli 2018), tetapi keunggulan Sharpe-nya tidak terbukti.

Return di temuan 1 dihitung tanpa biaya transaksi, sedangkan temuan 5 memakai biaya 0,1% per transaksi. Kekuatan bukti dan keterbatasannya dibahas di halaman terakhir dashboard dan bagian 8 notebook.

## Dashboard

<!-- Setelah dipublikasikan, ganti alamatnya lalu hapus tanda komentar ini:
**[Buka dashboard](https://NAMA-APLIKASI.streamlit.app)**. Kalau muncul halaman tidur karena lama tidak dibuka, klik tombol di halaman itu dan tunggu sebentar.
-->

![Halaman Ringkasan: empat angka kunci dan grafik harga Bitcoin dengan arsiran saat harga di bawah puncaknya](dashboard/gambar/ringkasan.png)

| Halaman | Isi | Yang bisa diubah |
|---|---|---|
| Ringkasan | Lima temuan utama, angka kunci, dan grafik harga | – |
| Return dan Risiko | Fase naik dan turun, return per tahun, dan drawdown | Jumlah hari terbaik yang dibuang |
| Volatilitas | Volatilitas per tahun dan dari waktu ke waktu, serta gejolak yang beruntun | Cara menghitung volatilitas |
| Aktivitas Pasar | Tekanan beli dan harga, serta pola menurut hari dan jam | Volume atau rata-rata return |
| Simulasi Strategi | Beli sekali, cicil modal 12 bulan, tren MA200, dan menabung rutin | Tanggal mulai, modal, dan setoran per bulan |
| Data dan Keterbatasan | Kekuatan bukti, keterbatasan, dan pembersihan data | – |

![Halaman Simulasi Strategi: pilihan tanggal mulai dan modal, tabel hasil tiga strategi, dan grafik nilai modal](dashboard/gambar/simulasi_strategi.png)

## Dataset

Data berupa candlestick (kline) BTC/USDT dengan empat resolusi waktu, diambil dari Kaggle: [Bitcoin Historical Datasets (Binance API)](https://www.kaggle.com/datasets/novandraanugrah/bitcoin-historical-datasets-2018-2024) oleh `novandraanugrah`.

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

Folder `data/` **ikut di-push** ke GitHub, jadi setelah clone data sudah tersedia dan tidak perlu diunduh lagi.

**Analisis ini terkunci pada data sampai 15 Maret 2026.** Angka dan interpretasi di notebook ditulis untuk data tersebut, jadi notebook sengaja berhenti dengan pesan error kalau tanggal akhir datanya berubah. Untuk memakai data yang lebih baru, pembersihan data dan semua interpretasinya harus ditinjau ulang.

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

## Struktur Folder

```
.
├── data/                  # dataset CSV mentah (ikut di-push)
│   └── processed/         # data bersih: btc_15m_clean.csv, btc_1h_clean.csv, btc_1d_from_1h.csv; tabel fase: btc_fase_pasar.csv; pola waktu untuk dashboard: btc_pola_hari_jam.csv
├── dashboard/             # dashboard Streamlit
│   ├── app.py             # menu dan kerangka dashboard
│   ├── halaman/           # satu file untuk setiap halaman
│   ├── tampilan.py        # warna, format angka, dan gaya grafik
│   ├── perhitungan.py     # fungsi perhitungan
│   ├── siapkan_data.py    # membuat tabel pola waktu
│   ├── periksa_angka.py   # mencocokkan angka dashboard dengan notebook
│   ├── gambar/            # tangkapan layar untuk README
│   └── .streamlit/        # tema dashboard
├── btc_fix.ipynb          # notebook analisis
├── requirements.txt       # daftar library dan versinya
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

pip install -r requirements.txt
pip install jupyterlab          # tidak perlu kalau memakai VS Code
```

### 3. Jalankan notebook

```bash
jupyter lab
```

Buka `btc_fix.ipynb` lalu jalankan sel dari atas.

### 4. Jalankan dashboard

Jalankan dari folder utama repositori:

```bash
streamlit run dashboard/app.py
```

Dashboard terbuka di `http://localhost:8501`. Notebook tidak perlu dijalankan lebih dulu, karena data olahannya sudah tersedia di `data/processed/`.

Untuk memastikan angka dashboard cocok dengan notebook:

```bash
python dashboard/periksa_angka.py
```

Hasilnya harus berakhir dengan "Semua angka cocok."

## Library

`numpy`, `pandas`, `matplotlib`, `seaborn`, `scipy`, `statsmodels`, `jinja2` (untuk tabel berwarna), `ipykernel` (untuk menjalankan notebook), `streamlit` dan `plotly` (untuk dashboard). Versi persisnya ada di `requirements.txt`.

## Catatan

- Data berasal dari pasangan BTC/USDT, jadi harganya dalam USDT, bukan USD murni.
- Ini analisis historis untuk tujuan belajar. Isinya bukan saran investasi.

# Konteks Proyek

Terakhir diperbarui: 15 Desember 2026

## Tujuan

Mengulang EDA Bitcoin dari awal dengan analisis yang lebih dalam daripada notebook lama, lalu menyajikan hasilnya dalam dashboard.

1. **Analisis** di `btc_fix.ipynb` (tahap sekarang)
2. **Dashboard** Streamlit di `dashboard/` (setelah analisis selesai)

Repo: https://github.com/Archants/BTC-EDA-2018-2026

## Dataset

Candlestick BTC/USDT dari Kaggle, di folder `data/`. Nama file menyebut 2018–2025, tetapi isinya sampai pertengahan Maret 2026.

| File | Baris | Candle terakhir | Candle hilang |
|---|---|---|---|
| `btc_15m_data_2018_to_2025.csv` | 287.085 | 2026-03-15 23:15 | 532 |
| `btc_1h_data_2018_to_2025.csv` | 71.783 | 2026-03-15 21:00 | 122 |
| `btc_4h_data_2018_to_2025.csv` | 17.961 | 2026-03-15 12:00 | 16 |
| `btc_1d_data_2018_to_2025.csv` | 2.997 | 2026-03-16 | 0 |

Kolom: `Open time`, `Open`, `High`, `Low`, `Close`, `Volume` (BTC), `Close time`, `Quote asset volume` (USDT), `Number of trades`, `Taker buy base asset volume`, `Taker buy quote asset volume`, `Ignore` (selalu 0).

## Masalah data yang sudah ditemukan

1. **File `1d` rusak sejak Juli 2025.** Tanggalnya lengkap, tetapi volume dan harga tidak mencakup satu hari penuh. Contoh rata-rata volume harian:

   | Bulan | File `1d` | Resample dari `1h` |
   |---|---|---|
   | Jun 2025 | 14.252 | 14.252 |
   | Okt 2025 | 1.050 | 23.235 |
   | Feb 2026 | 2.392 | 29.925 |

   Harga close berbeda lebih dari 0,1% pada 215 hari, paling jauh 13%. Sebelum Juli 2025 close kedua file cocok.
2. **Baris duplikat di file `1h`:** 2018-07-07 pukul 00:00 dan 01:00 muncul dua kali. Salah satunya berharga sekitar 107.000, padahal harga saat itu sekitar 6.600. Kemungkinan baris tahun 2025 yang salah tanggal. Buang yang berharga 107.000. File `15m` dan `4h` juga punya dua timestamp duplikat, barisnya belum diperiksa.
3. **Baris tanpa tanggal:** satu baris di masing-masing file `15m`, `1h`, dan `4h`. Di `1h` letaknya paling akhir.
4. **Candle hilang:** hampir semuanya pada 2018–2021, sedikit pada 2023.
5. **Candle bervolume nol:** 14 di `15m` dan 3 di `1h`.
6. **Format waktu:** `Open time` punya spasi di akhir, dan file `1d` memakai akhiran `UTC`.

Pemeriksaan silang baru dilakukan antara `1h` dan `1d`. File `15m` dan `4h` belum dicocokkan dengan `1h`.

## Keputusan

- Data harian dibuat dengan resample dari `1h`, bukan dari file `1d`.
- Data bersih disimpan ke `data/processed/` supaya bisa dibaca dashboard.
- Folder `data/` (termasuk `data/processed/`) ikut di-push ke GitHub, jadi `.gitignore` tidak lagi mengabaikannya. File terbesar `btc_15m_data_2018_to_2025.csv` sekitar 44 MB, masih di bawah batas 100 MB per file di GitHub. Pantau ukuran file di `data/processed/` supaya tidak melewati batas itu.
- Dataset bersumber dari Kaggle `novandraanugrah/bitcoin-historical-datasets-2018-2024` (judul halamannya "BITCOIN Historical Datasets 2018-2026 Binance API").
- Analisis dikerjakan ulang dari nol. Angka dari notebook lama tidak dipakai.

## Kesalahan di notebook lama

- Label naik/turun terbalik: `Open - Close > 0` diberi label "Naik", padahal artinya harga turun.
- Bagian PACF mencetak nilai ACF.
- Sumber datanya file `1d` yang rusak.

## Rencana analisis

| # | Bagian | Pertanyaan utama | Data | Status |
|---|---|---|---|---|
| 0 | Pengecekan dan pembersihan | Apakah data bisa dipercaya? Apakah keempat file konsisten? | semua | Belum |
| 1 | Harga dan siklus | Kapan bull dan bear market terjadi, dan berapa lama? | harian | Belum |
| 2 | Return | Berapa return per tahun? Berapa sisanya tanpa 10 hari terbaik? | harian | Belum |
| 3 | Risiko | Sedalam apa drawdown dan berapa lama pulihnya? Berapa VaR, CVaR, Sharpe, dan Sortino? | harian | Belum |
| 4 | Volatilitas | Apakah BTC makin stabil? Apakah volatilitas tinggi datang beruntun? | harian, 1h | Belum |
| 5 | Volume dan taker | Apakah tekanan beli taker mendahului pergerakan harga, atau hanya bersamaan? | 1h, harian | Belum |
| 6 | Pola waktu | Jam dan hari apa yang paling aktif? Apakah polanya signifikan? | 15m, 1h | Belum |
| 7 | Uji strategi | Mana yang lebih baik: DCA, beli sekali, atau mengikuti tren? | harian | Belum |
| 8 | Kesimpulan | Apa lima temuan utama dan keterbatasannya? | – | Belum |

"Harian" berarti hasil resample dari `1h`.

## Keterbatasan yang perlu disebut dalam analisis

- Volume tampaknya berasal dari satu bursa, jadi tidak mewakili seluruh pasar.
- Jumlah siklus pasar dalam data hanya sedikit, sehingga tidak cukup untuk menyimpulkan bahwa pola akan terulang.
- Harga dalam USDT, bukan USD.

## Temuan

Belum ada. Isi setelah setiap bagian selesai.

## Hal yang belum beres

Sudah dibereskan pada 15 Desember 2026: slug Kaggle dan URL clone di `README.md`, bagian Cakupan Analisis, Struktur Folder, dan library (Streamlit) di `README.md`, serta `.gitignore` yang tidak lagi mengabaikan `data/`.

- Folder `dashboard/` masih kosong (git tidak melacak folder kosong), dan `data/processed/` belum dibuat. Keduanya menunggu bagian 0 dan tahap dashboard.
- `btc_fix.ipynb` baru berisi import library dan pembacaan file `1d` (yang tidak boleh dipakai untuk analisis). Sel pembacaan itu perlu diganti saat bagian 0 dikerjakan.
- Nama arsip `bitcoin-historical-datasets-2018-2024.zip` (2018–2024) tidak sama dengan nama file CSV di dalamnya (2018_to_2025) dan rentang isinya (sampai Maret 2026). Cukup dicatat supaya tidak membingungkan saat mengutip sumber data.
- File zip (sekitar 20 MB) ikut ter-push bersama CSV hasil ekstraknya, jadi isinya ganda. Kalau ingin repo lebih ringan, zip bisa dikeluarkan dari git.

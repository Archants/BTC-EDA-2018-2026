# CLAUDE.md

Proyek analisis data historis Bitcoin (BTC/USDT) 2018–2026. Tujuannya mengulang EDA Bitcoin dari awal dengan analisis yang lebih dalam daripada notebook lama, lalu menyajikan hasilnya dalam dashboard.

1. **Analisis** di `btc_fix.ipynb` (tahap sekarang)
2. **Dashboard** Streamlit di `dashboard/` (setelah analisis selesai)

Repo: https://github.com/Archants/BTC-EDA-2018-2026

## File konteks

- `Konteks.md`: status, tugas berikutnya, rencana dan temuan bagian yang sedang dikerjakan, serta catatan untuk bagian berikutnya. Baca sebelum mengerjakan apa pun.
- `Histori.md`: arsip keputusan, temuan, dan rencana dari bagian yang sudah selesai, termasuk rincian lengkap masalah data. **Jangan dibaca di awal tugas.** Cari di dalamnya (Grep) hanya kalau butuh rincian tertentu, misalnya angka untuk bagian 8, alasan sebuah keputusan, atau rincian masalah data.

@Konteks.md

## Dataset

Candlestick BTC/USDT dari Binance, lewat Kaggle `novandraanugrah/bitcoin-historical-datasets-2018-2024` (judul halaman "BITCOIN Historical Datasets 2018-2026 Binance API"). Nama arsip zip (2018–2024) dan nama file CSV (2018_to_2025) tidak sesuai isinya, yang sampai 15 Maret 2026.

Data mentah di `data/` (jangan diubah):

| File | Baris mentah | Candle hilang |
|---|---|---|
| `btc_15m_data_2018_to_2025.csv` | 287.085 | 532 |
| `btc_1h_data_2018_to_2025.csv` | 71.783 | 122 |
| `btc_4h_data_2018_to_2025.csv` | 17.961 | 16 |
| `btc_1d_data_2018_to_2025.csv` | 2.997 | 0 (tetapi rusak, jangan dipakai) |

Kolom: `Open time`, `Open`, `High`, `Low`, `Close`, `Volume` (BTC), `Close time`, `Quote asset volume` (USDT), `Number of trades`, `Taker buy base asset volume`, `Taker buy quote asset volume`, `Ignore` (selalu 0).

Data olahan di `data/processed/` (dibuat di bagian 0 dan 1). Bagian 1 dan seterusnya membaca file ini, bukan CSV mentah:

| File | Isi |
|---|---|
| `btc_15m_clean.csv` | 287.083 baris, 41,2 MB |
| `btc_1h_clean.csv` | 71.781 baris, 10,5 MB |
| `btc_1d_from_1h.csv` | Resample `1h`: 2.996 hari (1 Jan 2018 sampai 15 Mar 2026), kolom tambahan `Jumlah candle 1h` |
| `btc_fase_pasar.csv` | Fase bull dan bear pada ambang 20% (44 baris, kolom `Status` dan `Ambang (%)`). Fase sementara di akhir data harus diperbarui kalau data bertambah |

Kolom `Ignore` tidak disimpan. Muat dengan `parse_dates=['Open time', 'Close time']` dan `Open time` sebagai indeks.

## Masalah data (ringkas)

Rincian dan bukti tiap butir ada di `Histori.md`.

1. File `1d` rusak sejak Juli 2025 (baris hanya mencakup sekitar 1–2,5 jam pertama hari itu). Data `1h` cocok 100% dengan arsip resmi Binance untuk Juni 2025–Maret 2026.
2. Duplikat Juli 2018 di `15m`, `1h`, `4h`: baris ±107.000 (salinan candle 4 Juli 2025) sudah dibuang.
3. Baris terakhir tanpa tanggal di `15m`, `1h`, `4h`: tanggalnya diisi dari arsip Binance (candle asli).
4. Candle hilang (2018–2021, sedikit 2023) **tidak diisi**. Tidak ada transaksi di jam itu. Return per jam atau per 15 menit hanya dihitung antar candle berurutan, selain itu NaN.
5. Candle bervolume nol (3 di `1h`, 14 di `15m`) dipertahankan. Return-nya 0, jadi sebut sebagai keterbatasan di bagian 4 dan 6.
6. Candle berdurasi tidak penuh (13 di `15m`, 12 di `1h`, 20 di `4h`) dibiarkan dan disebut sebagai keterbatasan di bagian 6.
7. Beberapa baris lama berbeda kecil dari arsip Binance yang sekarang (5 dari 16.582 jam yang dicek). Dibiarkan, dampak ke data harian tidak ada.
8. Data harian: 29 hari punya candle `1h` kurang dari 24 dan tetap dipakai. Termasuk 15 Maret 2026 yang hanya 23 jam karena data berakhir pukul 22:00 UTC (volumenya sedikit lebih kecil dari yang sebenarnya).

## Konvensi analisis yang sudah ditetapkan

- Return harian = `Close` hari ini / `Close` kemarin − 1. Dasar hari pertama `Open` 1 Januari 2018 (13.715,65).
- Simple return untuk return tahunan, kumulatif, VaR, dan CVaR. Log return untuk distribusi.
- Fase bull dan bear: aturan ambang 20% pada `Close` harian. Titik balik baru diketahui pada tanggal konfirmasinya.
- Halving (11 Mei 2020 dan 20 April 2024) hanya deskriptif, tidak dipakai sebagai sinyal.
- Risk-free rate 0% dan target Sortino 0%.
- Drawdown = `Close` / puncak berjalan − 1, dengan puncak berjalan dimulai dari `Open` 1 Januari 2018.
- Sharpe dan Sortino memakai rata-rata aritmetika return harian dikali √365 (bukan CAGR). Downside deviation = akar rata-rata kuadrat min(r, 0) atas semua hari. Galat baku Sharpe memakai pendekatan Lo (2002). Calmar = CAGR / |drawdown maksimum|.
- VaR dan CVaR historis: horizon 1 hari, simple return, ditulis sebagai kerugian positif, kuantil `Series.quantile` (interpolasi linear).
- Tahun 2026 adalah tahun berjalan (74 hari) dan tidak dibandingkan langsung dengan tahun penuh.
- Setiap bagian memuat ulang data dari file, supaya tidak bergantung pada variabel bagian sebelumnya.

## Keterbatasan umum

Sebut di analisis yang relevan:
- Harga dalam USDT, bukan USD, dan dari satu bursa. Volume tidak mewakili seluruh pasar.
- Jumlah siklus pasar dalam data sedikit, jadi tidak cukup untuk menyimpulkan bahwa pola akan terulang.
- Hari kalender UTC dipakai sebagai batas hari, padahal BTC diperdagangkan terus-menerus.

## Git

- **Jangan menjalankan `git commit` atau `git push`.** Pengguna melakukannya sendiri.
- Jangan menjalankan perintah yang mengubah index, riwayat, atau remote (`add`, `rm`, `reset`, `checkout`, `stash`, `rebase`, `remote set-url`, dan sejenisnya). Tuliskan perintahnya dan jelaskan, biar pengguna yang menjalankan.
- Perintah yang hanya membaca boleh: `status`, `log`, `diff`, `show`, `ls-files`, `remote -v`.

## File

- `btc_fix.ipynb`: notebook utama, tempat semua analisis baru. Sel pemuatan bagian 0 masih membaca file `1d`, dan itu wajar karena dipakai untuk membuktikan kerusakannya.
- `btc_eda_all.ipynb`: notebook lama, hanya referensi. Jangan diubah, dan jangan mengutip angkanya, karena sumber datanya file `1d` yang rusak dan ada kesalahan (label naik/turun terbalik, bagian PACF mencetak ACF).
- `data/*.csv`: data mentah. Jangan diubah atau ditimpa. Hasil olahan masuk ke `data/processed/`.
- Folder `data/` ikut di-push ke GitHub dan tidak diabaikan `.gitignore`. Jangan menambahkannya kembali ke `.gitignore` tanpa bertanya. Hanya `data/*.zip` yang diabaikan.
- Ukuran satu file di `data/` harus di bawah 100 MB (batas GitHub). Beri tahu pengguna kalau file di `data/processed/` mendekati batas itu.
- `README.md`: kalau rencana, struktur folder, atau library berubah, sesuaikan juga bagian Cakupan Analisis, Struktur Folder, dan Library di sana. README hanya memuat isi repo akhir: notebook analisis, dataset, dan dashboard. Jangan menyebut file alur kerja (`CLAUDE.md`, `Konteks.md`, `Histori.md`) di README, karena nanti dihapus dari repo oleh pengguna, begitu juga `btc_eda_all.ipynb`.
- Jangan mengerjakan `dashboard/` sebelum pengguna memintanya.

## Aturan data

- **Jangan memakai `btc_1d_data_2018_to_2025.csv` untuk analisis.** Data harian dibuat dengan resample dari file `1h` yang sudah dibersihkan.
- Semua waktu dianggap UTC. Sebutkan ini di setiap analisis per jam.
- Jangan mengisi candle yang hilang tanpa memberi tahu pengguna.
- Kalau menemukan masalah data baru, laporkan dan catat di `Konteks.md`.

## Aturan analisis

- Setiap bagian dimulai dari pertanyaan dan ditutup dengan insight yang didukung angka dari output.
- Format sel markdown setelah kode: **Tujuan** satu kalimat, **Insight** paling banyak 3 poin yang masing-masing diawali judul tebal berupa temuannya (lalu 1–2 kalimat dengan angka), dan **Keterbatasan** hanya yang penting. Blok **Keputusan** dan **Catatan** ditulis terpisah.
- Jalankan kodenya dulu, baru tulis insight. Jangan mengarang atau menebak angka.
- Bedakan korelasi dari sebab-akibat, dan sebutkan keterbatasannya.
- Pola waktu (jam, hari, bulan) harus diuji signifikansinya, dengan koreksi untuk pengujian berganda.
- Backtest memakai sinyal hari ini untuk posisi hari berikutnya, dan memperhitungkan biaya transaksi.
- Volatilitas dan Sharpe disetahunkan dengan 365 hari, karena BTC diperdagangkan setiap hari.

## Gaya kode dan bahasa

- Penjelasan, markdown notebook, komentar, dan label grafik memakai bahasa Indonesia. Istilah teknis umum (return, drawdown, volatility) boleh tetap bahasa Inggris.
- Gaya penjelasan BLUF (*Bottom Line Up Front*, paragraf deduktif): kalimat pertama setiap paragraf dan poin langsung berisi tujuan atau inti pesannya, lalu baru alasan, latar belakang, dan rincian. Contoh: "Header ini menguji apakah volatilitas memang lebih rendah sejak 2023, seperti yang diisyaratkan header sebelumnya", bukan "Header sebelumnya mengisyaratkan volatilitas lebih rendah sejak 2023. Header ini mengujinya".
- Path relatif dari root proyek, misalnya `data/processed/btc_1h_clean.csv`.
- Notebook harus bisa dijalankan dari atas ke bawah tanpa error.
- Setiap grafik punya judul, label sumbu, dan satuan. Pakai skala log untuk harga jangka panjang.

## Environment

- Notebook memakai kernel `env_general` (Python 3.12.7).
- `python` bawaan di terminal adalah instalasi lain yang tidak punya matplotlib, seaborn, dan statsmodels. Jangan menyimpulkan library belum terpasang hanya dari situ.
- Kalau kernel `env_general` dijalankan di luar VS Code (misalnya lewat `nbclient`), set `MKL_THREADING_LAYER=TBB`. Tanpa itu kernel crash saat perkalian matriks numpy dan saat membuat grafik. Di VS Code tidak bermasalah.
- Tanya dulu sebelum memasang library baru.

## Cara bekerja

- Kerjakan satu bagian rencana per permintaan, lalu berhenti supaya pengguna bisa meninjau.
- Setelah satu header atau bagian selesai, perbarui status dan temuan di `Konteks.md`.
- Setelah satu bagian selesai seluruhnya (termasuk kesimpulannya): pindahkan rencana, keputusan, dan temuan bagian itu ke `Histori.md`. Di `Konteks.md` hanya sisakan status, catatan yang dibutuhkan bagian berikutnya, dan rencana bagian berikutnya.
- Keputusan baru yang berlaku untuk seluruh proyek dan tidak akan berubah masuk ke `CLAUDE.md` (misalnya konvensi analisis), bukan ke `Konteks.md`.
- Kalau ada keputusan yang mengubah arah analisis, tanyakan dulu.

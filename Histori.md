# Histori Proyek

Arsip keputusan, temuan, dan rencana dari bagian yang sudah selesai. Isinya dipindahkan apa adanya dari `Konteks.md` pada 22 Desember 2026. File ini tidak perlu dibaca di awal tugas. Cari di sini (misalnya dengan Grep) hanya kalau butuh rincian, misalnya angka untuk bagian 8 atau alasan sebuah keputusan.

Isi:
1. Masalah data (rincian lengkap)
2. Keputusan proyek
3. Kesalahan di notebook lama
4. Temuan bagian 0, 1, dan 2 (temuan bagian 3 ada di akhir file)
5. Hal yang sudah dibereskan
6. Rencana pengerjaan bagian 0, 1, dan 2
7. Rencana pengerjaan dan temuan bagian 3
8. Rencana pengerjaan dan temuan bagian 4
9. Rencana pengerjaan dan temuan bagian 5
10. Rencana pengerjaan dan temuan bagian 6
11. Rencana pengerjaan dan temuan bagian 7

## Masalah data (rincian lengkap)

1. **File `1d` rusak sejak Juli 2025.** Tanggalnya lengkap, tetapi volume dan harga tidak mencakup satu hari penuh. Contoh rata-rata volume harian:

   | Bulan | File `1d` | Resample dari `1h` |
   |---|---|---|
   | Jun 2025 | 14.252 | 14.252 |
   | Okt 2025 | 1.050 | 23.235 |
   | Feb 2026 | 2.392 | 29.925 |

   Harga close berbeda lebih dari 0,1% pada 216 dari 259 hari (Juli 2025–Maret 2026), paling jauh 15,3% (5 Februari 2026). Sebelum Juli 2025 close kedua file cocok. Angka ini dihitung terhadap data resmi Binance, dan sedikit berbeda dari catatan awal (215 hari, 13%) yang dihitung terhadap resample `1h`.

   **Terverifikasi (15 Desember 2026).** Baris `1d` yang rusak hanya mencakup awal setiap hari, sedangkan Open masih benar. **Dikoreksi (16 Desember 2026):** catatan sebelumnya menyebut High, Low, dan volume sama persis dengan dua jam pertama di file `1h`, padahal tidak selalu begitu. Pada 128 hari yang diikuti lompatan harga lebih dari 1% di `1d`, High sama pada 99 hari, Low pada 98 hari, dan volume tidak pernah sama persis. Berdasarkan volume kumulatif `15m`, baris rusak kebanyakan berhenti sekitar 1 sampai 2,5 jam setelah 00:00 UTC (perkiraan). Contoh 10 Februari 2026: Low di file `1d` 69.743,80 padahal Low sebenarnya 67.800 (pukul 14:00 UTC), Close 70.426 padahal sebenarnya 68.841,29, dan volume 1.148,5 BTC padahal sebenarnya 20.373,8 BTC. Median volume file `1d` sejak Juli 2025 hanya sekitar 5,9% dari volume sebenarnya (rata-ratanya 16,9% karena ada hari yang utuh). Tidak semua hari sejak Juli 2025 rusak: dibandingkan dengan resample `1h`, 230 dari 258 hari berbeda, sedangkan 28 hari sama persis, yaitu 1–4 Juli dan 24 hari pada September 2025. Penyebab di sumber data tidak diketahui.

2. **Baris duplikat di `15m`, `1h`, dan `4h`** (file `1d` tidak punya). Masing-masing file punya dua timestamp ganda (empat baris) pada Juli 2018: `1h` 7 Juli 00:00 dan 01:00, `4h` 6 Juli 00:00 dan 04:00, `15m` 7 Juli 06:00 dan 06:15. Di setiap pasangan, satu baris berharga ±6.600 (sesuai harga Juli 2018) dan satu lagi ±107.000–109.000. **Terverifikasi (16 Desember 2026):** baris berharga ±107.000 persis sama (Open, High, Low, Close, Volume) dengan candle asli Binance pada 4 Juli 2025, yaitu `1h` pukul 20:00 dan 21:00, `4h` pukul 08:00 dan 12:00, `15m` pukul 23:00 dan 23:15. Candle 4 Juli 2025 itu juga masih ada di masing-masing file dengan tanggal yang benar. Jadi baris ±107.000 adalah salinan dengan tanggal salah (2018, seharusnya 2025), bukan data baru. Keputusan: buang keenam baris itu dan pertahankan baris ±6.600.
3. **Baris tanpa tanggal:** satu baris di masing-masing file `15m`, `1h`, dan `4h`, semuanya di baris paling akhir. `Open time` dan `Close time` kosong, kolom lain terisi. **Terverifikasi (16 Desember 2026):** ketiganya candle asli. Open, High, Low, Close, Volume, dan jumlah transaksinya sama persis dengan arsip Binance untuk 15 Maret 2026 pukul 23:30 (`15m`), 22:00 (`1h`), dan 16:00 (`4h`). Baris itu sudah kosong di zip Kaggle. Penyebabnya tidak diketahui. Jadi candle terakhir sebenarnya lebih baru satu candle daripada yang tertulis di tabel Dataset. Keputusan: tanggalnya diisi dengan waktu di atas, dan kodenya ada di `btc_fix.ipynb` bagian 0 (file CSV mentah tidak diubah).
4. **Candle hilang:** 532 di `15m` (30 periode), 122 di `1h` (27 periode, 28 hari), 16 di `4h` (8 periode), 0 di `1d`; semuanya pada 2018–2021 kecuali sedikit pada 2023. **Diperiksa (16 Desember 2026):** jam yang hilang di `1h` juga tidak punya candle `15m`. Pada 28 hari yang candle `1h`-nya kurang dari 24, Open, High, Low, Close, dan Volume hasil resample sama persis dengan file `1d`, jadi tidak ada transaksi tercatat di jam yang hilang. Arsip Binance juga tidak punya candle pada waktu itu, kecuali satu (`1h` dan `15m` 2020-12-21 14:00, candle datar bervolume nol). Semua 8 periode di `4h` didahului candle yang terpotong. Penyebabnya belum diperiksa.
5. **Candle bervolume nol:** 14 di `15m` dan 3 di `1h`, tidak ada di `4h` dan `1d`. Semuanya candle datar (Open = High = Low = Close, jumlah transaksi 0). **Terverifikasi (16 Desember 2026):** harga datarnya sama dengan `Close` candle sebelumnya, dan arsip resmi Binance mencatat candle yang sama persis (volume 0, transaksi 0). Jadi ini periode tanpa transaksi di bursa (kemungkinan maintenance atau gangguan), bukan kesalahan data. Tiap periode diikuti candle yang hilang (juga tidak ada di Binance): di `15m`, candle berikutnya baru muncul pukul 22:15 (2019), 05:00 (2021), dan 14:00 (2023). Candle terakhir tiap periode termasuk candle berdurasi tidak penuh (butir 7). Rinciannya:

   | File | Waktu (UTC) | Harga datar |
   |---|---|---|
   | `1h` | 2019-06-07 21:00 | 7.930,85 |
   | `1h` | 2021-02-11 03:00 | 44.582,07 |
   | `1h` | 2023-03-24 12:00 | 28.080,00 |
   | `15m` | 2019-06-07 20:15 sampai 21:00 (4 candle) | 7.930,85 |
   | `15m` | 2021-02-11 02:30 sampai 03:30 (5 candle) | 44.582,07 |
   | `15m` | 2023-03-24 11:30 sampai 12:30 (5 candle) | 28.080,00 |

   Keputusan: baris dipertahankan, tidak dibuang dan tidak diubah. Dampaknya pada resample harian nol (total volume tetap, harga sama dengan close sebelumnya). Dampaknya ada di analisis per jam atau per menit: return candle itu otomatis 0, sehingga perlu diingat di bagian 4 (volatilitas) dan 6 (pola waktu), dan disebut sebagai keterbatasan. Jumlahnya sangat kecil (3 dari ±72.000 jam).
6. **Format waktu:** `Open time` punya spasi di akhir, dan file `1d` memakai akhiran `UTC`.
7. **Candle berdurasi tidak penuh:** `Close time` tidak sama dengan `Open time` + interval - 1 ms pada 13 baris di `15m`, 12 di `1h`, dan 20 di `4h`, semuanya antara 2018 dan 2023. Yang terpendek hanya 1 detik (`15m`), sekitar 15 detik (`1h`), dan sekitar 58 detik (`4h`). Penyebabnya belum diperiksa, dugaannya perdagangan berhenti di tengah candle (candle sebelum tiap celah `4h` terpotong, dan candle bervolume nol 24 Maret 2023 ditutup pukul 12:39:41). **Keputusan (18 Desember 2026):** barisnya dibiarkan apa adanya dan dicatat sebagai keterbatasan di bagian 6. Dampaknya pada data harian kecil, karena harga diambil dari candle pertama dan terakhir dan volume dijumlahkan.
8. **Beberapa baris berbeda dari arsip Binance yang sekarang** (diperiksa 16 Desember 2026, hanya pada 23 bulan yang punya candle hilang). (a) 9–11 Februari 2018: arsip memakai waktu yang bergeser (misalnya 09:28:14), jadi 42 baris `1h` dan 80 baris `15m` tidak punya pasangan waktu yang sama. (b) 2020-12-21 13:15–13:45: CSV berisi transaksi, sedangkan arsip mencatat candle datar bervolume nol sejak 13:30. (c) Nilai berbeda pada 2 baris `4h`, 5 baris `1h`, dan 12 baris `15m`. File `1d` cocok dengan resample `1h` pada hari bercelah, jadi data Kaggle konsisten di dalamnya. Penyebab beda dengan arsip tidak diketahui. **Diukur ulang (18 Desember 2026)** pada 23 bulan yang sama: (a) total volume `15m` pada 9–11 Februari 2018 sama di kedua sisi (31.061,59 BTC), di `1h` selisih 7,72 BTC; (b) pada 21 Desember 2020 volume candle `1h` pukul 13:00 berbeda 855 BTC (30%), `High` 0,48%, `Close` 0,15%, dan arsip punya satu candle datar bervolume nol pukul 14:00 yang tidak ada di CSV; (c) selisih harga di bawah 0,6% per candle, dan selisih volume umumnya 0,1–7 BTC (beberapa candle `15m` sampai 128–147 BTC). Dari 696 hari pada 23 bulan itu, 7 hari berbeda dari resample `1h` arsip, tetapi ketujuhnya cocok dengan candle harian resmi Binance: `Close`, `High`, dan `Low` sama persis, dan volume sama persis pada 5 hari (dua hari lain selisih 0,0012% dan 0,0006%). Arsip `1h` hari ini justru tidak konsisten dengan arsip `1d`-nya sendiri. Hanya 23 bulan itu yang dibandingkan, bulan lain sebelum Juni 2025 belum. **Keputusan (18 Desember 2026):** dibiarkan apa adanya dan dicatat sebagai keterbatasan. Dampak ke data harian tidak ada, dan ke analisis per jam atau per 15 menit sangat kecil (5 dari 16.582 jam berbeda nilainya).

Pemeriksaan silang antara `1h` dan `1d` sudah dilakukan. Pada 18 Desember 2026, `15m` dan `4h` juga dicocokkan dengan `1h` (langkah 6 bagian 0), dan hasilnya konsisten.

**Verifikasi file `1h` ke data resmi Binance (15 Desember 2026).** Pembanding: arsip publik Binance (`data.binance.vision`, `BTCUSDT-1h` dan `BTCUSDT-1d` per bulan, checksum SHA-256 cocok), yaitu sumber asli dataset Kaggle ini. Periode Juni 2025–15 Maret 2026 (6.910 jam): Open, High, Low, Close, Volume, dan jumlah transaksi sama persis 100%, tanpa jam hilang atau berlebih. Resample `1h` juga sama persis dengan candle harian resmi Binance pada 257 hari penuh. Kesimpulan: file `1h` dapat dipercaya untuk periode itu, dan yang rusak hanya file `1d`. Sebelum Juni 2025 baru dicocokkan sebagian, yaitu 23 bulan yang punya candle hilang (lihat butir 8). Situs harga lain (misalnya CoinMarketCap) tidak cocok dijadikan pembanding karena harganya rata-rata banyak bursa.

## Keputusan proyek

- Data harian dibuat dengan resample dari `1h`, bukan dari file `1d`. Keputusan ini sudah terbukti benar lewat pencocokan dengan data resmi Binance (lihat bagian masalah data).
- Data bersih disimpan ke `data/processed/` supaya bisa dibaca dashboard. Isinya (18 Desember 2026): `btc_15m_clean.csv` (41,2 MB), `btc_1h_clean.csv` (10,5 MB), dan `btc_1d_from_1h.csv` (0,5 MB). Bagian 1 sampai 8 membaca file ini, bukan CSV mentah. Bagian 1 menambahkan `btc_fase_pasar.csv` (tabel fase bull dan bear pada ambang 20%, 44 baris, 6,1 KB). `15m` ikut disimpan atas permintaan pengguna karena dipakai di bagian 6 dan dashboard. Kolom `Ignore` tidak disimpan. Data harian punya kolom tambahan `Jumlah candle 1h`.
- Folder `data/` (termasuk `data/processed/`) ikut di-push ke GitHub, jadi `.gitignore` tidak lagi mengabaikannya. Pengecualian: file `data/*.zip` diabaikan (18 Desember 2026). File terbesar `btc_15m_data_2018_to_2025.csv` sekitar 44 MB, masih di bawah batas 100 MB per file di GitHub. Pantau ukuran file di `data/processed/` supaya tidak melewati batas itu.
- Dataset bersumber dari Kaggle `novandraanugrah/bitcoin-historical-datasets-2018-2024` (judul halamannya "BITCOIN Historical Datasets 2018-2026 Binance API").
- Analisis dikerjakan ulang dari nol. Angka dari notebook lama tidak dipakai.
- Candle bervolume nol di `15m` dan `1h` dipertahankan apa adanya (periode tanpa transaksi di Binance, bukan kesalahan data). Informasinya dicatat di masalah data nomor 5 (16 Desember 2026).
- Baris tanpa tanggal di `15m`, `1h`, dan `4h` tidak dibuang. `Open time` dan `Close time`-nya diisi dari hasil pencocokan dengan arsip resmi Binance (16 Desember 2026). `Close time` = `Open time` + panjang interval − 1 milidetik.

## Kesalahan di notebook lama

- Label naik/turun terbalik: `Open - Close > 0` diberi label "Naik", padahal artinya harga turun.
- Bagian PACF mencetak nilai ACF.
- Sumber datanya file `1d` yang rusak.

## Temuan bagian 0, 1, dan 2

Dari bagian 0 (selesai 18 Desember 2026). Kesimpulannya untuk pembaca ada di bagian "Kesimpulan Bagian 0" di akhir `btc_fix.ipynb`.

- Keempat file punya 12 kolom dengan nama dan urutan sama, tipe data sama (2 kolom datetime UTC, 8 float64, 2 int64), dan semuanya mulai 1 Januari 2018 00:00 UTC dengan `Open` yang sama (13.715,65).
- Waktu akhir berbeda: `1d` 16 Maret 2026, `15m` 15 Maret 23:15, `1h` 15 Maret 21:00, `4h` 15 Maret 12:00 (belum menghitung baris terakhir yang tanggalnya kosong).
- Nilai kosong hanya ada di `Open time` dan `Close time`, satu baris di `15m`, `1h`, `4h`, yaitu baris terakhir. File `1d` tidak punya nilai kosong.
- Baris terakhir itu candle asli. Pada 16 Desember 2026 dicek ulang terhadap arsip Binance: Open, High, Low, Close, Volume, dan jumlah transaksinya sama persis dengan 15 Maret 2026 pukul 22:00 (`1h`), 16:00 (`4h`), dan 23:30 (`15m`).
- Tidak ada baris yang melanggar aturan OHLC dan tidak ada harga nol atau negatif di keempat file. File `1d` juga lolos, jadi cek ini tidak mendeteksi kerusakannya.
- Di `15m`, `1h`, dan `4h` tidak ada lompatan `Open` terhadap `Close` sebelumnya yang lebih dari 1% (paling besar 0,57%), dihitung hanya antar candle yang berurutan.
- File `1d` punya 128 lompatan lebih dari 1% (paling besar 13,29%), semuanya sesudah Juni 2025. Penyebabnya `Close` baris rusak terekam di awal hari (lihat masalah data nomor 1).
- Candle ekstrem (10 return dan 10 rentang terbesar) cocok di resolusi lain: 17 dari 17 di `1h` (dengan gabungan `15m`), 17 dari 17 di `4h` (dengan gabungan `1h`), dan 12 dari 12 jam di `15m` (dengan `1h`). Ini membuktikan konsistensi antar-file, bukan kebenaran terhadap sumber luar.
- File `1d` sama persis dengan resample `1h` pada 2.738 hari sebelum Juli 2025. Sejak Juli 2025 hanya 28 dari 258 hari yang sama, dan 215 hari punya selisih `Close` lebih dari 0,1% (paling besar 15,32% pada 5 Februari 2026). Hari pertama yang selisih `Close`-nya lebih dari 0,1% adalah 5 Juli 2025.
- Sejak Juli 2025, volume `1d` rata-rata hanya 16,94% dari hasil resample `1h`, atau 6,83% kalau hanya dihitung pada 230 hari rusak.
- Baris `1d` yang rusak diperkirakan berhenti merekam pada median 90 menit sesudah 00:00 UTC (persentil 10: 75 menit, persentil 90: 150 menit).
- Pemeriksaan silang semua candle (setelah pembersihan), membandingkan 9 kolom angka dan `Close time`: resample `15m` ke `1h` sama persis dengan file `1h` pada 71.781 dari 71.781 jam, dan resample `1h` ke `4h` sama persis dengan file `4h` pada 17.958 dari 17.959 candle. Candle besar yang tidak penuh juga cocok (23 dari 23 di `1h`, 35 dari 36 di `4h`), jadi celah di ketiga file jatuh pada waktu yang sama.
- Satu-satunya beda: `Open` candle `4h` 24 Maret 2023 12:00 adalah 28.079,99, sedangkan resample `1h` 28.080,00. Penyebabnya, file `4h` mengambil `Open` dari candle pertama yang ada transaksinya (berlaku di 17.959 dari 17.959 candle `4h`), sedangkan resample memakai candle datar bervolume nol pukul 12:00. Ini bukan kesalahan data, dan barisnya tidak diubah.
- Data harian dari resample `1h` berisi 2.996 hari (1 Januari 2018 sampai 15 Maret 2026), tanpa hari kosong. Ada 29 hari dengan candle `1h` kurang dari 24: 28 hari karena candle hilang pada 2018–2023 (paling sedikit 1 candle, pada 2018), dan 15 Maret 2026 yang baru berisi 23 jam karena data berakhir pukul 22:00 UTC. Keputusan pengguna (18 Desember 2026): 15 Maret 2026 tetap dipakai, karena hanya kurang 1 jam dan 28 hari lain juga kurang dari 24 candle. Bedanya, jam 23:00 yang kurang di hari itu tidak ada karena data berakhir (bukan karena tidak ada transaksi), jadi volumenya sedikit lebih kecil dari yang sebenarnya.
- Data bersih `15m` berisi 287.083 baris dan `1h` 71.781 baris (masing-masing 2 baris duplikat dibuang), tanpa nilai kosong dan tanpa `Open time` ganda. Ketiga file di `data/processed/` dibaca ulang setelah disimpan, dan isinya sama persis.

Dari bagian 1 (selesai 18 Desember 2026). Kesimpulannya untuk pembaca ada di bagian "Kesimpulan Bagian 1" di akhir `btc_fix.ipynb`.

- Data harian 2.996 hari (1 Januari 2018 sampai 15 Maret 2026), berurutan tanpa celah. `Close` pertama 13.380,00 USDT dan `Close` terakhir 72.749,44 USDT (5,44 kali).
- `Close` tertinggi 124.658,54 USDT pada 6 Oktober 2025, terendah 3.211,72 USDT pada 15 Desember 2018 (38,81 kali). `Close` terakhir berada 41,6% di bawah `Close` tertinggi. Ini `Close` harian, bukan `High` atau `Low` di dalam hari.
- Rentang tertinggi terhadap terendah per tahun paling lebar pada 2020 (6,03 kali) dan 2018 (5,31 kali), dan paling sempit pada 2025 (1,63 kali). Apakah BTC makin stabil belum bisa disimpulkan dari rentang ini, karena rentang tertinggi dan terendah setahun hanya memakai dua hari. Hal itu diuji di bagian 4 dengan volatilitas harian.
- Titik ekstrem tahunan sering jatuh di pergantian tahun (31 Desember 2020 dan 1 Januari 2021, lalu 1 Januari 2022 dan 1 Januari 2023), jadi tahun kalender tidak cocok sebagai batas siklus.
- Puncak dan lembah (aturan ambang 20% pada `Close` harian): 44 titik balik terkonfirmasi, lolos pemeriksaan terpisah (ekstrem di antara tetangga, ambang terpenuhi saat konfirmasi, tidak ada titik terlewat). Titik pertama (1 Januari 2018) hanya hari pertama data, bukan lembah pasar, jadi ada 43 titik balik pasar: 22 puncak dan 21 lembah. Per tahun: 2018 ada 8, 2019 ada 6, 2020 ada 2, 2021 ada 11, 2022 ada 5, 2023 ada 2, 2024 ada 6, 2025 ada 3.
- Jarak antar titik balik median 48 hari. Tiga pasang hanya 3 sampai 7 hari (24–27 Oktober 2019, 8–14 Juni 2021, 21–28 Februari 2021), yang terpanjang 302 hari (12 Maret 2020 sampai 8 Januari 2021). Ambang 20% menghasilkan sebagian fase sangat pendek, dan ini diuji dengan 30% dan 50% di header 4.
- Jeda konfirmasi titik balik median 15 hari, rata-rata 19,2 hari, terpanjang 60 hari (puncak 13 Juli 2023 dipastikan 11 September 2023). Titik balik baru diketahui belakangan, jadi di bagian 7 sinyal tidak boleh memakai titik balik pada tanggal titiknya, hanya pada tanggal konfirmasinya.
- Titik sementara di akhir data: lembah 5 Februari 2026 (62.909,86), belum terkonfirmasi karena `Close` terakhir (72.749,44) baru naik 15,6% darinya (butuh 75.491,83). Dari puncak terakhir (6 Oktober 2025, 124.658,54) harga turun 49,5% dalam 122 hari.
- Fase (ambang 20%): 44 fase, 22 bull dan 22 bear. Sebanyak 42 lengkap, 1 terpotong di awal data (bull 1–6 Januari 2018) dan 1 sementara di akhir data (bear 6 Oktober 2025 sampai 5 Februari 2026, 122 hari, −49,5%). Data 5 Februari sampai 15 Maret 2026 (38 hari) belum masuk fase mana pun.
- Fase lengkap: 21 bull dan 21 bear, durasi median 48 dan 49 hari (hampir sama). Bull terpanjang 302 hari (12 Maret 2020 sampai 8 Januari 2021, +745,5%), bear terpanjang 144 hari (24 Juli sampai 15 Desember 2018, −61,8%). Enam bull lebih dari 130 hari, hanya satu bear lebih dari 100 hari. Dari 2.830 hari fase lengkap, 61,2% dalam bull dan 38,8% dalam bear. Median besar perubahan bull 56,2% dan bear 30,5% (tidak bisa dibandingkan langsung karena asimetri persentase).
- Sebanyak 15 dari 42 fase lengkap berlangsung 30 hari atau kurang. Lima bear hanya turun 20,0% sampai 21,8%, sehingga sangat peka terhadap ambang. Ini bahan uji kepekaan di header 4.
- Tabel fase disimpan ke `data/processed/btc_fase_pasar.csv` (44 baris, kolom `Status` dan `Ambang (%)`), dibaca ulang dan sama persis. Fase sementara harus diperbarui kalau data bertambah.
- Pemeriksa titik balik (header 2) diperbaiki pada 18 Desember 2026. Versi lama menandai "titik terlewat" kalau ada kenaikan atau penurunan sebesar ambang di dalam satu fase, walaupun titik awal pasangan itu sendiri belum memenuhi ambang. Pada ambang 50% ini menghasilkan satu kegagalan palsu (kenaikan 56% Desember 2019 sampai Februari 2020 di dalam bear Juni 2019 sampai Maret 2020, padahal lembah Desember 2019 hanya 49,4% di bawah puncak Juni 2019). Versi baru hanya menghitung pasangan lembah dan puncak yang keduanya memenuhi ambang. Hasil 20% tidak berubah (0 kegagalan), dan uji kerusakan sengaja (titik dihapus, sepasang titik dihapus, ambang diganti, titik digeser) tetap terdeteksi.
- Uji kepekaan (header 4): ambang 20%, 30%, dan 50% menghasilkan 43, 19, dan 10 titik balik pasar, serta 42, 17, dan 8 fase lengkap. Semua titik pada 30% dan 50% juga ada di daftar 20%, jadi ambang besar hanya membuang titik dan tidak menggeser tanggal. Pemeriksaan lolos di ketiga ambang.
- Durasi median bull 48, 66, dan 152 hari, sedangkan bear 49, 86,5, dan 273 hari. Fase lengkap 30 hari atau kurang ada 15, 4, dan 1. Jeda konfirmasi median 15, 32, dan 69 hari (terpanjang pada 50%: 260 hari).
- Porsi hari bull 61,2%, 69,9%, dan 41,6%. Turunnya pada 50% terjadi karena kenaikan 21 November 2022 sampai 6 Oktober 2025 (1.050 hari, +689,9%) masih sementara di ambang itu: penurunan dari puncak Oktober 2025 (49,5%) belum mencapai 50%. Pada 30% kenaikan yang sama berstatus lengkap.
- Titik yang muncul di ketiga ambang: lembah 15 Desember 2018, 12 Maret 2020, 21 November 2022, dan puncak 26 Juni 2019, 13 April 2021, 8 November 2021. Pada 50%, bear terpanjang 378 hari (8 November 2021 sampai 21 November 2022, −76,6%) dan bull lengkap terpanjang 397 hari (12 Maret 2020 sampai 13 April 2021, +1.224,5%).
- Keputusan: ambang utama tetap 20%. Hasil 30% dan 50% hanya pembanding dan tidak disimpan ke `data/processed/`.
- MA200 (header 5, rata-rata Close 200 hari termasuk hari ini): baru tersedia sejak 19 Juli 2018 (2.797 dari 2.996 hari). Close di atas MA200 pada 1.586 hari (56,7%). Per tahun: 2019 52,1%, 2020 77,6%, 2021 70,7%, 2023 80,5%, 2024 80,1%, 2025 73,2%, dan 0% pada 2022 (365 hari penuh). Tahun 2018 (166 hari) dan 2026 (74 hari) juga 0% tetapi hanya sebagian tahun. Close terakhir 22,6% di bawah MA200 (72.749,44 lawan 93.949,35).
- Kaitan dengan fase 20% (2.636 hari fase lengkap yang punya MA200): hari bull di atas MA200 pada 69,3%, hari bear di bawah MA200 pada 57,7%. Sejalan pada 65,0% hari. Dari 33 fase lengkap (minimal 10 hari ber-MA200), 15 mayoritas harinya di sisi berlawanan (4 bull, 11 bear). Harga berganti sisi terhadap MA200 sebanyak 60 kali (2021: 19, 2025: 17), lebih banyak daripada 42 fase lengkap. MA200 hanya pembanding, bukan pengganti definisi fase, dan tidak disimpan ke `data/processed/`.
- Halving (header 6). Sumber tanggal: waktu blok dari blockchain.info dan BlockCypher (diakses 18 Desember 2026, hash dan waktu sama di kedua sumber). Blok 630.000 pada 11 Mei 2020 19:23:43 UTC dan blok 840.000 pada 20 April 2024 00:09:27 UTC. mempool.space dan blockstream.info tidak bisa diakses dari komputer ini.
- Halving 2020 jatuh di dalam bull 12 Maret 2020 sampai 8 Januari 2021 (60 hari setelah lembah, 242 hari sebelum puncak). Halving 2024 jatuh di dalam bear 13 Maret sampai 1 Mei 2024 (38 hari setelah puncak, 11 hari sebelum lembah). Close pada kedua hari halving di atas MA200.
- Dalam 694 hari setelah halving (panjang data setelah halving 2024): halving 2020 +561,9% setelah 365 hari, tidak pernah di bawah Close hari halving, tertinggi hari ke-546 (+688,7%). Halving 2024 +31,2% setelah 365 hari, sempat −16,9%, di bawah Close hari halving pada 122 dari 695 hari, tertinggi hari ke-534 (+92,0%), dan hari ke-694 +12,0%.
- Hanya dua kejadian, jadi deskriptif saja. Halving tidak dipakai untuk menentukan fase atau sebagai sinyal di bagian 7.
- Rumusan yang disetujui pengguna untuk kesimpulan: tidak terlihat pola yang konsisten antara tanggal halving dan pergerakan harga sesudahnya, dan jumlah kejadiannya terlalu sedikit untuk menyimpulkan ada atau tidaknya pengaruh.

Dari bagian 2 (selesai 20 Desember 2026). Kesimpulannya untuk pembaca ada di bagian "Kesimpulan Bagian 2" di akhir `btc_fix.ipynb`.

- Return harian (header 1): 2.996 nilai. Gabungan seluruhnya +430,41%, sama dengan `Close` terakhir dibagi `Open` 1 Januari 2018.
- Hari naik 1.527 (50,97%), hari turun 1.469 (49,03%), tanpa hari tetap. Rata-rata besar return pada hari naik 2,36% dan pada hari turun 2,22%.
- Simple return: rata-rata +0,116%, median +0,047%, simpangan baku 3,43% per hari. Rata-rata log return +0,056%.
- Return terbesar +19,54% (8 Februari 2021), terkecil −39,50% (12 Maret 2020, `Close` 7.934,52 menjadi 4.800,00).
- Return per tahun kalender (header 2): 2018 −73,00%, 2019 +94,31%, 2020 +301,98%, 2021 +59,79%, 2022 −64,21%, 2023 +155,61%, 2024 +121,31%, 2025 −6,33%, dan 2026 (tahun berjalan, 74 hari) −17,00%. Dari 8 tahun penuh, 5 naik dan 3 turun, median +77,05%. Hasilnya cocok dengan gabungan return harian per tahun.
- Return total +430,41% (5,30 kali) dalam 2.996 hari. CAGR (365 hari) +22,54% per tahun, atau +26,07% kalau dihitung sampai 31 Desember 2025 (2.922 hari). CAGR jauh di bawah median return tahunan karena dua tahun turun dalam (2018 dan 2022).
- Return per bulan (header 3, deskriptif tanpa uji): 99 bulan, Maret 2026 bulan berjalan (15 hari). Dari 98 bulan penuh, 50 naik (51,0%) dan 48 turun. Median +0,24%, simpangan baku 19,67%. Terbaik Mei 2019 (+60,78%), terburuk Juni 2022 (−37,29%). Naik lebih dari 20% pada 19 bulan, turun lebih dari 20% pada 6 bulan (batas 30%: 11 dan 4). Hasilnya cocok dengan gabungan return harian per bulan.
- Median per bulan kalender berkisar −11,67% (November) sampai +12,42% (Juli), tetapi selisih terbesar dan terkecil di bulan yang sama 20,92 sampai 96,21 poin persen. Setiap bulan kalender punya tahun naik dan tahun turun. Tidak ada klaim pola musiman (keputusan C).
- Distribusi log return harian (header 4): rata-rata +0,056%, simpangan baku 3,479%, skewness −1,136, excess kurtosis 17,582. Jarque-Bera 39.235,3 (p-value tercetak 0), jadi tidak normal. Tanpa 12 Maret 2020: skewness −0,156, excess kurtosis 3,905 (kemiringan hampir seluruhnya dari satu hari itu, ekor gemuk tetap ada).
- Dibanding distribusi normal dengan rata-rata dan simpangan baku yang sama: gerak lebih dari 5% lebih jarang (turun 175 lawan 219, naik 166 lawan 232,6), 78,3% hari dalam ±1 simpangan baku (normal 68,3%). Gerak lebih dari 10% lebih sering (turun 35 lawan 5,768, naik 26 lawan 6,384). Lebih dari 4 simpangan baku 14 hari (normal 0,19), lebih dari 5 simpangan baku 3 hari (normal 0,0017). 12 Maret 2020 berjarak −14,5 simpangan baku. Ini dipakai sebagai alasan VaR dan CVaR di bagian 3 tidak boleh hanya mengandaikan distribusi normal.
- Hari ekstrem (header 5, simple return): 10 hari terbaik semuanya di fase bull (satu bull terpotong), 10 hari terburuk semuanya di fase bear (satu bear sementara). Sebagian karena cara fase ditentukan. Hari terbaik hanya 2018–2022, tidak ada sesudah 28 Februari 2022. Hari terburuk 2018–2026, termasuk 5 Februari 2026 (−14,02%).
- Kedekatan: 4 dari 10 hari terbaik terjadi dalam 30 hari dari salah satu hari terburuk (2 dalam 7 hari), sedangkan kalau dipilih acak rata-ratanya 1,8 (18,5% hari dekat dengan hari terburuk). Pasangan terdekat 12 Maret 2020 (−39,50%) dan 13 Maret 2020 (+16,22%). Belum diuji, hanya isyarat pengelompokan untuk bagian 4.
- Tanpa N hari terbaik (eksperimen pikiran, tanpa biaya): beli dan tahan +430,41%. Tanpa 5, 10, 20, 30 hari terbaik: +143,70%, +30,50%, −56,70%, −84,12%. Tanpa hari terburuk: +1.672,79%, +3.579,69%, +12.513,55%, +37.142,92%. Tanpa keduanya: +714,52%, +805,35%, +929,79%, +1.014,68%. Pada N = 10, 1.000 USDT menjadi 5.304,12 (beli dan tahan), 1.305,02 (tanpa terbaik, CAGR +3,30%), 36.796,94 (tanpa terburuk, CAGR +55,15%), dan 9.053,46 (tanpa keduanya, CAGR +30,79%). 10 hari = 0,33% dari 2.996 hari.
- Catatan untuk bagian berikutnya (dari kesimpulan bagian 2): VaR dan CVaR di bagian 3 harus menyertakan perhitungan historis, bukan hanya distribusi normal. Bagian 4 menguji apakah hari ekstrem dan volatilitas tinggi berkelompok. Bagian 7 memakai beli dan tahan sejak `Open` 1 Januari 2018 (+430,41%, CAGR +22,54%, tanpa biaya) sebagai pembanding.

## Hal yang sudah dibereskan

- **Kernel `env_general` di luar VS Code crash saat numpy melakukan perkalian matriks** (ditemukan 20 Desember 2026, kode Windows `0xc06d007f`). Akibatnya semua grafik matplotlib ikut crash dan kernel mati. Penyebabnya layer threading MKL bawaan (`INTEL`). Dengan `MKL_THREADING_LAYER=TBB` atau `SEQUENTIAL` semuanya normal. File `conda-meta/state` environment itu sudah mengatur `TBB` (diubah 19 Desember 2026 pukul 22.22, setelah `openjdk` dipasang pukul 21.51), tetapi pengaturan itu hanya berlaku lewat `conda activate`, sedangkan kernel Jupyter menjalankan `python.exe` langsung. Di VS Code notebook berjalan normal (Run All pengguna pada 20 Desember 2026 tanpa error, termasuk semua grafik), jadi masalah ini hanya muncul kalau kernel dijalankan dari terminal tanpa aktivasi, misalnya lewat `nbclient`. Untuk itu jalankan dengan `MKL_THREADING_LAYER=TBB`.

Sudah dibereskan pada 15 Desember 2026: slug Kaggle dan URL clone di `README.md`, bagian Cakupan Analisis, Struktur Folder, dan library (Streamlit) di `README.md`, serta `.gitignore` yang tidak lagi mengabaikan `data/`.

- File zip (sekitar 20 MB) sudah dikeluarkan dari git oleh pengguna pada 18 Desember 2026 (commit `90927fa`), dan `.gitignore` memuat `data/*.zip` supaya tidak masuk lagi. Filenya masih ada di komputer, dan CSV di `data/` dan `data/processed/` tetap dilacak. Zip masih ada di riwayat commit lama, jadi ukuran repo di GitHub tidak langsung turun. Aturan ignore ini hanya untuk zip, tidak mengubah keputusan bahwa `data/` ikut di-push.

## Rencana pengerjaan bagian 0 (pengecekan dan pembersihan)

Dikerjakan di `btc_fix.ipynb`. Tujuannya menjawab: apakah data bisa dipercaya, dan apakah keempat file konsisten. Candle yang hilang di tengah data tidak diisi, hanya dilaporkan. Satu-satunya pengisian adalah tanggal pada baris terakhir (lihat Keputusan).

1. **[Selesai] Muat dan rapikan format.** Baca keempat CSV. Buang spasi di akhir `Open time` (file `1h` punya spasi tak terlihat di ujung teks) dan akhiran ` UTC` (file `1d`), lalu ubah ke datetime UTC. Tampilkan jumlah baris, rentang waktu, dan tipe data tiap file.
2. **[Selesai] Tangani baris bermasalah.**
   - [Selesai] Baris tanpa tanggal (satu per file `15m`, `1h`, `4h`): tanggalnya diisi dari arsip Binance, tidak dibuang. Kodenya ada di sel pengisian pada `btc_fix.ipynb`.
   - [Selesai] Duplikat di `1h`, `4h`, dan `15m` (empat baris per file, Juli 2018): buang baris berharga ±107.000 karena itu salinan candle 4 Juli 2025 yang tanggalnya salah. Pertahankan baris ±6.600. Dua baris dibuang per file; kodenya ada di sel "Duplikasi".
   - [Selesai diputuskan] Candle bervolume nol (14 di `15m`, 3 di `1h`): dipertahankan, karena itu candle datar tanpa transaksi yang sama persis dengan Binance. Informasinya dicatat di masalah data nomor 5. Diputuskan tidak menambahkan kolom penanda `tanpa_transaksi` (16 Desember 2026).
3. **[Selesai] Cek candle hilang.** Keputusan: dibiarkan, tidak diisi. Kodenya ada di bagian "Cek Candle Hilang" (tiga sel). **Keputusan tahap berikutnya (18 Desember 2026):** hari yang kurang dari 24 candle ditandai dengan kolom `Jumlah candle 1h` dan tetap dipakai (termasuk 15 Maret 2026); return per jam atau per 15 menit hanya dihitung antar candle yang berurutan (tidak melintasi celah), dan kalau tidak berurutan nilainya dikosongkan (NaN).
4. **[Selesai] Cek konsistensi internal.** High ≥ Open, Close, Low dan Low ≤ Open, Close, High. Tidak ada harga nol atau negatif. Tidak ada lonjakan harga yang tidak masuk akal. Keputusan: tidak ada baris yang dibuang atau diubah, dan candle ekstrem dipertahankan (16 Desember 2026). Kodenya ada di bagian "Cek Konsistensi" (tiga sel); hasilnya ada di Temuan.
5. **[Selesai] Bukti kerusakan file `1d`.** Bandingkan `1d` dengan resample `1h` hari demi hari: grafik volume bulanan, tabel hari dengan selisih Close >0,1%, dan contoh 10 Februari 2026 yang menunjukkan baris `1d` hanya mencakup sekitar 2 jam pertama. Catat bahwa sebelum Juli 2025 keduanya identik. Keputusan: file `1d` tidak dipakai untuk analisis (16 Desember 2026). Kodenya ada di bagian "Kerusakan Dataset 1D" (lima sel); hasilnya ada di Temuan.
6. **[Selesai] Pemeriksaan silang antar-resolusi.** Resample `15m` ke `1h` dan `1h` ke `4h` (file `4h` tidak bisa dipecah menjadi `1h`, jadi arahnya dibalik dari rencana awal), lalu hitung persentase yang sama dengan file aslinya. Keputusan: tidak ada baris yang dibuang atau diubah. Kodenya ada di bagian "Pemeriksaan Konsistensi antar Interval" (tiga sel); hasilnya ada di Temuan.
7. **[Selesai] Keputusan dan penyimpanan.** Data harian dibuat seluruhnya dari resample `1h` (bukan digabung dengan `1d`), dengan kolom `Jumlah candle 1h` sebagai penanda hari yang kurang dari 24 candle. Hasil bersih disimpan ke `data/processed/`: `btc_15m_clean.csv`, `btc_1h_clean.csv`, dan `btc_1d_from_1h.csv`. Kodenya ada di bagian "Keputusan dan Penyimpanan" (tiga sel); hasilnya ada di Temuan.
8. **[Selesai] Penutup.** Ditulis sebagai lima sel markdown "Kesimpulan Bagian 0" di akhir `btc_fix.ipynb`. Isinya: jawaban dua pertanyaan bagian 0, tabel baris sebelum dan sesudah pembersihan (6 baris dibuang, 3 tanggal diisi, tidak ada harga atau volume yang diubah), kerusakan `1d`, hal yang dibiarkan apa adanya, pemeriksaan silang, catatan untuk bagian 1–8, keterbatasan, dan keputusan akhir untuk hal yang dibiarkan apa adanya.

Diputuskan (18 Desember 2026): pencocokan dengan data resmi Binance tidak dimasukkan ke notebook, cukup tercatat di bagian masalah data di atas. Cakupan pencocokannya juga tidak diperluas: `1h` Juni 2025–Maret 2026 dan 23 bulan yang punya candle hilang. Notebook menyebut bahwa pengecekannya dilakukan di luar notebook.

## Rencana pengerjaan bagian 1 (harga dan siklus)

Dikerjakan di `btc_fix.ipynb`, di bawah kesimpulan bagian 0, dengan judul baru "Bagian 1: Harga dan Siklus". Pertanyaannya: kapan bull dan bear market terjadi, dan berapa lama. Bagian ini hanya membahas level harga dan fase pasar. Return per tahun, drawdown, dan volatilitas dibahas di bagian 2 sampai 4, jadi tidak dihitung di sini kecuali perubahan harga per fase.

Data: `data/processed/btc_1d_from_1h.csv`, kolom `Close` harian (UTC). Periodenya 1 Januari 2018 sampai 15 Maret 2026 (2.996 hari), termasuk 15 Maret 2026 yang hanya 23 jam (sesuai keputusan bagian 0). File `1d` mentah tidak dipakai.

Pembagian header di notebook (pengguna, 18 Desember 2026). Judul besarnya `# Bagian 1: Harga dan Siklus`, lalu tujuh header `##`:

| Header | Judul | Langkah |
|---|---|---|
| 1 | Muat Data dan Gambaran Harga | 1 dan 2 |
| 2 | Puncak dan Lembah | 3 |
| 3 | Fase Bull dan Bear (termasuk menyimpan tabel fase) | 4 dan 5 |
| 4 | Uji Kepekaan Ambang | 6 |
| 5 | Pembanding: MA200 | 7 |
| 6 | Kaitan dengan Halving | 8 |
| 7 | Kesimpulan Bagian 1 | 9 |

1. (Header 1) **[Selesai] Muat data harian bersih.** Baca file di atas dengan `parse_dates=['Open time', 'Close time']`, jadikan `Open time` sebagai indeks, dan tampilkan jumlah hari, rentang waktu, serta harga awal dan akhir. Notebook harus tetap bisa dijalankan dari atas ke bawah, jadi bagian 1 memuat ulang data dari file, bukan memakai variabel bagian 0.
2. (Header 1) **[Selesai] Gambaran harga.** Grafik `Close` harian dengan skala log, judul, label sumbu, dan satuan (USDT). Tandai harga tertinggi dan terendah sepanjang data beserta tanggalnya. Tabel per tahun: harga tertinggi, terendah, dan tanggalnya. Jelaskan kenapa skala log dipakai (perubahan persentase yang sama terlihat sama tinggi).
3. (Header 2) **[Selesai] Tentukan puncak dan lembah.** Pakai aturan ambang 20% (lihat keputusan A dan B): puncak dipastikan setelah harga turun minimal 20% darinya, dan lembah dipastikan setelah harga naik minimal 20% darinya. Hasilnya daftar titik balik bergantian: puncak, lembah, puncak, dan seterusnya, dengan tanggal dan harga.
4. (Header 3) **[Selesai] Bentuk fase bull dan bear.** Fase bull dari lembah ke puncak berikutnya, fase bear dari puncak ke lembah berikutnya. Tabel fase: jenis, tanggal mulai dan akhir, durasi (hari), harga awal dan akhir, perubahan (%). Grafik harga skala log dengan latar berwarna untuk fase bull dan bear.
5. (Header 3) **[Selesai] Ringkasan durasi dan besar fase.** Jumlah fase, median dan rentang durasi, serta perubahan harga untuk bull dan bear secara terpisah. Fase pertama dan terakhir ditandai sebagai terpotong, karena awal dan akhirnya ditentukan oleh batas data, bukan oleh pasar, sehingga tidak ikut dalam median durasi (atau ditampilkan terpisah).
6. (Header 4) **[Selesai] Uji kepekaan definisi.** Ulangi langkah 3 sampai 5 dengan ambang 30% dan 50% (ambang utama tetap 20%), lalu bandingkan jumlah fase dan durasinya. Tujuannya menunjukkan seberapa jauh hasil bergantung pada definisi bull dan bear.
7. (Header 5) **[Selesai] Pembanding: harga terhadap rata-rata bergerak 200 hari.** Persentase hari harga di atas MA200 per tahun, sebagai cara lain melihat rezim pasar. Hanya pembanding, bukan definisi utama.
8. (Header 6) **[Selesai] Kaitan dengan halving.** Tandai tanggal halving yang ada di dalam data pada grafik, lalu lihat letaknya terhadap fase. Hanya deskriptif. Dengan dua halving di dalam data, ini tidak cukup untuk menyimpulkan sebab-akibat. Tanggal halving harus diambil dari sumber yang bisa dicek, bukan dari ingatan.
9. (Header 7) **[Selesai] Penutup bagian 1.** Insight yang menjawab pertanyaan utama dengan angka dari output, keterbatasan, dan pembaruan tabel status serta temuan di `Konteks.md`. Tabel fase pada ambang utama 20% ditulis ke `data/processed/` (misalnya `btc_fase_pasar.csv`) untuk dashboard (keputusan D).

Keterbatasan yang perlu disebut di bagian ini:
- Jumlah siklus lengkap di data sangat sedikit, jadi rata-rata durasi tidak bisa dipakai untuk memprediksi siklus berikutnya.
- Fase pertama dan terakhir terpotong oleh batas data.
- Hasil bergantung pada definisi bull dan bear (lihat langkah 6).
- Titik balik hanya bisa dipastikan setelah harga bergerak cukup jauh, jadi fase yang sedang berjalan pada akhir data belum tentu sudah selesai.
- Harga dalam USDT dari satu bursa.

Keputusan pengguna (18 Desember 2026):
- **A. Metode:** aturan ambang persentase. Puncak dipastikan setelah harga turun minimal X% darinya, dan lembah dipastikan setelah harga naik minimal X% darinya.
- **B. Ambang utama: 20%.** Ambang ini ditetapkan sebelum melihat hasil. Karena BTC sangat bergejolak, 20% bisa menghasilkan banyak fase pendek, dan ini ditampilkan apa adanya lalu dibandingkan dengan 30% dan 50% di uji kepekaan (langkah 6).
- **C. Langkah 7 (MA200) dan 8 (halving) dikerjakan.** Tanggal halving diambil dari sumber yang bisa dicek, bukan dari ingatan, dan sumbernya dicatat di notebook.
- **D. Tabel fase disimpan** ke `data/processed/` untuk dashboard.

## Rencana pengerjaan bagian 2 (return)

Dikerjakan di `btc_fix.ipynb`, di bawah kesimpulan bagian 1, dengan judul `# Bagian 2: Return`. Pertanyaannya: berapa return per tahun, dan berapa yang tersisa tanpa 10 hari terbaik. Bagian ini membahas besar return. Drawdown, VaR, CVaR, Sharpe, dan Sortino masuk bagian 3, sedangkan volatilitas dan pengelompokannya masuk bagian 4.

Data: `data/processed/btc_1d_from_1h.csv`, kolom `Open` dan `Close` harian (UTC), 1 Januari 2018 sampai 15 Maret 2026 (2.996 hari). Return harian dihitung dari `Close` hari ini terhadap `Close` kemarin. Hari dengan candle `1h` kurang dari 24 tetap dipakai sesuai keputusan bagian 0. Tabel fase bagian 1 (`btc_fase_pasar.csv`) boleh dipakai sebagai keterangan.

Pembagian header (disetujui 20 Desember 2026):

| Header | Judul | Langkah |
|---|---|---|
| 1 | Return Harian | 1 |
| 2 | Return per Tahun | 2 |
| 3 | Return per Bulan | 3 |
| 4 | Distribusi Return | 4 |
| 5 | Hari Terbaik dan Terburuk | 5 dan 6 |
| 6 | Kesimpulan Bagian 2 | 7 |

1. (Header 1) **[Selesai] Return harian.** Hitung simple return dan log return harian. Statistik deskriptif: jumlah hari, rata-rata, median, simpangan baku harian, persentase hari naik, hari turun, dan hari tanpa perubahan, serta return terbesar dan terkecil beserta tanggalnya. Label naik dan turun harus benar (`Close` > `Close` kemarin berarti naik), karena notebook lama membaliknya.
2. (Header 2) **[Selesai] Return per tahun.** Return tiap tahun kalender = `Close` akhir tahun / `Close` akhir tahun sebelumnya − 1. Tahun 2026 ditandai sebagai tahun berjalan (sampai 15 Maret). Tambahkan return total seluruh periode dan CAGR (disetahunkan dengan 365 hari). Grafik batang return per tahun.
3. (Header 3) **[Selesai] Return per bulan.** Tabel atau heatmap tahun × bulan. Kalau dibahas apakah ada bulan yang cenderung naik atau turun, harus diuji signifikansinya dengan koreksi pengujian berganda (lihat keputusan C).
4. (Header 4) **[Selesai] Distribusi return.** Histogram return harian dibanding distribusi normal dengan rata-rata dan simpangan baku yang sama, QQ plot, skewness, dan kurtosis. Hitung jumlah hari dengan return di atas ±5% dan ±10% dibanding perkiraan distribusi normal, untuk menunjukkan ekor gemuk. Uji normalitas (misalnya Jarque-Bera).
5. (Header 5) **[Selesai] Hari terbaik dan terburuk.** Daftar 10 hari terbaik dan 10 hari terburuk dengan tanggal, return, dan fase pasar (ambang 20%) saat itu. Lihat apakah hari-hari ekstrem itu berdekatan, misalnya berapa hari terbaik yang terjadi dalam 30 hari dari hari terburuk.
6. (Header 5) **[Selesai] Tanpa N hari terbaik.** Return kumulatif seluruh periode kalau hari-hari terbaik dilewatkan (return hari itu dianggap 0), dibanding beli dan tahan. Bandingkan juga tanpa hari terburuk dan tanpa keduanya. Ini eksperimen pikiran, bukan strategi: hari terbaik hanya diketahui setelah terjadi. Biaya transaksi tidak dihitung di sini, karena tidak ada transaksi yang benar-benar terjadi. Strategi sungguhan diuji di bagian 7.
7. (Header 6) **[Selesai] Penutup bagian 2.** Jawaban pertanyaan utama dengan angka dari output, keterbatasan, dan pembaruan tabel status serta temuan di `Konteks.md`.

Keterbatasan yang perlu disebut di bagian ini:
- Return dihitung dari harga dalam USDT di satu bursa, tanpa biaya transaksi.
- Delapan tahun data mencakup sedikit siklus besar, jadi return per tahun tidak bisa dipakai untuk memperkirakan return tahun berikutnya.
- Hari kalender UTC dipakai sebagai batas hari, padahal BTC diperdagangkan terus-menerus. Return harian bisa sedikit berbeda kalau batas harinya diganti.
- Tahun 2026 hanya berisi 74 hari dan 15 Maret 2026 hanya 23 jam.

Keputusan pengguna (20 Desember 2026):
- **A. Jenis return:** simple return untuk return tahunan dan kumulatif, log return untuk distribusi.
- **B. Dasar return 2018:** `Open` 1 Januari 2018 (13.715,65), karena `Close` 31 Desember 2017 tidak ada di data. Berlaku juga untuk return harian hari pertama.
- **C. Return per bulan:** hanya deskriptif, tanpa klaim pola. Januari dan Februari punya 9 sampel (2018–2026), Maret sampai Desember 8 sampel penuh.
- **D. Nilai N:** 5, 10, 20, dan 30, dengan N = 10 sebagai angka utama. Dibandingkan juga tanpa hari terburuk dan tanpa keduanya.

## Rencana pengerjaan bagian 3 (risiko)

Dikerjakan di `btc_fix.ipynb`, di bawah kesimpulan bagian 2, dengan judul `# Bagian 3: Risiko`. Pertanyaannya: sedalam apa drawdown dan berapa lama pulihnya, serta berapa VaR, CVaR, Sharpe, dan Sortino. Bagian ini membahas kerugian dan risiko terhadap imbal hasil. Volatilitas dari waktu ke waktu (apakah BTC makin stabil, apakah volatilitas tinggi datang beruntun) dibahas di bagian 4, jadi di sini simpangan baku hanya dipakai sebagai bahan Sharpe dan Sortino.

Data: `data/processed/btc_1d_from_1h.csv`, kolom `Open` dan `Close` harian (UTC), 1 Januari 2018 sampai 15 Maret 2026 (2.996 hari). Return harian sama dengan bagian 2 (dasar hari pertama `Open` 1 Januari 2018). Tabel fase bagian 1 (`btc_fase_pasar.csv`) boleh dipakai sebagai keterangan. Bagian 3 memuat ulang data dari file supaya tidak bergantung pada variabel bagian sebelumnya.

Pembagian header (disetujui 20 Desember 2026):

| Header | Judul | Langkah |
|---|---|---|
| 1 | Drawdown | 1 dan 2 |
| 2 | Episode Drawdown dan Waktu Pulih | 3 |
| 3 | VaR dan CVaR | 4 dan 5 |
| 4 | Sharpe dan Sortino | 6 dan 7 |
| 5 | Kesimpulan Bagian 3 | 8 |

1. (Header 1) **[Selesai] Kurva drawdown.** Drawdown harian = `Close` hari ini / `Close` tertinggi sampai hari ini − 1. Grafik harga skala log di atas grafik drawdown (underwater chart), dengan judul, label sumbu, dan satuan.
2. (Header 1) **[Selesai] Ringkasan drawdown.** Drawdown maksimum beserta tanggal puncak dan lembahnya, persentase hari yang berada di bawah puncak sebelumnya, persentase hari di bawah −20%, −50%, dan −70%, serta drawdown di akhir data. Tambahkan kenaikan yang dibutuhkan untuk pulih dari drawdown maksimum (misalnya turun 50% butuh naik 100%).
3. (Header 2) **[Selesai] Episode drawdown dan waktu pulih.** Satu episode dimulai dari puncak baru, mencapai titik terdalam, dan berakhir saat `Close` kembali ke puncak itu. Tabel episode terdalam: tanggal puncak, lembah, dan pulih, kedalaman, lama turun (puncak ke lembah), lama pulih (lembah ke pulih), dan total durasi. Episode yang belum pulih di akhir data ditandai. Bandingkan dengan fase bear bagian 1 (drawdown diukur dari puncak tertinggi sepanjang waktu, sedangkan fase bear dari puncak lokal).
4. (Header 3) **[Selesai] VaR dan CVaR historis.** VaR = kerugian harian yang tidak terlampaui pada tingkat keyakinan tertentu (kuantil return). CVaR = rata-rata kerugian pada hari-hari yang lebih buruk dari VaR. Dihitung dari data historis, sesuai catatan bagian 2 bahwa distribusi normal meremehkan hari ekstrem.
5. (Header 3) **[Selesai] Pembanding VaR normal dan backtest sederhana.** VaR dengan anggapan distribusi normal (rata-rata dan simpangan baku yang sama), lalu bandingkan dengan VaR historis. Hitung berapa hari kerugian sebenarnya melampaui VaR, dibanding yang diharapkan (misalnya 5% hari untuk VaR 95%). VaR per tahun kalender boleh ditampilkan untuk melihat perubahannya, tanpa membahas tren volatilitas (itu bagian 4).
6. (Header 4) **[Selesai] Sharpe dan Sortino seluruh periode.** Sharpe = (rata-rata return harian − risk-free harian) / simpangan baku harian × √365. Sortino memakai downside deviation (hanya return di bawah target) sebagai pembagi. Keduanya disetahunkan dengan 365 hari. Tambahkan Calmar (CAGR / drawdown maksimum) sebagai pembanding yang memakai hasil header 1.
7. (Header 4) **[Selesai] Sharpe dan Sortino per tahun kalender.** Tabel per tahun untuk melihat seberapa berubah-ubah angkanya. Tahun 2026 ditandai sebagai tahun berjalan (74 hari) dan tidak dibandingkan langsung dengan tahun penuh.
8. (Header 5) **[Selesai] Penutup bagian 3.** Jawaban pertanyaan utama dengan angka dari output, keterbatasan, catatan untuk bagian 4 dan 7, serta pembaruan tabel status dan temuan di `Konteks.md`.

Keterbatasan yang perlu disebut di bagian ini:
- Drawdown diukur dari `Close` harian. `High` dan `Low` di dalam hari bisa lebih ekstrem.
- Data dimulai 1 Januari 2018, jadi harga sebelum itu tidak terlihat. Drawdown 2018 diukur dari puncak di dalam data (paling awal `Open` 1 Januari 2018). Kalau ada puncak lebih tinggi sebelum 2018, drawdown sebenarnya lebih dalam dari yang terhitung.
- Episode drawdown terakhir belum pulih di akhir data, jadi lama pulihnya belum diketahui.
- Sharpe dan Sortino mengandaikan rata-rata dan simpangan baku cukup mewakili risiko, padahal bagian 2 menunjukkan ekor gemuk. Angkanya juga sangat bergantung pada periode yang dipilih.
- VaR tidak menyatakan seberapa besar kerugian di luar batasnya (itulah alasan CVaR ikut dihitung). VaR dan CVaR historis mengandaikan masa lalu mewakili masa depan.
- Tidak ada aset pembanding di data (misalnya saham atau emas), jadi Sharpe BTC tidak dibandingkan dengan aset lain.
- Harga dalam USDT dari satu bursa, tanpa biaya transaksi.

Keputusan pengguna (20 Desember 2026): keempat usulan A–D di bawah disetujui apa adanya.
- **A. Risk-free rate untuk Sharpe dan Sortino:** usulan 0%, karena USDT sendiri tidak memberi bunga dan data proyek tidak memuat suku bunga. Alternatifnya suku bunga T-bill AS dari sumber luar yang bisa dicek, tetapi itu menambah data baru dan mengubah angka per tahun (bunga 2018–2021 rendah, 2023–2025 tinggi).
- **B. Tingkat keyakinan dan horizon VaR/CVaR:** usulan 95% dan 99% untuk horizon 1 hari, memakai simple return (kerugian yang dirasakan pemegang). Horizon lebih panjang (misalnya 7 atau 30 hari) bisa ditambahkan dengan return bergulir, tetapi sampel yang tidak saling tumpang tindih jadi sedikit.
- **C. Target Sortino:** usulan 0% (hanya hari turun dihitung sebagai risiko). Alternatifnya sama dengan risk-free rate.
- **D. Jumlah episode drawdown di tabel:** usulan 5 episode terdalam, ditambah ringkasan jumlah episode di atas −20% dan −50%.

## Temuan bagian 3 (selesai 22 Desember 2026)

Kesimpulannya untuk pembaca ada di bagian "Kesimpulan Bagian 3" di akhir `btc_fix.ipynb` (empat sel markdown, sel 186–189).


- Drawdown harian = `Close` / puncak berjalan − 1. Puncak berjalan dimulai dari `Open` 1 Januari 2018 (13.715,65), sama dengan dasar return bagian 2, sehingga drawdown hari pertama −2,45%. Dihitung untuk 2.996 hari, dan hanya 82 hari yang `Close`-nya mencapai puncak baru (drawdown 0%).
- Drawdown maksimum −81,18%: dari `Close` 17.069,79 (6 Januari 2018) ke 3.211,72 (15 Desember 2018, sama dengan `Close` terendah bagian 1). Untuk pulih butuh naik +431,48%.
- Hari di bawah puncak 2.914 (97,26%), di bawah −20% 2.177 (72,66%), di bawah −50% 1.114 (37,18%), di bawah −70% 282 (9,41%). Kenaikan untuk pulih dari −20%, −50%, −70%: +25%, +100%, +233,33%.
- Akhir data (15 Maret 2026): drawdown −41,64% dari puncak 6 Oktober 2025 (124.658,54), butuh naik +71,35%.
- Dicek terpisah untuk kalimat di notebook (bukan output sel): puncak 6 Januari 2018 baru terlampaui pada 17 November 2020, dan puncak 8 November 2021 baru terlampaui pada 4 Maret 2024. Drawdown terdalam periode 2022–2023 −76,63% (21 November 2022). Hari di bawah −70% per tahun: 2018 ada 43, 2019 ada 100, 2020 ada 2, 2022 ada 123, 2023 ada 14, tahun lain 0. Angka episode resmi dihitung di header 2.
- Episode drawdown (header 2): rangkaian hari berurutan dengan drawdown < 0. Puncaknya hari terakhir sebelum rangkaian itu (episode pertama: `Open` 1 Januari 2018), dan episode pulih pada hari pertama `Close` ≥ puncak. Durasi dalam hari kalender. Ada 39 episode, 1 belum pulih. Sebanyak 22 selesai dalam 7 hari atau kurang, dan median total durasi 5 hari.
- Lebih dalam dari −10%: 13 episode (median total durasi 53 hari). Lebih dalam dari −20%: 8 episode (174,5 hari). Lebih dalam dari −50%: 3 episode (847 hari). Lima episode terdalam mencakup 2.355 dari 2.914 hari di bawah puncak (80,8%).
- Lima episode terdalam (peringkat, puncak → lembah → pulih, kedalaman, lama turun / pulih / total hari): #1 6 Jan 2018 → 15 Des 2018 → 17 Nov 2020, −81,18%, 343 / 703 / 1.046. #2 8 Nov 2021 → 21 Nov 2022 → 4 Mar 2024, −76,63%, 378 / 469 / 847. #3 13 Apr 2021 → 20 Jul 2021 → 19 Okt 2021, −53,14%, 98 / 91 / 189. #4 6 Okt 2025 → 5 Feb 2026 (lembah sementara) → belum pulih, −49,53%, 122 / 38 / 160 sampai akhir data. #5 21 Jan 2025 → 8 Apr 2025 → 18 Mei 2025, −28,10%, 77 / 40 / 117. Episode #6 (13 Mar 2024, −26,15%, 238 hari) hanya terlihat saat pengecekan, tidak tercetak di notebook.
- Perbandingan dengan fase bear 20%: semua 8 episode yang lebih dalam dari −20% dimulai pada awal fase bear, tetapi hanya 8 dari 22 fase bear dimulai dari puncak tertinggi sepanjang data (6 Jan 2018, 8 Jan 2021, 21 Feb 2021, 13 Apr 2021, 8 Nov 2021, 13 Mar 2024, 21 Jan 2025, 6 Okt 2025). Fase dimasukkan ke episode berdasarkan tanggal mulai. Episode #1 berisi 8 bear dan 8 bull, #2 4 dan 4, #3 3 dan 3, #4 1 bear dan 0 bull, #5 1 dan 1. Fase bear terdalam di dalamnya: #1 −61,75% (24 Jul–15 Des 2018), #2 −60,01% (29 Mar–18 Jun 2022), #3 −47,49% (13 Apr–8 Jun 2021), #4 dan #5 sama dengan kedalaman episode.
- VaR dan CVaR (header 3): simple return harian, horizon 1 hari, ditulis sebagai kerugian positif. Historis: kuantil `Series.quantile` (interpolasi linear), CVaR = rata-rata return ≤ kuantil. Rata-rata simple return +0,116%, simpangan baku 3,434%.
- Historis: VaR 95% 5,29% (52,86 USDT per 1.000), CVaR 95% 7,98% (150 hari di ekor). VaR 99% 9,71%, CVaR 99% 13,01% (30 hari). CVaR 99% tanpa 12 Maret 2020: 12,02%.
- Normal (rata-rata dan simpangan baku sama): VaR 95% 5,53%, CVaR 95% 6,97%, VaR 99% 7,87%, CVaR 99% 9,04%. Backtest in-sample: VaR normal 95% terlampaui 139 hari (4,64%, harapan 149,8, Kupiec p 0,36), VaR normal 99% terlampaui 51 hari (1,70%, harapan 29,96, Kupiec p 0,000446, tetap ditolak dengan Bonferroni 4 uji). Rata-rata rugi saat VaR normal 99% terlampaui 11,29%. VaR historis 150 dan 30 hari (sesuai harapan karena in-sample). Kerugian >10%: 27 hari (normal 4,82), >15%: 4 (0,016), >20%: 1 (6,99 × 10⁻⁶). Backtest out-of-sample (hanya data masa lalu) belum dilakukan.
- Per tahun (tahun penuh): VaR 95% 3,09% (2023) sampai 7,45% (2018), CVaR 95% 4,45% (2023) sampai 10,54% (2018). VaR 99% per tahun hanya dari 4 hari ekor. Hari melampaui VaR 95% seluruh periode: 2018 44 (12,1%), 2019 17, 2020 16, 2021 33 (9,0%), 2022 21, 2023 3 (0,8%), 2024 9, 2025 5 (1,4%), 2026 2 dari 74 hari. Chi-kuadrat 8 tahun penuh: 79,1, df 7, p 2,1 × 10⁻¹⁴ (porsinya berbeda antar tahun). 2026 (74 hari): VaR 95% 4,46%, CVaR 95% 7,58%, rugi terbesar 14,02%. Tren tidak disimpulkan (bagian 4).
- Sharpe dan Sortino (header 4): risk-free 0%, target Sortino 0%, disetahunkan √365. Downside deviation = akar rata-rata kuadrat min(r, 0) atas semua hari. Seluruh periode: rata-rata return harian 0,116% (aritmetika disetahunkan 42,18%), volatility 65,60%, downside deviation 45,51% (rasio 1,441), Sharpe 0,64, Sortino 0,93, CAGR 22,54%, Calmar 0,28 (22,54 / 81,18). Selang 95% Sharpe (galat baku Lo 2002, anggapan iid): −0,04 sampai 1,33, jadi belum pasti berbeda dari 0.
- Per tahun penuh: Sharpe 2018 −1,15, 2019 1,31, 2020 2,25, 2021 0,98, 2022 −1,29, 2023 2,35, 2024 1,76, 2025 0,05 (median 1,14). Sortino −1,70 (2022) sampai 4,12 (2023), searah dengan Sharpe dan nilai mutlaknya selalu lebih besar. 2025: return tahun −6,33% tetapi Sharpe +0,05 (aritmetika +2,12%). Volatility per tahun 41,69% (2025) sampai 83,05% (2018). Galat baku Sharpe per tahun penuh sekitar 1,00 (selang 95% 2023: 0,38 sampai 4,32). 2026 (74 hari): Sharpe −1,18, Sortino −1,60, galat baku 2,22.

Catatan pengerjaan: sel header 2, 3, dan 4 diuji dulu di mini-notebook (sel import, sel pemuatan bagian 3, dan sel baru; header 4 juga memakai sel VaR historis header 3 sebagai prasyarat `return_harian`) dengan kernel `env_general` dan `MKL_THREADING_LAYER=TBB`, lalu output aslinya disalin ke `btc_fix.ipynb`.

- Pertanyaan pengguna soal tabel header 2 (22 Desember 2026) sudah dijawab: kolom "Total durasi median (hari)" adalah median per kelompok, kelompoknya bertumpuk (−10% memuat −20% dan −50%), episode yang belum pulih ikut dihitung sampai akhir data, dan tabel 5 episode terdalam diurutkan menurut tanggal puncak dengan indeks = peringkat kedalaman.
- Kesimpulan bagian 3 menyebut galat baku Sharpe seluruh periode sekitar 0,35. Angka ini diturunkan dari selang 95% di output ((1,327 − (−0,041)) / (2 × 1,96)), tidak dicetak langsung oleh sel.

Tambahan header 3, uji VaR di luar sampel (25 Des 2026, sel 179–180), batas dari 365 hari sebelumnya, 2.631 hari sejak 1 Jan 2019, Holm atas 8 uji:
- Historis 95%: 128 hari (4,87%), Kupiec p Holm 1, setelah melampaui 6,25% lawan 4,80%, beruntun p Holm 1. Historis 99%: 31 hari (1,18%), p Holm 1 dan 1.
- Normal 95%: 108 hari (4,10%), p Holm 0,209. Normal 99%: 42 hari (1,60%), p Holm 0,0374. Beruntun p Holm 1 pada keduanya.
- Historis 95% per tahun 2019–2026: 3,6 / 4,4 / 7,4 / 4,1 / 2,5 / 6,8 / 4,4 / 9,5% (2026 hanya 74 hari). Batasnya bergerak dari 3,04% sampai 7,45%.

## Rencana pengerjaan bagian 4 (volatilitas)

Pertanyaan: apakah BTC makin stabil, dan apakah volatilitas tinggi datang beruntun?

Keputusan pengguna (22 Des 2026):
- Tanpa GARCH, jadi library `arch` tidak dipasang. Persistensi diukur dengan half-life dari AR(1), dan asimetri dengan regresi (header 4). EWMA (λ = 0,94, dihitung manual) boleh dipakai sebagai ukuran yang bereaksi cepat.
- Jendela rolling hanya 30 dan 90 hari.
- Volatilitas per jam dan akhir pekan dibandingkan hari kerja tidak dibahas di sini, tetapi di bagian 6.

Header:
1. **Cara mengukur volatilitas**: rolling volatility log return harian 30 dan 90 hari (×√365), ditumpuk dengan harga skala log. EWMA λ = 0,94. Realized volatility harian dari `1h` (jumlah kuadrat log return per jam, hanya antar candle berurutan, UTC), dibandingkan dengan ukuran harian. Keterbatasan: candle bervolume nol dan hari dengan candle kurang dari 24.
2. **Apakah BTC makin stabil?**: volatility per tahun dan realized volatility per bulan. Uji tren log volatilitas bulanan terhadap waktu dengan galat baku Newey-West. Brown-Forsythe antar tahun. 2026 ditampilkan tetapi tidak ikut uji. Volatilitas fase bull dan bear hanya deskriptif.
3. **Volatility clustering**: ACF r, |r|, r². Ljung-Box pada r², ARCH-LM (`het_arch`). Peluang hari 5% |return| terbesar diikuti hari serupa dibandingkan 5% tanpa syarat. Permutation test untuk isyarat bagian 2 (4 dari 10 hari terbaik dalam 30 hari dari hari terburuk). Half-life dari AR(1) pada log realized volatility.
4. **Asimetri (leverage effect)**: regresi realized volatility besok terhadap return hari ini yang dipisah menjadi bagian positif dan negatif.
5. **Kesimpulan bagian 4**.

Judul header di notebook: `## Mengukur Volatilitas`, `## Apakah BTC Makin Stabil?`, `## Volatility Clustering`, `## Asimetri Volatilitas`.

## Temuan bagian 4 (selesai 25 Desember 2026)

Kesimpulannya untuk pembaca ada di bagian "Kesimpulan Bagian 4" di `btc_fix.ipynb` (lima sel markdown, sel 224–228).

Header 1 (selesai 22 Des 2026):
- Volatilitas dari log return, jadi volatility seluruh periode 66,47% (bagian 3 memakai simple return: 65,60%). Ini disebut di pembuka bagian 4.
- Ringkasan 31 Mar 2018 – 15 Mar 2026 (2.907 hari, sejak rolling 90 tersedia): median rolling 30 55,24%, rolling 90 57,37%, EWMA 55,99%. Rolling 30 terendah 16,76% (13 Agu 2023), tertinggi 211,78% (6 Apr 2020). Rolling 90 tertinggi 135,06% (2 Jun 2020), terendah 27,68% (21 Sep 2025). Akhir data 49,12% sampai 57,24%.
- Rolling 90 di atas 66,47%: 0% hari pada 2023, 2024, 2025, 2026. Pada 2018–2022: 43,1%, 51,2%, 29,5%, 92,3%, 46,0%. Hanya isyarat, belum diuji.
- 12 Mar 2020: log return −50,26%. Rolling 30 turun dari 210,19% ke 109,24% pada 11 Apr 2020 (efek jendela, log return hari itu +0,26%). EWMA 131,87% → 127,86%.
- Realized dari `1h`: 2.967 hari punya 24 return per jam (jumlahnya sama persis dengan log return harian). Seluruh periode 67,98%. Korelasi rolling 30 realized dan close-to-close 0,942, rasio median 1,006 (p10 0,870, p90 1,210, 73,4% hari antara 0,9 dan 1,2). Korelasi per hari |r| dan akar RV 0,652. Realized 30 tertinggi 199,73% (6 Feb 2018).
- Rasio tertinggi 1,929 (12 Nov 2018) dari 15 Okt 2018: BTC/USDT naik 6.392,49 → 7.410,03 dalam dua jam (`High` 7.680) lalu turun ke 6.860,25, menyumbang 82,7% realized variance jendelanya. Disebut sebagai kemungkinan gejolak USDT, penyebab tidak dipastikan. Bukan masalah data (candle asli), jadi tidak dibuang.
- Untuk header 2 dan 3: volatilitas bulanan dan half-life memakai realized volatility, uji clustering memakai log return harian.

Header 2 (selesai 24 Des 2026):
- Per tahun (close-to-close / realized): 2018 84,03 / 96,48; 2019 68,16 / 66,04; 2020 80,95 / 75,18; 2021 80,93 / 86,05; 2022 64,41 / 63,78; 2023 43,57 / 42,52; 2024 52,68 / 52,60; 2025 41,67 / 44,45; 2026 (74 hari) 62,26 / 52,94. Gabungan 2018–2022 76,21% / 78,48%, 2023–2025 46,25% / 46,73% (−39,3% / −40,4%).
- Tren log realized volatility bulanan 2018–2025 (96 bulan, Newey-West lag 3 dari aturan 4(T/100)^(2/9)): −8,27% per tahun, CI 95% −11,95% sampai −4,44%, p 3,53 × 10⁻⁵, R² 0,259. Garis tren 80,48% (Jan 2018) → 40,62% (Des 2025). Tetap sama dengan lag 6 dan 12, close-to-close bulanan (−8,34%), dan tanpa 2018 (−7,38%, p 0,0018). Autokorelasi residual lag 1 0,44. OLS biasa p 1,22 × 10⁻⁷.
- Bulan tertinggi Mar 2020 (179,86%), terendah Des 2022 (26,20%). Bulan di atas 60%: 37 dari 60 (2018–2022), 4 dari 36 (2023–2025). 2026: Jan 37,89%, Feb 65,23%, Mar 54,00% (15 hari), garis tren sekitar 40%.
- Brown-Forsythe 8 tahun penuh: statistik 20,29, p 9,19 × 10⁻²⁷. Tahun berurutan (Holm): 6 dari 7 berbeda nyata, 4 turun dan 2 naik (2020 → 2021 dan 2023 → 2024). 2019 → 2020 tidak berbeda (p Holm 0,742). Arah memakai rata-rata |r − median|, karena simpangan baku 2020 dinaikkan 12 Maret 2020 (2020 → 2021: simpangan baku 80,95 → 80,93, sebaran 2,419 → 3,142% per hari).
- Revisi 25 Des 2026 (sel 206): satu patahan tingkat mulai Okt 2022 (−36,0%) R² 0,313, BIC 70,4 (patahan dihitung sebagai parameter), tren linear R² 0,259, BIC 73,1. Tren di dalam 2018–2022 −5,25% per tahun (p 0,25), di dalam 2023–2025 −1,25% (p 0,85).
- Kesimpulan: volatilitas lebih rendah sejak sekitar akhir 2022, tetapi belum terbukti turun bertahap. Angka −8,27% per tahun adalah kemiringan garis tren, bukan penurunan tiap tahun. p-value Brown-Forsythe terlalu kecil kalau ada clustering (disebut di keterbatasan, dikaitkan ke header 3).
- Fase (deskriptif, 21 bull dan 21 bear lengkap): realized gabungan bear 78,78%, bull 61,47% (tanpa 12 Mar 2020 bear 77,08%). Median per fase bear 69,08%, bull 64,60%. 12 dari 20 bear lebih bergejolak daripada bull sebelumnya. 3 fase ≤ 10 hari median 143,38%. Tertinggi bear 6 Jan–5 Feb 2018 (190,39%). 11 fase sejak 2023 semuanya ≤ 64,82%. Bear sementara sejak 6 Okt 2025: 47,07%.

Header 3 (selesai 24 Des 2026):
- ACF (selang 95% ±0,036, 2.996 hari): r lag 1 −0,067, 2 dari 30 lag di luar selang, Ljung-Box Q(10) p 2,31 × 10⁻³. |r| lag 1 +0,164, lag 30 +0,050, 30 dari 30 di luar selang, Q(10) 488,6, p 1,23 × 10⁻⁹⁸. r² lag 1 +0,091, 5 dari 30 (didominasi 12 Mar 2020). r² ekor dipangkas 0,5%: lag 1 +0,140, 30 dari 30, p 4,31 × 10⁻⁸⁰. ARCH-LM 10 lag: 54,36, p 4,16 × 10⁻⁸ (Holm atas 5 uji, semua tetap nyata).
- Hari ekstrem (|log return| ≥ 7,31%, 150 hari, tanpa syarat 5,01%): besok ekstrem 12,00% (2,40 kali, p Holm 2,75 × 10⁻³). Lag 2 9,33% (Holm 0,0566, tidak nyata), lag 3 11,33%, lag 5 13,33%, lag 10 5,33% (Holm 0,479), lag 30 7,33%. Dalam 5 hari berikutnya 43,3% lawan 20,2%. Per tahun: 2018 38, 2019 20, 2020 19, 2021 31, 2022 21, 2023 5, 2024 10, 2025 4, 2026 2.
- Revisi 25 Des 2026 (sel 215): klaim lama "pengaruh hilang dalam sekitar 10 hari" salah, karena hanya bersandar pada satu lag. Rata-rata peluang per kelompok lag, dibandingkan pengacakan di dalam tahun yang sama (5.000 kali, p Holm): lag 1–10 10,33% lawan 6,58% (0,0008), 11–20 8,27% lawan 6,56% (0,0052), 21–30 8,40% lawan 6,50% (0,0024), 31–60 6,42% lawan 6,43% (0,515).
- Permutation test isyarat bagian 2 (100.000 kali, seed 42): 4 dari 10, rata-rata acak 1,83, p 0,0935. Tidak nyata, jadi isyarat bagian 2 tidak terbukti.
- Half-life AR(1) log realized variance (HAC): harian φ 0,608, 1,4 hari (1,2–1,6); mingguan (blok 7 hari, 428) φ 0,627, 10,4 hari (7,7–14,7); bulanan (98, tanpa Mar 2026) φ 0,553, 35,6 hari (22,4–63,1). ACF log RV lag 7 0,543, lag 30 0,246, lag 90 0,125, lag 180 0,030 (AR(1) harian memperkirakan 0,031 di lag 7). ACF turun di bawah separuh lag 1 setelah 16 hari. Tambahan di luar rencana: AR(1) mingguan dan bulanan, karena AR(1) harian meremehkan persistensi.
- Pola mingguan: ACF log RV di kelipatan 7 hari rata-rata 0,336, lag lain 0,231 (lag 6/7/8: 0,474/0,543/0,435).

Header 4 (selesai 24 Des 2026):
- Deskriptif, median realized vol besok menurut log return hari ini: gerak < 1% 37,60% (turun) / 36,81% (naik); 1–3% 48,02 / 43,84; 3–5% 58,76 / 52,80; 5–10% 81,07 / 70,08; > 10% 141,59 (35 hari) / 110,06 (26 hari). Rasio turun/naik 1,02; 1,10; 1,11; 1,16; 1,29.
- Regresi log RV besok terhadap kenaikan dan penurunan hari ini (poin %), HAC, 2.966 hari (30 Jan 2018 – 14 Mar 2026). Model utama C (kontrol log RV hari ini, rata-rata log RV 7 dan 30 hari): naik +6,40%, turun +9,29% per poin %, rasio 1,43, p beda 0,0052, R² 0,463. Tanpa 12 Mar 2020: rasio 1,46, p 0,0033. 2018–2022: 1,37, p 0,046. 2023–2026: 1,70, p 0,0074. Selisih antar periode tidak nyata (p 0,126, revisi 25 Des 2026, sel 222), jadi jangan ditulis "makin kuat".
- Model A tanpa kontrol (sesuai rencana awal): rasio 1,10, p 0,232, R² 0,181. Tanpa 12 Mar 2020 p 4,71 × 10⁻⁴. Model B (+ log RV hari ini): rasio 1,49, p 0,031. Model C dipilih sebagai utama karena header 3 menunjukkan persistensi panjang (tambahan di luar rencana).

Catatan pengerjaan: sel header 1–4 (sel 190–223, execution count 73–86) diuji dulu di mini-notebook lalu disisipkan dengan outputnya. Header 2 dan 3 memakai variabel header 1 (`log_return`, `rv_harian`, `tgl_id`, `BULAN`, `HARI_SETAHUN`), header 3 juga `tahun` (sel 204), serta `bulan` dan `sm` (sel 206). Kesimpulan menambah sel "Pilihan ukuran volatilitas" (temuan header 1) di luar format empat sel bagian 3.

## Rencana pengerjaan bagian 5 (volume dan taker)

Status: disetujui pengguna (25 Des 2026), termasuk usulan A–C di bawah.

Pertanyaan: apakah tekanan beli taker mendahului pergerakan harga, atau hanya bersamaan?

Data: `btc_1h_clean.csv` dan `btc_1d_from_1h.csv` (UTC). Log return seperti bagian 4. Return per jam hanya antar candle berurutan. Tidak perlu library baru.

Ukuran utama: imbalance taker = (volume beli taker − volume jual taker) / volume = 2 × porsi beli taker − 1. Nol berarti seimbang, positif berarti pembeli lebih agresif.

Header:
1. **Volume dari waktu ke waktu** (`## Volume dari Waktu ke Waktu`): volume per tahun dan per bulan dalam BTC dan USDT, jumlah transaksi, dan rata-rata nilai per transaksi. Periode promo tanpa biaya ditandai di grafik. Lalu hubungan volume dengan |return| pada hari yang sama, memakai volume relatif terhadap median 30 hari sebelumnya supaya perubahan tingkat volume tidak ikut terukur.
2. **Tekanan beli taker** (`## Tekanan Beli Taker`): sebaran imbalance per jam dan harian, perubahannya per tahun, dan autokorelasinya. Lalu hubungan pada periode yang sama: return menurut kelompok imbalance (10 kelompok sama besar), korelasi, dan R².
3. **Mendahului atau bersamaan?** (`## Mendahului atau Bersamaan?`): korelasi silang imbalance dan return pada lag −24 sampai +24 jam dan −7 sampai +7 hari (deskriptif). Uji utama hanya empat, dengan koreksi Holm: imbalance → return berikutnya dan return → imbalance berikutnya, masing-masing per jam dan harian. Galat baku Newey-West (lag 24 untuk per jam, 8 untuk harian).
4. **Seberapa kuat hasilnya?** (`## Seberapa Kuat Hasilnya?`): uji header 3 diulang untuk 2018–2022 dan 2023–2026, tanpa periode promo, tanpa 12 Maret 2020, dan dengan imbalance yang dibakukan terhadap 90 hari sebelumnya. Ditambah R² out-of-sample (expanding window, prediksi hanya dari data masa lalu) dibandingkan rata-rata historis.
5. **Kesimpulan bagian 5**.

Keputusan pengguna (25 Des 2026, usulan A–C disetujui semua):
- **A. Periode promo tanpa biaya** tetap dipakai di uji utama dan dibuang hanya di header 4.
- **B. Uji utama mengontrol return periode yang sama**, karena imbalance dan return bergerak bersamaan. Hasil tanpa kontrol selalu ditampilkan di sampingnya, karena pilihan ini kemungkinan memengaruhi jawaban untuk data harian.
- **C. Tidak ada backtest di bagian 5**, cukup R² out-of-sample. Kalau sinyalnya bertahan, catat sebagai calon untuk bagian 7.

Pemeriksaan awal (25 Des 2026, di luar notebook, belum untuk dikutip):
- Kolom taker bersih: tidak ada nilai kosong, negatif, atau melebihi volume, dan harga rata-rata (USDT / BTC) selalu di dalam `Low`–`High`. Hanya 3 candle `1h` bervolume nol, dan imbalance-nya NaN.
- **Masalah data baru: promo tanpa biaya Binance menggelembungkan volume.** Berlaku untuk BTC/USDT dari 8 Juli 2022 14:00 sampai 22 Maret 2023 00:00 UTC (tanggal akhir dari CoinDesk dan cryptonews.net). Volume 7 → 8 Juli 2022: 85.015 → 403.082 BTC. 21 → 24 Maret 2023: 420.930 → 86.242 BTC. Periode ini hanya sekitar 9% dari seluruh hari, tetapi memuat 35% volume BTC. Imbalance-nya jauh lebih sempit (simpangan baku 0,0084 lawan 0,0526). Datanya asli, jadi tidak diubah.
- Bersamaan: korelasi imbalance dan return 0,337 (per jam) dan 0,393 (harian).
- Mendahului: per jam tidak nyata (t 1,44 dengan kontrol). Harian korelasinya hanya 0,022, tetapi dengan kontrol return hari itu +20 bps per 1 simpangan baku (p 0,0072 sebelum koreksi, R² 0,7%), dan tetap ada tanpa promo.
- Karena angka ini sudah terlihat sebelum uji ditetapkan, sebutkan di keterbatasan bahwa p-value-nya tidak sepenuhnya bebas dari pengintipan data.

Keterbatasan yang perlu disebut: taker hanya dari pasar spot BTC/USDT di Binance (tanpa futures dan bursa lain), dan keterkaitan bukan sebab-akibat.

Catatan dari bagian sebelumnya yang dipakai di bagian 5:
- Volume 15 Maret 2026 sedikit lebih kecil dari sebenarnya karena jam 23:00 tidak ada di data.
- Bagian 4: volatilitas mengelompok dan persisten (half-life 10,4 sampai 35,6 hari), jadi uji lead-lag taker terhadap return perlu galat baku yang tahan autokorelasi dan heteroskedastisitas (misalnya Newey-West).

## Temuan bagian 5 (selesai 25 Desember 2026)

Kesimpulannya untuk pembaca ada di bagian "Kesimpulan Bagian 5" di `btc_fix.ipynb` (sel 255–258).

Header 1 (selesai 25 Des 2026):
- Hari promo = 8 Jul 2022 – 21 Mar 2023 (257 hari, 8,6%), memuat 35,1% volume BTC dan 25,3% volume USDT. Hari pertama hanya sebagian (mulai 14:00).
- Rata-rata per hari, ribu BTC / juta USDT: 2018 36,5 / 262; 2019 42,0 / 333; 2020 70,3 / 783; 2021 69,9 / 3.163; 2022 146,4 / 3.286 (tanpa promo 58,8 / 1.965); 2023 100,3 / 2.521 (tanpa promo 40,1 / 1.229); 2024 35,3 / 2.322; 2025 21,1 / 2.102; 2026 (74 hari) 23,1 / 1.735.
- Transaksi (ribu per hari) 239 (2018), 1.838 (2021), 3.736 (2025), 5.208 (2026). Nilai per transaksi 1.096, 1.721, 563, 333 USDT.
- Bulanan: volume BTC tertinggi Sep 2022 (328,0 ribu per hari), di luar bulan promo Mar 2020 (122,3), terendah Sep 2025 (12,5). USDT terendah Mar 2019 (99,7 juta).
- Median 30 hari sebelum → sesudah: awal promo volume 84.071 → 173.204 BTC (2,06 kali), transaksi 3,46 kali. Akhir promo 371.653 → 62.027 BTC (0,17 kali), transaksi 0,13 kali.
- Volume relatif (hari ini / median 30 hari sebelumnya, 2.966 hari) lawan |log return| hari yang sama: median per kelompok 0,60 / 1,12 / 1,41 / 2,01 / 3,47%. Volume dua kali lipat +1,70 poin % (95% 1,47–1,93, Newey-West, p 2,32 × 10⁻⁴⁸, R² 0,230). Tanpa promo dan 30 hari sesudahnya +1,80, tanpa 12 Mar 2020 +1,64. Spearman dengan |r| 0,477 (volume mentah 0,387), dengan r −0,010. Hari naik di kelompok tertinggi 50,1%.

Header 2 (selesai 25 Des 2026):
- Imbalance per jam (71.778 jam): rata-rata −0,008, simpangan baku 0,118, persentil 5 dan 95 −0,202 dan +0,186, positif 46,7%. Harian (2.996): −0,008, 0,050, −0,086 dan +0,078, positif 40,1%.
- Rata-rata harian per tahun (simpangan baku): 2018 +0,031 (0,062); 2019 +0,029 (0,050); 2020 −0,024 (0,041); 2021 −0,014 (0,028); 2022 −0,009 (0,024); 2023 −0,023 (0,034); 2024 −0,010 (0,039); 2025 −0,038 (0,060); 2026 −0,025 (0,068). Simpangan baku hari promo 0,0084, hari lain 0,0526 (rasio 0,16).
- ACF lag 1 per jam +0,242, harian +0,412, semua lag di luar selang 95% (48 jam, 30 hari). Dikurangi rata-rata 90 hari sebelumnya: per jam +0,186, harian +0,201. Harian lag 30: +0,306 → +0,080.
- Periode yang sama, korelasi / Spearman / R²: per jam 0,337 / 0,453 / 0,114 (71.750 jam), harian 0,393 / 0,487 / 0,155. Efek 1 simpangan baku +0,245 dan +1,368 poin %. Harian p 4,88 × 10⁻⁵¹. Hari naik per kelompok: 17,3% (terendah) sampai 79,0% (tertinggi). Jam naik 18,7% sampai 77,8%.
- Selama promo hubungannya lebih erat, bukan lebih lemah: harian 0,593 (lain 0,399), per jam 0,519 (lain 0,338).

Header 3 (selesai 25 Des 2026):
- Korelasi silang: lag 0 0,337 (per jam) dan 0,393 (harian). Lag lain paling besar 0,048 (return mendahului imbalance satu jam). Di luar selang 95%: per jam 6 dari 24 (return lebih dulu) dan 4 dari 24 (imbalance lebih dulu), harian 0 dari 14.
- Uji utama (dengan kontrol, efek dalam simpangan baku, p Holm): per jam imbalance → return +0,005 (0,151), return → imbalance −0,038 (1,47 × 10⁻²²). Harian imbalance → return +0,057, atau +0,200 poin % (p 0,0083, Holm 0,0167, tambahan R² 0,278%), return → imbalance −0,184 (4,93 × 10⁻¹⁷, tambahan R² 2,866%).
- Tanpa kontrol: per jam −0,005 (Holm 0,413) dan +0,048 (1,19 × 10⁻⁵⁵), harian +0,022 (0,497) dan +0,006 (0,704). Tanda return → imbalance per jam berbalik antara kedua model.
- Pada model harian utama, return hari ini berefek −0,090 terhadap return besok (p 1,91 × 10⁻³).
- Kesimpulan sementara: terutama bersamaan. Hanya sinyal harian imbalance → return yang perlu diuji ketahanannya di header 4.

Header 4 (selesai 25 Des 2026):
- Harian imbalance → return, efek (p Holm): semua +0,057 (0,017); 2018–2022 +0,059 (0,046); 2023–2026 +0,087 (0,022); tanpa promo +0,064 (0,0099); tanpa 12 Mar 2020 +0,056 (0,024); dibakukan 90 hari +0,074 (0,0038); dibakukan tanpa promo dan 90 hari sesudahnya +0,087 (0,0018). Tambahan R² 0,27–0,58%.
- Per jam imbalance → return hanya nyata pada 2018–2022 (+0,011, 0,025), pada 2023–2026 −0,008 (0,195).
- Harian return → imbalance: 2018–2022 −0,227, 2023–2026 −0,071 (Holm 0,081). Per jam sekitar −0,04 di kedua periode, dan −0,013 kalau dibakukan.
- Ramalan di luar sampel (expanding, mulai 1 Jan 2020 ditetapkan di awal, 2.265 hari): harian imbalance + return lawan rata-rata historis +0,184% (Clark-West p 0,079), hanya return +0,393% (0,037), hanya imbalance −0,299%, imbalance + return lawan hanya return −0,210% (0,309). Per jam imbalance + return lawan hanya return −0,015% (0,482). Angka harian cocok dengan hitungan terpisah.
- Sumbangan imbalance kalau penilaian mulai 2021 / 2022 / 2023 / 2024 / 2025: +0,308 / +0,353 / +0,162 / +0,678 / +0,813% (p 0,009 / 0,011 / 0,038 / 0,005 / 0,024). Tanggal ini dicoba setelah hasil pertama terlihat.
- Keputusan C: uji yang ditetapkan di awal tidak lolos, jadi imbalance tidak otomatis jadi calon strategi bagian 7. Tanyakan ke pengguna saat merencanakan bagian 7.

Catatan pengerjaan: Header 1 ada di sel 229–237 (execution count 164–166) header 2 di sel 238–244 (167–169), header 3 di sel 245–249 (170–171), header 4 di sel 250–254 (172–173), dan kesimpulan di sel 255–258 (markdown saja). Sel kode diuji di mini-notebook lalu disisipkan dengan outputnya. Setelah itu notebook (257 sel) lolos Run All pada salinan di luar proyek (25 Des 2026). Teks keterangan tabel di sel 232 diganti saat peninjauan (25 Des 2026), tanpa mengubah angka.

Variabel yang bisa dipakai header lain di bagian 5: `data_harian`, `data_jam`, `imb_harian`, `imb_jam`, `imb_jam_penuh` (jam yang hilang = NaN), `log_return`, `log_return_jam`, `promo`, `promo_jam`, `r_jam_penuh`, `deret`, `LAG_UJI`, `uji_mendahului()`, `uji_utama`, `PROMO_AWAL`, `PROMO_AKHIR`, `tahun`, `tgl_id`, `sm`.

## Rencana pengerjaan bagian 6 (pola waktu)

Status: disetujui pengguna (25 Des 2026), termasuk usulan A–C di bawah.

Pertanyaan: jam dan hari apa yang paling aktif, dan apakah polanya signifikan?

Data: `btc_1h_clean.csv` untuk pola jam dan hari, `btc_15m_clean.csv` untuk header 3. Semua waktu UTC. Return hanya antar candle berurutan. Tidak perlu library baru.

Tiga ukuran, dipakai untuk jam dan untuk hari:
- **Volume relatif**: porsi volume jam itu dari total hari yang sama, dan volume hari itu dibagi rata-rata minggu yang sama (Senin–Minggu). Tingkat volume tiap tahun dan promo Binance jadi tidak mendominasi.
- **Gerak relatif**: |log return| jam itu dibagi rata-rata hari yang sama, dan akar realized variance hari itu dibagi rata-rata minggu yang sama.
- **Arah**: log return biasa dalam bps, tidak dibuat relatif.

Header:
1. **Pola jam** (`## Pola Jam`): profil 24 jam untuk ketiga ukuran dengan selang 95%, jam tersibuk dan tersepi, lalu ujinya.
2. **Pola hari** (`## Pola Hari dalam Minggu`): hal yang sama untuk Senin sampai Minggu, ditambah akhir pekan dibandingkan hari kerja. Menjawab isyarat bagian 4 (ACF lebih tinggi di kelipatan 7 hari).
3. **Kaitan dengan jam pasar AS** (`## Apakah Mengikuti Jam Pasar AS?`): heatmap hari × jam, lalu profil 15 menit saat waktu musim panas dan musim dingin New York. Bursa saham AS buka 09:30 waktu New York, yaitu 13:30 UTC (musim panas) atau 14:30 UTC (musim dingin). Kalau aktivitas mengikuti pasar AS, puncaknya bergeser satu jam di UTC. Diuji pada gerak relatif candle 13:30 dan 14:30 di hari kerja (dua uji, Holm), dengan akhir pekan sebagai pembanding yang seharusnya tidak bergeser.
4. **Seberapa kuat hasilnya?** (`## Seberapa Kuat Polanya?`): uji utama diulang untuk 2018–2022 dan 2023–2026, tanpa hari promo, dan tanpa 12 Maret 2020. Untuk arah: jam dan hari dengan return rata-rata tertinggi pada 2018–2022 dicek pada 2023–2026, lalu besarnya dibandingkan dengan biaya transaksi 0,1% per sisi.
5. **Kesimpulan bagian 6**.

Cara uji (ditetapkan sebelum melihat hasil):
- Uji utama hanya enam: 2 pola (jam, hari) × 3 ukuran, dengan hipotesis nol "rata-rata semua jam (atau hari) sama". Koreksi Holm atas enam uji.
- Uji Wald dari regresi dengan variabel dummy, galat baku dikelompokkan per minggu, karena jam dan hari yang berdekatan tidak saling bebas (bagian 4).
- Jam atau hari tertentu dibandingkan dengan rata-rata semua jam atau hari hanya kalau uji utamanya nyata, dengan Holm di dalam tiap kelompok (24 jam atau 7 hari).

Keputusan pengguna (25 Des 2026, usulan A–C disetujui semua):
- **A. Header 3 (jam pasar AS) ikut dikerjakan.** Ini tambahan di luar pertanyaan utama, tetapi bisa memberi petunjuk mengapa ada jam yang ramai, dan memanfaatkan data `15m`.
- **B. Pola bulan kalender tidak diuji**, sesuai keputusan bagian 2: setiap bulan hanya punya 8 atau 9 tahun.
- **C. Tidak ada backtest di bagian 6**, hanya perbandingan besar pola return dengan biaya transaksi. Kalau polanya bertahan di header 4, tanyakan ke pengguna saat merencanakan bagian 7.

Pemeriksaan awal (25 Des 2026, di luar notebook, hanya struktur data; pola jam dan hari sengaja tidak dilihat):
- `1h`: 2.967 dari 2.996 hari punya 24 candle, 2.966 hari punya 24 return, dan 403 dari 428 minggu lengkap. Setiap hari dalam minggu punya 420–426 hari lengkap. `15m`: 2.964 hari lengkap.
- **Candle yang hilang tidak merata antar jam.** Dari 122 jam yang hilang, 74 ada di pukul 02:00–07:00 UTC (paling banyak pukul 02:00, 16 jam). Hampir semua pada 2018–2021, hanya satu pada 2023. Dampaknya kecil karena setiap jam tetap punya 2.980–2.995 candle, dan ukuran relatif hanya memakai hari atau minggu lengkap.

Keterbatasan yang perlu disebut: batas hari UTC, satu bursa, candle bervolume nol dan candle berdurasi tidak penuh, hari libur bursa AS tidak dipisahkan, dan keterkaitan bukan sebab-akibat.

Catatan dari bagian sebelumnya yang dipakai di bagian 6:
- Candle bervolume nol dan candle berdurasi tidak penuh (13 di `15m`, 12 di `1h`, 20 di `4h`, 2018–2023) disebut sebagai keterbatasan.
- Return bulan kalender di bagian 2 sengaja hanya deskriptif. Setiap bulan kalender punya tahun naik dan tahun turun.
- Isyarat dari bagian 4 header 3: ACF log realized variance harian lebih tinggi di kelipatan 7 hari (rata-rata 0,336 lawan 0,231), jadi volatilitas kemungkinan berbeda menurut hari dalam minggu. Uji di bagian 6, dengan memperhitungkan clustering karena hari-hari tidak saling bebas.
- Bagian 5: promo tanpa biaya Binance (8 Jul 2022 14:00 sampai 22 Mar 2023 00:00 UTC) menggelembungkan volume. Hari promo (8 Jul 2022 – 21 Mar 2023) hanya 8,6% hari tetapi memuat 35,1% volume BTC. Bandingkan volume per jam dan per hari secara relatif atau tanpa hari promo.

## Temuan bagian 6 (selesai 25 Desember 2026)

Kesimpulannya untuk pembaca ada di bagian "Kesimpulan Bagian 6" di `btc_fix.ipynb` (sel 283–286).

Header 1 (selesai 25 Des 2026, jam mulai candle dalam UTC):
- Data: 2.967 hari lengkap (volume), 2.966 (gerak), 71.753 return per jam. Ukuran relatif = nilai jam dibagi rata-rata 24 jam hari yang sama.
- Volume relatif tertinggi 14:00 (1,48), 15:00 (1,43), 16:00 (1,34), 13:00 (1,29), terendah 05:00 (0,77). Gerak relatif tertinggi 14:00 (1,32), 15:00 (1,28), terendah 04:00 dan 05:00 (0,80). Puncak kecil gerak di 00:00 (1,17, volume 1,02).
- Rata-rata log return −2,66 bps (03:00) sampai +3,85 bps (21:00), 22:00 +3,59. Jam naik 48,9% sampai 54,5%.
- Uji sama rata (Wald bentuk F, galat baku per minggu): volume F 110,26, p 1,52 × 10⁻¹⁶³, R² 0,107. Gerak F 45,70, p 6,72 × 10⁻¹⁰⁰, R² 0,020. Return F 2,46, p 2,29 × 10⁻⁴ (dikali enam 0,0014), R² 0,0006.
- Jam yang berbeda dari rata-rata (Holm 24 jam): volume 20 (di atas: 12–17), gerak 15 (di atas: 00, 13–17), return 0 (paling dekat 22:00, p Holm 0,105).
- Cek terpisah di luar notebook: rotasi acak urutan jam per hari (5.000 kali) untuk return p 0,0014, jam paling menonjol p 0,092. Tanpa 12–13 Mar 2020 uji gabungan tetap nyata (p 0,0016).
- Untuk header 4: calon jam dengan return tertinggi harus dipilih dari 2018–2022 saja, bukan dari profil seluruh periode ini.

Header 2 (selesai 25 Des 2026, hari UTC):
- Data: 403 minggu lengkap (volume dan gerak), 2.996 hari (return). Ukuran relatif = nilai hari dibagi rata-rata 7 hari minggu yang sama.
- Senin sampai Minggu: volume 1,12 / 1,12 / 1,13 / 1,11 / 1,11 / 0,67 / 0,73. Gerak 1,12 / 1,08 / 1,11 / 1,08 / 1,07 / 0,70 / 0,83. Rata-rata log return +24,0 / −6,4 / +32,1 / −40,9 / +20,5 / +11,7 / −2,0 bps. Hari naik 44,6% (Kamis) sampai 54,4% (Sabtu).
- Holm lengkap atas enam uji utama: jam volume 9,12 × 10⁻¹⁶³, jam gerak 3,36 × 10⁻⁹⁹, jam return 4,58 × 10⁻⁴, hari volume 1,88 × 10⁻⁹⁰ (F 130,31, R² 0,288), hari gerak 3,29 × 10⁻⁵⁵ (F 64,19, R² 0,148), hari return 0,167 (F 1,53, R² 0,0043). Lima dari enam nyata.
- Volume dan gerak: ketujuh hari berbeda dari rata-rata (Senin–Jumat di atas, Sabtu–Minggu di bawah).
- Akhir pekan lawan hari kerja: volume 0,70 lawan 1,12 (selisih −0,41, 95% −0,45 sampai −0,38), gerak 0,77 lawan 1,09 (−0,33, −0,36 sampai −0,29), return +4,8 lawan +5,9 bps (−1,0, −22,6 sampai +20,5).
- Isyarat bagian 4 terjawab: ACF log RV kelipatan 7 hari lawan lag lain 0,336 / 0,231, menjadi 0,276 / 0,266 setelah rata-rata tiap hari dikurangi.
- Cek terpisah di luar notebook: rotasi acak hari per minggu (5.000 kali) untuk return p 0,171.
- Untuk header 4: 12 Maret 2020 jatuh pada hari Kamis, jadi ikut menurunkan rata-rata return Kamis.

Header 3 (selesai 25 Des 2026):
- Heatmap (403 minggu, 1 = rata-rata 168 jam minggu yang sama): tertinggi Selasa 14:00 UTC (volume 1,90, gerak 1,77). Terendah volume Minggu 05:00 (0,55), gerak Sabtu 03:00 (0,58). Tertinggi di akhir pekan: volume Minggu 16:00 (0,97), gerak Minggu 22:00 (1,24).
- Uji pergeseran, gerak relatif candle 15 menit di hari kerja (1.353 hari musim panas, 762 musim dingin New York): 13:30 UTC 1,51 lawan 1,24 (+0,27, 95% +0,14 sampai +0,40, p Holm 1,56 × 10⁻⁴), 14:30 UTC 1,36 lawan 1,61 (−0,26, −0,39 sampai −0,12, p Holm 1,84 × 10⁻⁴).
- Akhir pekan (pembanding): −0,05 dan +0,03, p Holm 0,852.
- Puncak (UTC): musim panas 14:00 (1,52), 13:30 (1,51), 13:45 (1,43). Musim dingin 14:30 (1,61), 15:00 (1,51), 15:15 (1,50).
- Tambahan deskriptif di luar rencana: 143 hari kerja saat New York musim panas tetapi London belum, 13:30 1,60 dan 14:30 1,29. Lebih cocok dengan AS daripada Eropa.
- Cek terpisah di luar notebook: acak label musim per minggu (4.000 kali) p 0,0002 dan 0,0010. Median gerak menunjukkan arah yang sama.
- Kesimpulan sementara: aktivitas mengikuti jam New York, tetapi penyebabnya tidak dipastikan.

Header 4 (selesai 25 Des 2026):
- p Holm enam uji per sampel. Volume dan gerak (jam dan hari) nyata di semua sampel, paling besar 3,23 × 10⁻¹⁷. Return per jam: semua 4,58 × 10⁻⁴, 2018–2022 1,53 × 10⁻⁴, 2023–2026 0,029, tanpa promo 3,83 × 10⁻⁵, tanpa 12 Mar 2020 8,29 × 10⁻⁴. Return per hari: 0,167 / 0,519 / 0,177 / 0,178 / 0,235 (tidak nyata di semua sampel).
- Korelasi profil 2018–2022 dan 2023–2026: jam volume 0,87, gerak 0,67, return 0,02. Hari volume 0,99, gerak 0,98, return 0,78.
- Lebih tajam pada 2023–2026 (sudah diuji, lihat tambahan header 4 di bawah): volume 14:00 UTC 1,32 → 1,72, gerak tertinggi 1,25 (00:00) → 1,55 (14:00). Akhir pekan dibagi hari kerja: volume 0,72 → 0,50, gerak 0,79 → 0,58.
- Terbaik 2018–2022 dicek pada 2023–2026: jam 21:00 +4,55 → +2,77 bps (95% −0,11 sampai +5,65, peringkat 3 dari 24, p Holm 0,156, setelah biaya 20 bps −17,23). Rabu +21,74 → +48,37 bps (+5,70 sampai +91,04, peringkat 1 dari 7, p Holm 0,156, setelah biaya +28,37).
- Cek terpisah di luar notebook, rotasi acak (2.000 kali): return per jam 2018–2022 p 0,0025, 2023–2026 p 0,064. Return per hari 0,556 dan 0,182. Jadi pola arah per jam pada 2023–2026 rapuh.
- Keputusan C: pola arah tidak terbukti bertahan, jadi jam dan hari tidak otomatis jadi calon strategi bagian 7. Rabu disebutkan saat merencanakan bagian 7, supaya pengguna yang memutuskan.

Catatan pengerjaan: Pembuka bagian 6 ada di sel 259–260, header 1 di sel 261–265 (execution count 97–98), header 2 di sel 266–270 (99–100), header 3 di sel 271–275 (101–102), header 4 di sel 276–282 (103–104), dan kesimpulan di sel 283–286 (markdown saja). Notebook sekarang berisi 283 sel. Sel kode diuji di mini-notebook, lalu disisipkan dengan outputnya.

Variabel dan fungsi yang bisa dipakai header lain di bagian 6: `data_jam`, `data_harian`, `berurutan_jam`, `log_return_jam`, `log_return`, `rv_harian`, `ukuran_jam`, `ukuran_hari`, `jam`, `hari`, `minggu_jam`, `minggu_hari`, `HARI`, `model_jam`, `model_hari`, `uji_utama_waktu`, `relatif_hari()`, `relatif_minggu()`, `regresi_kelompok()`, `uji_sama_rata()`, `beda_dari_rata()`, `tulis_p()`, `relatif_168()`, `per_hari` (gerak relatif 15 menit, satu baris per hari), `panas_ny`, `panas_london`, `hari_kerja`, `minggu_15m`, `uji_geser`.

Tambahan header 4, uji perubahan pola (25 Des 2026, sel 279–280), nilai mingguan, HAC lag 8 minggu, Holm atas empat uji, 2018–2022 → 2023–2026:
- Akhir pekan (1 = rata-rata minggu itu): volume 0,78 → 0,59 (p Holm 1,13e-16), gerak 0,84 → 0,66 (1,88e-10). Pukul 14:00 UTC (1 = rata-rata hari itu): volume 1,32 → 1,72 (7,24e-16), gerak 1,18 → 1,55 (1,88e-10). Tetap nyata tanpa minggu promo dan dengan lag 26 minggu.
- Perubahannya sudah mulai pada 2022, jadi jangan ditulis "sejak 2023". Volume akhir pekan 2018–2026: 0,83 / 0,84 / 0,77 / 0,80 / 0,69 / 0,60 / 0,55 / 0,60 / 0,68.

## Rencana pengerjaan bagian 7 (uji strategi)

Status: disetujui pengguna (25 Des 2026), termasuk keputusan A–D di bawah.

Pertanyaan: mana yang lebih baik: DCA, beli sekali, atau mengikuti tren?

Data: `btc_1d_from_1h.csv` dan `btc_fase_pasar.csv`. Tidak perlu library baru.

Strategi:
- **Beli sekali**: seluruh modal dibelikan BTC pada hari pertama, lalu ditahan.
- **DCA**: modal yang sama dibagi menjadi 12 cicilan bulanan, sisanya kas.
- **Tren MA200 (utama)**: pegang BTC kalau `Close` di atas MA200, selain itu kas.
- **Tren fase 20% (pembanding)**: masuk saat bull dikonfirmasi, keluar saat bear dikonfirmasi (kolom `Akhir dikonfirmasi`).

Aturan semua strategi: sinyal hari ini untuk posisi hari berikutnya, biaya 0,1% per sisi, bunga kas 0%, tanpa short dan tanpa leverage.

Header:
1. **[Selesai] `## Aturan Uji dan Beli Sekali`**: aturan dan pembanding (nilai akhir, CAGR, volatility, drawdown maksimum, Sharpe, Sortino, Calmar).
2. **[Selesai] `## Beli Sekali atau DCA?`**: dari setiap tanggal mulai yang mungkin sejak 1 Januari 2018, setelah 12 dan 36 bulan. Persentase tanggal mulai yang dimenangkan beli sekali, selisih median, dan hasil terburuk.
3. **[Selesai] `## Mengikuti Tren`**: MA200 dan fase 20% lawan beli sekali, hasil per tahun, jumlah transaksi, total biaya. Lalu ketiga strategi dari semua tanggal mulai.
4. **[Selesai] `## Seberapa Kuat Hasilnya?`**: MA200 pada 2018–2022 dan 2023–2026, MA 50/100/150/250, biaya 0%, 0,2%, 0,5% per sisi, eksekusi terlambat satu hari, dan sinyal yang digeser acak.
5. **[Selesai] Kesimpulan bagian 7**.

Cara uji (ditetapkan sebelum melihat hasil):
- Hanya dua uji utama: selisih Sharpe dan selisih rata-rata log return MA200 lawan beli sekali. Block bootstrap berpasangan, koreksi Holm. Hasil lain deskriptif.
- DCA tidak diberi p-value: 2.631 tanggal mulai (12 bulan) dan 1.900 (36 bulan) hanya setara sekitar 8 dan 3 jendela yang tidak tumpang tindih.
- Selisih Sharpe perlu sekitar 0,54 agar nyata (perkiraan kasar dari korelasi 0,707), jadi "tidak terbukti" tidak berarti sama.

Keputusan pengguna:
- **A. Perbandingan utama dimulai 20 Juli 2018**, karena MA200 baru tersedia 19 Juli 2018. Kalau dimulai Januari, strategi tren memegang kas selama penurunan awal 2018 tanpa sinyal apa pun. Pembandingnya dihitung ulang, bukan +430,41%. Header 2 tetap memakai data sejak 1 Januari 2018.
- **B. Imbalance taker dan hari Rabu tidak diuji.**
- **C. MA200 tetap aturan utama apa pun hasilnya.** Panjang MA lain hanya untuk melihat kepekaan.
- **D. DCA rutin dari gaji tidak dibahas.** Diganti pada 25 Desember 2026: pengguna meminta simulasi menabung rutin ditambahkan sebagai header 5. Simulasi DCA 12 bulan di header 2 tidak diubah.

Pemeriksaan awal (25 Des 2026, hanya struktur, hasil strategi sengaja tidak dilihat): 2.796 hari return bersama. MA200 berganti posisi 60 kali (28 pada 2018–2022, 32 pada 2023–2026), 37 konfirmasi fase sejak 19 Juli 2018. Selisih `Open` besok dan `Close` hari ini: median 0 bps, p99 8 bps, terbesar 42,61 bps, jadi eksekusi di `Close` hampir sama dengan `Open` besok. MA250 baru tersedia setelah awal jendela (2.746 hari).

Keterbatasan yang perlu disebut: MA200 sudah terkenal dan perilakunya sudah terlihat di bagian 1, siklus pasar sedikit, spread, slippage, pajak, dan bunga kas tidak dihitung, satu bursa, harga USDT, batas hari UTC.

Catatan dari bagian sebelumnya yang dipakai di bagian 7:
- Pembanding: beli dan tahan sejak `Open` 1 Januari 2018, +430,41%, CAGR +22,54%, tanpa biaya.
- Titik balik fase hanya boleh dipakai pada tanggal konfirmasinya (jeda median 15 hari, terpanjang 60 hari pada ambang 20%).
- Halving tidak dipakai sebagai sinyal.
- MA200 (bagian 1): harga berganti sisi 60 kali (2021: 19, 2025: 17). Berguna untuk memperkirakan jumlah transaksi kalau strategi tren memakai MA200.
- Max drawdown beli dan tahan −81,18%, Sharpe 0,64, Calmar 0,28 (bagian 3).
- Bagian 4: volatilitas 2023–2025 sekitar 40% lebih rendah daripada 2018–2022 (46,25% lawan 76,21%), jadi hasil strategi kemungkinan berbeda antara kedua periode itu.
- Bagian 5: imbalance taker tidak lolos uji ramalan yang ditetapkan di awal (sumbangan R² harian −0,210%, p 0,309), jadi tidak otomatis jadi calon strategi. Diputuskan tidak diuji (keputusan B).
- Bagian 6: jam dan hari tidak otomatis jadi calon strategi, karena pola arah harganya tidak terbukti bertahan. Jam terbaik 2018–2022 (21:00 UTC) hanya +2,77 bps pada 2023–2026, di bawah biaya beli lalu jual 20 bps (0,1% per sisi).
- Bagian 6: Rabu hari terbaik di kedua periode (+21,74 dan +48,37 bps), tetapi selisihnya dari rata-rata semua hari tidak nyata (p Holm 0,156). Diputuskan tidak diuji (keputusan B).

## Temuan bagian 7 (selesai 25 Desember 2026)

Kesimpulannya untuk pembaca ada di bagian "Kesimpulan Bagian 7" di `btc_fix.ipynb` (sel 320–324).

Header 1 (selesai 25 Des 2026):
- Beli di `Close` 19 Juli 2018 (7.466,21), return pertama 20 Juli 2018, 2.796 hari, modal 1.000 USDT, biaya beli 0,1%. BTC di akhir data tidak dijual.
- **Pembanding bagian 7**: nilai akhir 9.734,08 (+873,41%), CAGR 34,59%, volatility 62,93%, drawdown maksimum −76,63% (8 Nov 2021 → 21 Nov 2022), Sharpe 0,79, Sortino 1,16, Calmar 0,45. Tanpa biaya 9.743,82 (+874,38%).
- Harga turun 45,56% dari `Open` 1 Januari 2018 sampai `Close` 19 Juli 2018, jadi return sejak 1 Januari hanya +430,41%.
- Nilai terendah 430 (15 Des 2018), tertinggi 16.680 (6 Okt 2025), drawdown akhir data −41,64%. Di bawah modal awal 370 hari (13,2%), terakhir 22 Apr 2020.
- Cek: cocok dengan angka bagian 2 dan 3, cocok dengan hitungan langsung dari harga, dan sinyal satu hari mendapat return hari berikutnya.

Header 2 (selesai 25 Des 2026), modal 1.000 USDT, biaya 0,1%, tanggal mulai sejak 1 Januari 2018:
- 12 bulan (2.631 tanggal mulai): beli sekali menang 64,8%, median selisih +187 USDT. Beli sekali / DCA: median 1.509 / 1.316, persentil 5 365 / 574, terburuk 222 (5 Jan 2018) / 450 (1 Jul 2021), terbaik 11.909 / 5.488, berakhir rugi 30,3% / 26,2%.
- 36 bulan (1.900): beli sekali menang 52,7%, median selisih +110. Median 2.762 / 3.253, persentil 5 1.163 / 1.015, terburuk 902 / 869, terbaik 15.199 / 12.253, berakhir rugi 0,3% / 3,7%.
- Pemenang dari tanggal mulai yang sama tidak bergantung pada horizon (rasio BTC tetap setelah cicilan ke-12). Pada 1.900 tanggal mulai yang sama hasilnya 52,7% di kedua horizon.
- Beli sekali menang per tahun mulai (12 bulan): 2018 12,3%, 2019 64,7%, 2020 99,7%, 2021 31,8%, 2022 45,2%, 2023 100%, 2024 97,8%, 2025 73,0% (74 tanggal). Median keunggulan saat menang +35,9%, saat kalah −24,4%.

Header 3 (selesai 25 Des 2026), sejak 20 Juli 2018, biaya 0,1% per sisi:
- Beli sekali / MA200 / fase 20%: nilai akhir 9.734,08 / 9.966,82 / 9.120,15; CAGR 34,59 / 35,01 / 33,45%; volatility 62,93 / 44,54 / 46,50%; drawdown maksimum −76,63 / −64,04 / −54,63%; Sharpe 0,79 / 0,90 / 0,85; Sortino 1,16 / 1,36 / 1,31; Calmar 0,45 / 0,55 / 0,61. Tanpa biaya 9.743,82 / 10.583,45 / 9.473,56.
- Hari memegang BTC 100 / 56,72 / 64,99%, transaksi 1 / 60 / 38, total biaya 1,00 / 375,38 / 204,47 USDT. Periode pegang yang untung 7 dari 30 (MA200) dan 9 dari 19 (fase). Tanpa periode terbaik: MA200 2.389 (terbaik +317,1%), fase 1.825 (+399,6%). Keduanya berakhir memegang kas.
- Return per tahun beli sekali / MA200 / fase: 2018 −50,5 / 0,0 / −23,3; 2019 +94,3 / +57,2 / +72,9; 2020 +302,0 / +173,9 / +361,5; 2021 +59,8 / −20,9 / +7,5; 2022 −64,2 / 0,0 / −29,0; 2023 +155,6 / +94,2 / +60,9; 2024 +121,3 / +81,7 / +26,6; 2025 −6,3 / −17,0 / −4,2; 2026 −17,0 / 0,0 / 0,0.
- Pada puncak beli sekali 6 Okt 2025: 16.680 / 12.408 / 11.416. Peringkat akhir bergantung pada tanggal berakhirnya data.
- Semua tanggal mulai sejak 19 Juli 2018, beli sekali / DCA / MA200. 12 bulan (2.432): tertinggi 63,9 / 10,6 / 25,5%, median 1.590 / 1.326 / 1.407, terburuk 238 / 450 / 359, rugi 26,9 / 23,8 / 29,9%. MA200 mengalahkan beli sekali 25,9%, DCA 69,0%. 36 bulan (1.701): tertinggi 34,7 / 35,5 / 29,8%, median 2.550 / 2.409 / 2.795, terburuk 902 / 869 / 948, rugi 0,4 / 4,2 / 0,2%. MA200 mengalahkan beli sekali 47,2%, DCA 39,2%.
- Cek: sinyal fase sama dengan hitungan hari demi hari dari harga yang sudah terjadi, dan nilai per tanggal mulai cocok dengan `jalankan()`.

Header 4 (selesai 25 Des 2026):
- Uji utama (block bootstrap berpasangan melingkar, blok 30 hari ditetapkan sebelum melihat hasil, 10.000 ulangan, benih 42), MA200 dikurangi beli sekali: Sharpe +0,104 (95% −0,436 sampai +0,637, p 0,698, Holm 1,000), log return +0,308 poin % per tahun (−29,277 sampai +30,594, p 0,983, Holm 1,000). Blok 10 dan 90 hari: p Sharpe 0,700 dan 0,719, log return 0,986 dan 0,983.
- Sinyal digeser melingkar (rencana menyebut geseran acak, tetapi semua 2.795 geseran dihitung sehingga tidak perlu pengacakan). MA200 asli / median / persentil 5 / persentil 95 geseran: Sharpe 0,90 / 0,53 / 0,10 / 1,40; nilai akhir 9.967 / 2.870 / 598 / 76.004; drawdown −64,04 / −68,82 / −81,42 / −53,60%. Geseran yang sama baik atau lebih baik: Sharpe 14,28%, nilai akhir 15,24%, drawdown 33,74%.
- Varian, tren lawan beli sekali (CAGR %; Sharpe; drawdown %): 2018–2022 31,65 lawan 19,53; 0,82 lawan 0,62; −64,04 lawan −76,63. 2023–2026 39,82 lawan 58,68; 1,04 lawan 1,21; −31,67 lawan −49,53. MA50 53,76; 1,21; −57,96. MA100 52,62; 1,18; −38,46. MA150 50,92; 1,15; −44,83. MA250 (2.746 hari) 32,63 lawan 38,13; 0,83 lawan 0,83; −65,23. Biaya 0% 36,07; 0,91. 0,2% 33,95; 0,88. 0,5% 30,83; 0,83. Terlambat satu hari 35,13 lawan 34,91; 0,89 lawan 0,80; −54,52.
- Biaya impas MA200 0,140% per sisi. Tren lebih baik dari 11 varian: Sharpe 10, CAGR 7, drawdown 11.
- Sesuai keputusan C, MA yang lebih pendek tidak dipilih walaupun hasilnya lebih baik.

Tambahan header 4, bunga kas tetap (25 Des 2026, sel 313–314):
- Nilai akhir pada bunga 0 / 1 / 3 / 5% per tahun: MA200 9.967 / 10.301 / 10.993 / 11.717, fase 20% 9.120 / 9.367 / 9.873 / 10.395, beli sekali tetap 9.734.
- Selisih Sharpe MA200 dan beli sekali (kelebihan return di atas bunga): 3% +0,114 (95% −0,425 sampai +0,647, p 0,673), 5% +0,120 (−0,419 sampai +0,653, p 0,657).

Header 5 (ditambahkan 25 Des 2026, sesudah hasil header lain terlihat), menabung 100 USDT uang baru per bulan, biaya 0,1%, tidak pernah dijual:
- Sampai 15 Maret 2026, mulai 1 Januari 2018 / 2019 / 2020 / 2021 / 2022 / 2023 / 2024 / 2025: nilai akhir dibagi setoran 4,71 / 3,99 / 2,67 / 1,77 / 1,80 / 1,50 / 0,96 / 0,77 kali; XIRR 36,6 / 38,0 / 31,8 / 22,2 / 28,8 / 26,6 / −3,4 / −35,2% per tahun.
- Sejak 2018: 99 setoran, 9.900 menjadi 46.591 USDT. Rasio terendah 0,44 (15 Des 2018), puncak 79.087 (6 Okt 2025), di bawah total setoran 16,3% hari, terakhir 15 Apr 2020.
- Semua tanggal mulai, 12 / 36 / 60 bulan (2.631 / 1.900 / 1.170 tanggal, setara 8,2 / 2,7 / 1,6 jendela terpisah), dinilai sebulan setelah setoran terakhir: berakhir rugi 26,2 / 5,2 / 0,0%; terburuk 0,45 / 0,89 / 1,54 kali; median 1,32 / 2,14 / 3,12 kali; XIRR median 62,9 / 56,2 / 47,3%. Pada 1.170 tanggal mulai yang sama: rugi 19,7 / 8,5 / 0,0%.
- Cek: rasio 12 bulan sama dengan DCA 12 cicilan di header 2, karena tanggal belinya sama. Bedanya hanya asal uangnya.

Variabel yang bisa dipakai header lain: `SETORAN`, `xirr()`, `jalur_menabung()`, `menabung_semua()`, `jalur`, `tabung`, `uji`, `geser`, `kepekaan`, `impas`, `sinyal_ma200`, `sinyal_fase`, `strategi`, `ringkasan`, `rincian_transaksi()`, `nilai_tren()`, `tiga`, `WARNA`, `CICILAN`, `HORIZON`, `banding` (nilai akhir per tanggal mulai, kunci 12 dan 36), `bandingkan_dca(horizon, biaya)`, `data_harian`, `harga`, `return_harian`, `ma200`, `MODAL`, `BIAYA`, `TANGGAL_BELI`, `MULAI`, `HARI_SETAHUN`, `selalu_pegang`, `beli_sekali`, `jalankan(sinyal, biaya, mulai)`, `hitung_drawdown()`, `ringkas()`, `tgl_id()`. `jalankan()` memakai sinyal 0/1 dan menggesernya satu hari sendiri, jadi sinyal jangan digeser lagi.

Catatan pengerjaan: header 1 di sel 287–293, header 2 di sel 294–298, header 3 di sel 299–305, header 4 di sel 306–314, header 5 di sel 315–319, kesimpulan di sel 320–324 (markdown saja). Atas permintaan pengguna, sel 294, 297, dan 298 diperjelas: 12 dan 36 bulan adalah waktu pengecekan nilai, bukan jumlah cicilan, dan setiap titik grafik adalah satu simulasi terpisah.

## Rencana pengerjaan bagian 8 (kesimpulan)

Status: disetujui pengguna (25 Des 2026), termasuk usulan A dan B. Sudah dikerjakan.

Pertanyaan: apa lima temuan utama dan keterbatasannya?

Prinsip: tidak ada analisis atau uji baru. Bagian ini harus bisa dibaca sendiri oleh orang yang tidak membaca bagian 0–7, jadi istilah teknis dijelaskan singkat dan setiap temuan menunjuk bagian asalnya. Sel baru ditambahkan di akhir notebook (setelah sel 324), sekitar 9 sel.

Lima temuan:
1. **Return besar, tetapi bergantung pada segelintir hari** (bagian 2): +430,41% sejak 1 Januari 2018 (CAGR 22,54%), tinggal +30,50% tanpa 10 hari terbaik.
2. **Imbalannya dibayar dengan kerugian dalam dan lama** (bagian 1 dan 3): drawdown maksimum −81,18%, pulih setelah 1.046 hari sejak puncak, 97,26% hari di bawah puncak. Sharpe 0,64 (95% −0,04 sampai 1,33).
3. **Volatilitas lebih rendah sejak 2023, tetapi gejolak tetap datang beruntun** (bagian 4): 76,21% menjadi 46,25% (2018–2022 lawan 2023–2025). Belum terbukti turun bertahap.
4. **Volume, tekanan beli, dan waktu memberi tahu besar gerak atau aktivitas, bukan arah harga berikutnya** (bagian 5 dan 6): korelasi imbalance dengan return 0,393 pada hari yang sama dan 0,022 untuk besok. Volume akhir pekan sekitar 37% lebih rendah, sedangkan jam hanya menjelaskan 0,06% variasi return.
5. **Tidak ada strategi yang terbukti paling baik** (bagian 7): selisih Sharpe MA200 dan beli sekali +0,10 (95% −0,44 sampai +0,64). Yang konsisten hanya drawdown yang lebih ringan (−64,04% lawan −76,63%, sejak 19 Juli 2018).

Header:
1. **Lima Temuan Utama** (`## Lima Temuan Utama`):
   - Pembuka: jawaban singkat dan tabel lima temuan (temuan, angka kunci, bagian asal).
   - Sel kode 1: muat ulang data, hitung ulang angka kunci temuan 1–4 yang bisa dihitung langsung dari `data/processed/`, dan tampilkan sebagai tabel. Angka hasil uji statistik dan simulasi strategi dikutip dari bagian asalnya, tidak dihitung ulang.
   - Sel kode 2: satu grafik ringkasan tiga panel dengan sumbu waktu yang sama: harga (skala log), drawdown, dan volatilitas rolling 30 hari. Satu legenda bersama di bawah.
   - Insight setelah tiap sel kode, format biasa.
2. **Seberapa Kuat Buktinya?** (`## Seberapa Kuat Buktinya?`): tabel klaim menurut kekuatan bukti, tanpa kode:
   - Didukung kuat: volatilitas mengelompok, volatilitas 2023–2025 lebih rendah, pola volume jam dan akhir pekan, ekor gemuk, hubungan imbalance dan return pada hari yang sama.
   - Ada, tetapi lemah atau belum pasti: imbalance ke return besok (p Holm 0,017, gagal di ramalan luar sampel), Sharpe di atas 0, bentuk penurunan volatilitas (bertahap atau sekali bergeser).
   - Tidak terbukti: MA200 lebih baik daripada beli sekali, jam atau hari terbaik yang menguntungkan, hari terbaik berdekatan dengan hari terburuk, pola halving (sampel terlalu sedikit, tidak diuji).
3. **Keterbatasan** (`## Keterbatasan`): paling banyak lima poin: satu bursa dan USDT, sedikit siklus, batas hari UTC, banyak uji pada data yang sama (koreksi Holm hanya di dalam tiap kelompok uji), dan biaya yang tidak dihitung (*spread*, *slippage*, pajak). Ditutup dengan kalimat bahwa isinya bukan saran investasi.

Yang harus dijaga: sebut tanggal mulai di setiap return, jelaskan arti "DCA", tulis "tidak terbukti lebih baik", dan jangan memakai 2026 (74 hari) sebagai tahun penuh.

Setelah notebook selesai: jalankan ulang seluruh salinan notebook, cocokkan setiap angka dengan bagian asalnya, lalu perbarui status di `README.md` dan pindahkan rencana ini ke `Histori.md`.

Hal yang perlu diputuskan pengguna:
- A. Bagian "Temuan Utama" singkat (lima poin) di `README.md`. Usulan: ya.
- B. Kesimpulan bagian 2 masih menulis hari terbaik dan terburuk "tampaknya berdekatan", padahal bagian 4 tidak membuktikannya. Usulan: tambahkan satu kalimat rujukan ke bagian 4.

## Temuan bagian 8 (selesai 25 Desember 2026)

- Tidak ada temuan baru. Sel kode pertama menghitung ulang 16 angka kunci temuan 1–4 dari `data/processed/`, dan semuanya sama dengan bagian asalnya. Volume akhir pekan dihitung dari data harian relatif terhadap rata-rata minggu itu, hanya minggu lengkap: −36,6% (bagian 6 menulis sekitar 37%).
- Angka baru di grafik: rolling 30 hari tertinggi 211,78% (6 Apr 2020), di akhir data 49,12%.
- Usulan A: "Temuan Utama" ditambahkan ke `README.md`. Usulan B: kesimpulan bagian 2 (header "Return bergantung pada segelintir hari") diberi rujukan ke uji bagian 4.
- Sel baru tidak memakai `assert` berangka tetap dan tidak menyebut nomor sel. Format angkanya Indonesia, lewat fungsi `angka_id()`.

Catatan pengerjaan: bagian 8 di sel 325–333 (execution count 120–121). Pembuka 325–326, header 1 di 327–331, header 2 di 332, header 3 di 333.

### Catatan untuk bagian 8 yang sebelumnya ada di `Konteks.md`

Bagian 8 (kesimpulan): ambil angka dari kesimpulan tiap bagian di `btc_fix.ipynb`, atau dari `Histori.md`.
- Dari bagian 7: tidak ada strategi yang terbukti paling baik. Beli sekali menang atas DCA pada 64,8% tanggal mulai (12 bulan, sejak 1 Januari 2018). Selisih Sharpe MA200 dan beli sekali +0,10 (95% −0,44 sampai +0,64, p Holm 1,000), drawdown maksimum −64,04% lawan −76,63%.
- Kata "DCA" punya dua arti di bagian 7, jadi selalu jelaskan: modal yang sudah ada dan dicicil 12 bulan (header 2), atau menabung rutin dari uang baru (header 5).
- Menabung 100 USDT per bulan sejak 1 Januari 2018: 9.900 menjadi 46.591 USDT (4,71 kali, XIRR 36,6%). Berakhir rugi 26,2% (12 bulan), 5,2% (36 bulan), 0% (60 bulan, hanya setara 1,6 jendela terpisah). XIRR jangan dibandingkan langsung dengan CAGR beli sekali.
- Return sejak 1 Januari 2018 (+430,41%, tanpa biaya) dan sejak 19 Juli 2018 (+873,41%, biaya 0,1%) berbeda jauh, jadi tanggal mulainya harus selalu disebut.
- Dari bagian 4 (direvisi 25 Desember 2026): volatilitas 2023–2025 sekitar 40% lebih rendah daripada 2018–2022, tetapi belum terbukti turun bertahap. Jangan tulis "turun 8,27% setiap tahun". Pengaruh hari ekstrem bertahan sampai sekitar 30 hari, bukan 10. Asimetri tidak terbukti makin kuat sejak 2023 (p 0,126).
- Dari bagian 3: VaR historis dari 365 hari sebelumnya cukup akurat di luar sampel (terlampaui 4,87% dan 1,18%, target 5% dan 1%).
- Dari bagian 6: akhir pekan makin sepi dan pukul 14:00 UTC makin ramai pada 2023–2026 (p Holm < 0,001), tetapi sudah mulai pada 2022. Jangan tulis "sejak 2023".
- Dengan bunga kas 3% per tahun, nilai akhir MA200 10.993 USDT, bukan 9.967. Keunggulan Sharpe-nya tetap tidak terbukti (p 0,673).
- Tulis "tidak terbukti lebih baik", bukan "sama saja", karena selang kepercayaannya lebar.

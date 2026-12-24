# Konteks Kerja

Terakhir diperbarui: 24 Desember 2026

Hanya berisi hal yang dibutuhkan untuk tugas berikutnya. Informasi tetap tentang proyek ada di `CLAUDE.md`. Keputusan dan temuan dari bagian yang sudah selesai ada di `Histori.md`.

## Status

| # | Bagian | Pertanyaan utama | Data | Status |
|---|---|---|---|---|
| 0 | Pengecekan dan pembersihan | Apakah data bisa dipercaya? Apakah keempat file konsisten? | semua | Selesai (18 Des 2026) |
| 1 | Harga dan siklus | Kapan bull dan bear market terjadi, dan berapa lama? | harian | Selesai (18 Des 2026) |
| 2 | Return | Berapa return per tahun? Berapa sisanya tanpa 10 hari terbaik? | harian | Selesai (20 Des 2026) |
| 3 | Risiko | Sedalam apa drawdown dan berapa lama pulihnya? Berapa VaR, CVaR, Sharpe, dan Sortino? | harian | Selesai (22 Des 2026) |
| 4 | Volatilitas | Apakah BTC makin stabil? Apakah volatilitas tinggi datang beruntun? | harian, 1h | Sedang dikerjakan (header 1 dan 2 selesai) |
| 5 | Volume dan taker | Apakah tekanan beli taker mendahului pergerakan harga, atau hanya bersamaan? | 1h, harian | Belum |
| 6 | Pola waktu | Jam dan hari apa yang paling aktif? Apakah polanya signifikan? | 15m, 1h | Belum |
| 7 | Uji strategi | Mana yang lebih baik: DCA, beli sekali, atau mengikuti tren? | harian | Belum |
| 8 | Kesimpulan | Apa lima temuan utama dan keterbatasannya? | – | Belum |

Kesimpulan untuk pembaca dari bagian yang selesai ada di akhir masing-masing bagian di `btc_fix.ipynb`. Kesimpulan bagian 3 ada di sel 184–187.

## Tugas berikutnya

Bagian 4 header 3 (volatility clustering). Rencana disetujui pengguna (22 Des 2026), lihat "Rencana bagian 4" di bawah.

Header 1 (sel 188–200, execution count 73–77) dan header 2 (sel 201–209, execution count 78–81) diuji di mini-notebook lalu disisipkan dengan outputnya. Header 2 memakai variabel header 1 (`log_return`, `rv_harian`, `tgl_id`, `BULAN`, `HARI_SETAHUN`). Notebook belum di-Run All setelah penyisipan.

## Rencana bagian 4 (volatilitas)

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

Judul header di notebook: `## Mengukur Volatilitas`, `## Apakah BTC Makin Stabil?`.

## Temuan bagian 4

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
- Kesimpulan: volatilitas turun dalam jangka panjang, tetapi tidak setiap tahun. Uji tidak membedakan tren bertahap dari pergeseran tingkat sekitar 2022–2023. p-value Brown-Forsythe terlalu kecil kalau ada clustering (disebut di keterbatasan, dikaitkan ke header 3).
- Fase (deskriptif, 21 bull dan 21 bear lengkap): realized gabungan bear 78,78%, bull 61,47% (tanpa 12 Mar 2020 bear 77,08%). Median per fase bear 69,08%, bull 64,60%. 12 dari 20 bear lebih bergejolak daripada bull sebelumnya. 3 fase ≤ 10 hari median 143,38%. Tertinggi bear 6 Jan–5 Feb 2018 (190,39%). 11 fase sejak 2023 semuanya ≤ 64,82%. Bear sementara sejak 6 Okt 2025: 47,07%.

## Catatan dari bagian sebelumnya untuk bagian berikutnya

Bagian 4 (volatilitas):
- Candle bervolume nol (3 di `1h`, 14 di `15m`) punya return 0. Sebut sebagai keterbatasan.
- Isyarat pengelompokan dari bagian 2 (belum diuji): 4 dari 10 hari terbaik terjadi dalam 30 hari dari salah satu hari terburuk, padahal acak rata-rata 1,8. Pasangan terdekat 12 Maret 2020 (−39,50%) dan 13 Maret 2020 (+16,22%).
- Bagian 1: rentang tertinggi/terendah per tahun paling lebar 2020 (6,03 kali) dan paling sempit 2025 (1,63 kali), tetapi hanya dua hari per tahun, jadi stabil atau tidaknya harus diuji dengan volatilitas harian di sini.
- Bagian 3: volatility per tahun 41,69% (2025) sampai 83,05% (2018). Porsi hari melampaui VaR 95% berbeda antar tahun (chi-kuadrat 79,1, df 7, p 2,1 × 10⁻¹⁴). Tren sengaja tidak disimpulkan di bagian 3.
- Log return harian berekor gemuk: excess kurtosis 17,58, skewness −1,14 (tanpa 12 Maret 2020: 3,91 dan −0,16).

Bagian 5 (volume dan taker):
- Volume 15 Maret 2026 sedikit lebih kecil dari sebenarnya karena jam 23:00 tidak ada di data.

Bagian 6 (pola waktu):
- Candle bervolume nol dan candle berdurasi tidak penuh (13 di `15m`, 12 di `1h`, 20 di `4h`, 2018–2023) disebut sebagai keterbatasan.
- Return bulan kalender di bagian 2 sengaja hanya deskriptif. Setiap bulan kalender punya tahun naik dan tahun turun.

Bagian 7 (uji strategi):
- Pembanding: beli dan tahan sejak `Open` 1 Januari 2018, +430,41%, CAGR +22,54%, tanpa biaya.
- Titik balik fase hanya boleh dipakai pada tanggal konfirmasinya (jeda median 15 hari, terpanjang 60 hari pada ambang 20%).
- Halving tidak dipakai sebagai sinyal.
- MA200 (bagian 1): harga berganti sisi 60 kali (2021: 19, 2025: 17). Berguna untuk memperkirakan jumlah transaksi kalau strategi tren memakai MA200.
- Max drawdown beli dan tahan −81,18%, Sharpe 0,64, Calmar 0,28 (bagian 3).

Bagian 8 (kesimpulan): ambil angka dari kesimpulan tiap bagian di `btc_fix.ipynb`, atau dari `Histori.md`.

# Konteks Kerja

Terakhir diperbarui: 25 Desember 2026

Hanya berisi hal yang dibutuhkan untuk tugas berikutnya. Informasi tetap tentang proyek ada di `CLAUDE.md`. Keputusan dan temuan dari bagian yang sudah selesai ada di `Histori.md`.

## Status

| # | Bagian | Pertanyaan utama | Data | Status |
|---|---|---|---|---|
| 0 | Pengecekan dan pembersihan | Apakah data bisa dipercaya? Apakah keempat file konsisten? | semua | Selesai (18 Des 2026) |
| 1 | Harga dan siklus | Kapan bull dan bear market terjadi, dan berapa lama? | harian | Selesai (18 Des 2026) |
| 2 | Return | Berapa return per tahun? Berapa sisanya tanpa 10 hari terbaik? | harian | Selesai (20 Des 2026) |
| 3 | Risiko | Sedalam apa drawdown dan berapa lama pulihnya? Berapa VaR, CVaR, Sharpe, dan Sortino? | harian | Selesai (22 Des 2026) |
| 4 | Volatilitas | Apakah BTC makin stabil? Apakah volatilitas tinggi datang beruntun? | harian, 1h | Selesai (25 Des 2026) |
| 5 | Volume dan taker | Apakah tekanan beli taker mendahului pergerakan harga, atau hanya bersamaan? | 1h, harian | Selesai (25 Des 2026) |
| 6 | Pola waktu | Jam dan hari apa yang paling aktif? Apakah polanya signifikan? | 15m, 1h | Belum |
| 7 | Uji strategi | Mana yang lebih baik: DCA, beli sekali, atau mengikuti tren? | harian | Belum |
| 8 | Kesimpulan | Apa lima temuan utama dan keterbatasannya? | – | Belum |

Kesimpulan untuk pembaca dari bagian yang selesai ada di akhir masing-masing bagian di `btc_fix.ipynb`. Kesimpulan bagian 5 ada di sel 253–256.

## Tugas berikutnya

Susun rencana bagian 6 (pola waktu) dan minta persetujuan pengguna sebelum mengerjakannya. Bagian 5 selesai ditinjau (25 Des 2026), dan notebook sekarang berisi 257 sel.

## Catatan dari bagian sebelumnya untuk bagian berikutnya

Bagian 6 (pola waktu):
- Candle bervolume nol dan candle berdurasi tidak penuh (13 di `15m`, 12 di `1h`, 20 di `4h`, 2018–2023) disebut sebagai keterbatasan.
- Return bulan kalender di bagian 2 sengaja hanya deskriptif. Setiap bulan kalender punya tahun naik dan tahun turun.
- Isyarat dari bagian 4 header 3: ACF log realized variance harian lebih tinggi di kelipatan 7 hari (rata-rata 0,336 lawan 0,231), jadi volatilitas kemungkinan berbeda menurut hari dalam minggu. Uji di bagian 6, dengan memperhitungkan clustering karena hari-hari tidak saling bebas.
- Bagian 5: promo tanpa biaya Binance (8 Jul 2022 14:00 sampai 22 Mar 2023 00:00 UTC) menggelembungkan volume. Hari promo (8 Jul 2022 – 21 Mar 2023) hanya 8,6% hari tetapi memuat 35,1% volume BTC. Bandingkan volume per jam dan per hari secara relatif atau tanpa hari promo.

Bagian 7 (uji strategi):
- Pembanding: beli dan tahan sejak `Open` 1 Januari 2018, +430,41%, CAGR +22,54%, tanpa biaya.
- Titik balik fase hanya boleh dipakai pada tanggal konfirmasinya (jeda median 15 hari, terpanjang 60 hari pada ambang 20%).
- Halving tidak dipakai sebagai sinyal.
- MA200 (bagian 1): harga berganti sisi 60 kali (2021: 19, 2025: 17). Berguna untuk memperkirakan jumlah transaksi kalau strategi tren memakai MA200.
- Max drawdown beli dan tahan −81,18%, Sharpe 0,64, Calmar 0,28 (bagian 3).
- Bagian 4: volatilitas 2023–2025 sekitar 40% lebih rendah daripada 2018–2022 (46,25% lawan 76,21%), jadi hasil strategi kemungkinan berbeda antara kedua periode itu.
- Bagian 5: imbalance taker tidak lolos uji ramalan yang ditetapkan di awal (sumbangan R² harian −0,210%, p 0,309), jadi tidak otomatis jadi calon strategi. Tanyakan ke pengguna saat merencanakan bagian 7.

Bagian 8 (kesimpulan): ambil angka dari kesimpulan tiap bagian di `btc_fix.ipynb`, atau dari `Histori.md`.

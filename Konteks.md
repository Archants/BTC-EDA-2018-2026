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
| 6 | Pola waktu | Jam dan hari apa yang paling aktif? Apakah polanya signifikan? | 15m, 1h | Selesai (25 Des 2026) |
| 7 | Uji strategi | Mana yang lebih baik: DCA, beli sekali, atau mengikuti tren? | harian | Belum |
| 8 | Kesimpulan | Apa lima temuan utama dan keterbatasannya? | – | Belum |

Kesimpulan untuk pembaca dari bagian yang selesai ada di akhir masing-masing bagian di `btc_fix.ipynb`. Kesimpulan bagian 6 ada di sel 279–282.

## Tugas berikutnya

Susun rencana bagian 7 (uji strategi) dan minta persetujuan pengguna sebelum mengerjakannya. Bagian 6 selesai ditinjau (25 Des 2026), dan notebook sekarang berisi 283 sel.

Tampilan (permintaan pengguna):
- Grafik dengan beberapa panel memakai satu legenda bersama di bawah (sel 260).
- Tabel dengan warna latar manual harus menetapkan warna tulisan juga (`color: #111111`), karena VS Code pengguna memakai tema gelap (sel 275).

## Catatan dari bagian sebelumnya untuk bagian berikutnya

Bagian 7 (uji strategi):
- Pembanding: beli dan tahan sejak `Open` 1 Januari 2018, +430,41%, CAGR +22,54%, tanpa biaya.
- Titik balik fase hanya boleh dipakai pada tanggal konfirmasinya (jeda median 15 hari, terpanjang 60 hari pada ambang 20%).
- Halving tidak dipakai sebagai sinyal.
- MA200 (bagian 1): harga berganti sisi 60 kali (2021: 19, 2025: 17). Berguna untuk memperkirakan jumlah transaksi kalau strategi tren memakai MA200.
- Max drawdown beli dan tahan −81,18%, Sharpe 0,64, Calmar 0,28 (bagian 3).
- Bagian 4: volatilitas 2023–2025 sekitar 40% lebih rendah daripada 2018–2022 (46,25% lawan 76,21%), jadi hasil strategi kemungkinan berbeda antara kedua periode itu.
- Bagian 5: imbalance taker tidak lolos uji ramalan yang ditetapkan di awal (sumbangan R² harian −0,210%, p 0,309), jadi tidak otomatis jadi calon strategi. Tanyakan ke pengguna saat merencanakan bagian 7.
- Bagian 6: jam dan hari tidak otomatis jadi calon strategi, karena pola arah harganya tidak terbukti bertahan. Jam terbaik 2018–2022 (21:00 UTC) hanya +2,77 bps pada 2023–2026, di bawah biaya beli lalu jual 20 bps (0,1% per sisi).
- Bagian 6: Rabu hari terbaik di kedua periode (+21,74 dan +48,37 bps), tetapi selisihnya dari rata-rata semua hari tidak nyata (p Holm 0,156). Tanyakan ke pengguna apakah perlu diuji.

Bagian 8 (kesimpulan): ambil angka dari kesimpulan tiap bagian di `btc_fix.ipynb`, atau dari `Histori.md`.

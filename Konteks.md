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
| 7 | Uji strategi | Mana yang lebih baik: DCA, beli sekali, atau mengikuti tren? | harian | Selesai (25 Des 2026) |
| 8 | Kesimpulan | Apa lima temuan utama dan keterbatasannya? | – | Belum |

Kesimpulan untuk pembaca dari bagian yang selesai ada di akhir masing-masing bagian di `btc_fix.ipynb`. Kesimpulan bagian 7 ada di sel 309–312.

## Tugas berikutnya

Susun rencana bagian 8 (kesimpulan) dan minta persetujuan pengguna sebelum mengerjakannya. Bagian 7 selesai dan menunggu tinjauan pengguna, dan notebook sekarang berisi 313 sel.

Tampilan (permintaan pengguna):
- Grafik dengan beberapa panel memakai satu legenda bersama di bawah (sel 260).
- Tabel dengan warna latar manual harus menetapkan warna tulisan juga (`color: #111111`), karena VS Code pengguna memakai tema gelap (sel 275).

## Catatan dari bagian sebelumnya untuk bagian berikutnya

Bagian 8 (kesimpulan): ambil angka dari kesimpulan tiap bagian di `btc_fix.ipynb`, atau dari `Histori.md`.
- Dari bagian 7: tidak ada strategi yang terbukti paling baik. Beli sekali menang atas DCA pada 64,8% tanggal mulai (12 bulan, sejak 1 Januari 2018). Selisih Sharpe MA200 dan beli sekali +0,10 (95% −0,44 sampai +0,64, p Holm 1,000), drawdown maksimum −64,04% lawan −76,63%.
- Return sejak 1 Januari 2018 (+430,41%, tanpa biaya) dan sejak 19 Juli 2018 (+873,41%, biaya 0,1%) berbeda jauh, jadi tanggal mulainya harus selalu disebut.
- Tulis "tidak terbukti lebih baik", bukan "sama saja", karena selang kepercayaannya lebar.

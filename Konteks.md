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
| 8 | Kesimpulan | Apa lima temuan utama dan keterbatasannya? | harian, 1h | Selesai (25 Des 2026) |

Kesimpulan untuk pembaca dari bagian yang selesai ada di akhir masing-masing bagian di `btc_fix.ipynb`. Kesimpulan akhir (bagian 8) ada di sel 325–333.

## Tugas berikutnya

Bagian 8 selesai dan menunggu tinjauan pengguna. Notebook sekarang berisi 334 sel. Sesudah itu pengguna akan memutuskan rencana untuk poin 9–15 dari tinjauan notebook. **Jangan dikerjakan sebelum diminta.**

| Poin | Isi |
|---|---|
| 9 | Belum ada pembuka: judul, tujuan, ringkasan temuan, dan daftar isi |
| 10 | Notebook terlalu panjang, dan banyak insight diulang di kesimpulan. Bagian 0 paling mudah dipangkas |
| 11 | `assert` berangka tetap gagal kalau data diperbarui (ada di bagian 3, 4, dan 7) |
| 12 | Versi library tidak dicatat (`requirements.txt`) |
| 13 | Kode berulang, misalnya `tgl_id` dan pengaturan gaya grafik |
| 14 | Tampilan: legenda yang menimpa label, dan format angka `100,000` di output lawan `100.000` di teks |
| 15 | `backup.ipynb` ikut masuk repo. File sudah tidak ada di folder (25 Des 2026), tinggal di-commit pengguna |

Urutan yang disarankan: 10, 13, 14, 11, lalu 9. Poin 12 bisa kapan saja. Semuanya sebaiknya beres sebelum dashboard. Poin 8 (bukti di luar notebook) diputuskan tidak dikerjakan.

Tampilan (permintaan pengguna):
- Grafik dengan beberapa panel memakai satu legenda bersama di bawah (sel 262).
- Tabel dengan warna latar manual harus menetapkan warna tulisan juga (`color: #111111`), karena VS Code pengguna memakai tema gelap (sel 277).

## Catatan yang masih berlaku untuk dashboard dan README

- Return harus selalu disebut dengan tanggal mulainya: +430,41% sejak 1 Januari 2018 (tanpa biaya), +873,41% sejak 19 Juli 2018 (biaya 0,1%).
- Kata "DCA" punya dua arti di bagian 7: modal yang dicicil 12 bulan (header 2), atau menabung rutin dari uang baru (header 5).
- Tulis "tidak terbukti lebih baik", bukan "sama saja". Jangan tulis volatilitas "turun 8,27% setiap tahun".
- Rincian lainnya ada di `Histori.md`, di akhir temuan bagian 8.

# Konteks Kerja

Terakhir diperbarui: 22 Desember 2026

Hanya berisi hal yang dibutuhkan untuk tugas berikutnya. Informasi tetap tentang proyek ada di `CLAUDE.md`. Keputusan dan temuan dari bagian yang sudah selesai ada di `Histori.md`.

## Status

| # | Bagian | Pertanyaan utama | Data | Status |
|---|---|---|---|---|
| 0 | Pengecekan dan pembersihan | Apakah data bisa dipercaya? Apakah keempat file konsisten? | semua | Selesai (18 Des 2026) |
| 1 | Harga dan siklus | Kapan bull dan bear market terjadi, dan berapa lama? | harian | Selesai (18 Des 2026) |
| 2 | Return | Berapa return per tahun? Berapa sisanya tanpa 10 hari terbaik? | harian | Selesai (20 Des 2026) |
| 3 | Risiko | Sedalam apa drawdown dan berapa lama pulihnya? Berapa VaR, CVaR, Sharpe, dan Sortino? | harian | Selesai (22 Des 2026) |
| 4 | Volatilitas | Apakah BTC makin stabil? Apakah volatilitas tinggi datang beruntun? | harian, 1h | Belum |
| 5 | Volume dan taker | Apakah tekanan beli taker mendahului pergerakan harga, atau hanya bersamaan? | 1h, harian | Belum |
| 6 | Pola waktu | Jam dan hari apa yang paling aktif? Apakah polanya signifikan? | 15m, 1h | Belum |
| 7 | Uji strategi | Mana yang lebih baik: DCA, beli sekali, atau mengikuti tren? | harian | Belum |
| 8 | Kesimpulan | Apa lima temuan utama dan keterbatasannya? | – | Belum |

Kesimpulan untuk pembaca dari bagian yang selesai ada di akhir masing-masing bagian di `btc_fix.ipynb`. Kesimpulan bagian 3 ada di sel 184–187.

## Tugas berikutnya

Bagian 4 (volatilitas). Rencananya belum dibuat: susun dulu rencana dan pembagian header, lalu minta persetujuan pengguna sebelum menulis kode (seperti bagian 1–3).

Yang masih menggantung:
- Usulan perbaikan label tabel episode drawdown di bagian 3 header 2 (judul kolom "Median total durasi", catatan bahwa kelompok −10%/−20%/−50% bertumpuk, label peringkat untuk indeks tabel 5 episode terdalam, opsi rentang terpisah) belum dijawab pengguna dan belum dikerjakan.
- Bagian 3 disusun dengan menyisipkan sel yang diuji di mini-notebook (sel 164–183, execution count 64–72) dan sel kesimpulan (184–187). Notebook belum dijalankan ulang secara penuh setelah penyisipan. Sebaiknya pengguna menjalankan Run All di VS Code sebelum commit.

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

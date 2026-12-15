# CLAUDE.md

Proyek analisis data historis Bitcoin (BTC/USDT) 2018–2026. Tahap sekarang: analisis di `btc_fix.ipynb`. Tahap berikutnya: dashboard Streamlit di `dashboard/`.

Baca `Konteks.md` sebelum mengerjakan apa pun. Isinya tujuan, kondisi dataset, masalah data yang sudah ditemukan, rencana analisis, dan status pengerjaan.

@Konteks.md

## Git

- **Jangan menjalankan `git commit` atau `git push`.** Pengguna melakukannya sendiri.
- Jangan menjalankan perintah yang mengubah index, riwayat, atau remote (`add`, `rm`, `reset`, `checkout`, `stash`, `rebase`, `remote set-url`, dan sejenisnya). Tuliskan perintahnya dan jelaskan, biar pengguna yang menjalankan.
- Perintah yang hanya membaca boleh: `status`, `log`, `diff`, `show`, `ls-files`, `remote -v`.

## File

- `btc_fix.ipynb`: notebook utama, tempat semua analisis baru.
- `btc_eda_all.ipynb`: notebook lama, hanya referensi. Jangan diubah, dan jangan mengutip angkanya (lihat `Konteks.md`).
- `data/*.csv`: data mentah. Jangan diubah atau ditimpa. Hasil olahan masuk ke `data/processed/`.
- Folder `data/` ikut di-push ke GitHub dan tidak diabaikan `.gitignore`. Jangan menambahkannya kembali ke `.gitignore` tanpa bertanya.
- Ukuran satu file di `data/` harus di bawah 100 MB (batas GitHub). Beri tahu pengguna kalau file di `data/processed/` mendekati batas itu.
- `README.md`: kalau rencana, struktur folder, atau library berubah, sesuaikan juga bagian Cakupan Analisis, Struktur Folder, dan Library di sana.
- Jangan mengerjakan `dashboard/` sebelum pengguna memintanya.

## Aturan data

- **Jangan memakai `btc_1d_data_2018_to_2025.csv` untuk analisis.** Isinya rusak sejak Juli 2025. Data harian dibuat dengan resample dari file `1h` yang sudah dibersihkan.
- Semua waktu dianggap UTC. Sebutkan ini di setiap analisis per jam.
- Jangan mengisi candle yang hilang tanpa memberi tahu pengguna.
- Kalau menemukan masalah data baru, laporkan dan catat di `Konteks.md`.

## Aturan analisis

- Setiap bagian dimulai dari pertanyaan dan ditutup dengan insight yang didukung angka dari output.
- Jalankan kodenya dulu, baru tulis insight. Jangan mengarang atau menebak angka.
- Bedakan korelasi dari sebab-akibat, dan sebutkan keterbatasannya.
- Pola waktu (jam, hari, bulan) harus diuji signifikansinya, dengan koreksi untuk pengujian berganda.
- Backtest memakai sinyal hari ini untuk posisi hari berikutnya, dan memperhitungkan biaya transaksi.
- Volatilitas dan Sharpe disetahunkan dengan 365 hari, karena BTC diperdagangkan setiap hari.

## Gaya kode dan bahasa

- Penjelasan, markdown notebook, komentar, dan label grafik memakai bahasa Indonesia. Istilah teknis umum (return, drawdown, volatility) boleh tetap bahasa Inggris.
- Path relatif dari root proyek, misalnya `data/btc_1h_data_2018_to_2025.csv`.
- Notebook harus bisa dijalankan dari atas ke bawah tanpa error.
- Setiap grafik punya judul, label sumbu, dan satuan. Pakai skala log untuk harga jangka panjang.

## Environment

- Notebook memakai kernel `env_general` (Python 3.12.7).
- `python` bawaan di terminal adalah instalasi lain yang tidak punya matplotlib, seaborn, dan statsmodels. Jangan menyimpulkan library belum terpasang hanya dari situ.
- Tanya dulu sebelum memasang library baru.

## Cara bekerja

- Kerjakan satu bagian rencana per permintaan, lalu berhenti supaya pengguna bisa meninjau.
- Setelah satu bagian selesai, perbarui tabel status dan temuan di `Konteks.md`.
- Kalau ada keputusan yang mengubah arah analisis, tanyakan dulu.

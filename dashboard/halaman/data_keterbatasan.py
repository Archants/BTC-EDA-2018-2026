"""Halaman Data dan Keterbatasan: kekuatan bukti, keterbatasan, lalu sumber dan pembersihan data.

Tanpa kontrol dan grafik. Semua angkanya dikutip dari bagian 0 dan 8 notebook.
"""
import streamlit as st

import tampilan as t

t.pembuka(
    'Hasil ini menggambarkan 2018\u2060–\u20602026, dan belum tentu berulang',
    'Bukti tentang risiko dan keramaian pasar kuat, sedangkan bukti tentang arah harga lemah atau tidak ada. '
    'Datanya sudah diperiksa, tetapi hanya berasal dari satu bursa dan memuat sedikit siklus pasar.')  # \u2060 di judul mencegah rentang tahunnya terpotong ke dua baris


# ---- Kekuatan bukti ----

st.header('Seberapa kuat buktinya?', anchor=False)
st.markdown(
    'Dua belas klaim di bawah dibagi menurut kekuatan buktinya. Bukti disebut kuat kalau polanya jelas dan sulit dijelaskan oleh kebetulan. '
    'Kolom terakhir menunjukkan tempat rinciannya.')

st.subheader('Didukung kuat', anchor=False)
st.markdown('''
| Klaim | Bukti | Rincian |
| :--- | :--- | :--- |
| Kerugian besar dalam sehari jauh lebih sering daripada perkiraan umum | Harga turun lebih dari 10% pada 27 hari, padahal perkiraan distribusi normal (kurva lonceng) hanya 4,82 hari | Notebook bagian&nbsp;3 |
| Volatilitas (besar naik-turunnya harga) 2023–2025 lebih rendah daripada 2018–2022 | 46,25% per tahun, dibandingkan 76,21% | Volatilitas |
| Gejolak datang beruntun | Setelah hari ekstrem (5% hari dengan gerak harga terbesar), peluang besok juga ekstrem 12,00%, dibandingkan 5,01% untuk semua hari | Volatilitas |
| Tekanan beli dan kenaikan harga terjadi pada hari yang sama | Korelasi 0,393 (0 berarti tidak berhubungan, 1 berarti selalu searah) | Aktivitas Pasar |
| Keramaian pasar berbeda menurut jam dan hari | Volume akhir pekan 36,6% lebih rendah daripada hari kerja, dan polanya bertahan di dua periode yang diuji terpisah | Aktivitas Pasar |
''')

st.subheader('Ada, tetapi lemah atau belum pasti', anchor=False)
st.markdown('''
| Klaim | Bukti | Rincian |
| :--- | :--- | :--- |
| Return rata-rata BTC memang di atas nol, bukan karena kebetulan | Return dibagi risikonya (Sharpe) 0,64, tetapi nilai sebenarnya bisa antara −0,04 dan 1,33 | Notebook bagian&nbsp;3 |
| Volatilitas turun sedikit demi sedikit setiap tahun | Satu pergeseran sekitar Oktober 2022 sedikit lebih cocok dengan data | Volatilitas |
| Tekanan beli hari ini mendahului kenaikan harga besok | Hubungannya kecil, dan tidak memperbaiki ramalan saat diuji pada data yang belum dipakai | Aktivitas Pasar |
''')

st.subheader('Tidak terbukti', anchor=False)
st.markdown('''
| Klaim | Bukti | Rincian |
| :--- | :--- | :--- |
| Tren MA200 lebih baik daripada beli sekali | Sharpe-nya lebih tinggi 0,10, tetapi selisih sebenarnya bisa antara −0,44 dan +0,64 | Simulasi Strategi |
| Ada jam atau hari yang menguntungkan | Jam terbaik pada 2018–2022 hanya memberi rata-rata 0,0277% pada 2023–2026, sedangkan biaya beli lalu jual 0,20% | Aktivitas Pasar |
| Hari terbaik cenderung berdekatan dengan hari terburuk | Pola seperti ini bisa muncul secara acak dengan peluang 9,35% | Notebook bagian&nbsp;4 |
| Harga mengikuti halving (jadwal pengurangan pasokan BTC baru) | Hanya ada dua halving dalam data, jadi tidak bisa diuji | Notebook bagian&nbsp;1 |
''')
st.markdown('"Tidak terbukti" tidak berarti terbukti salah. Data yang lebih panjang bisa memberi jawaban berbeda.')


# ---- Keterbatasan ----

st.header('Lima keterbatasan yang paling penting', anchor=False)
st.markdown(
    '- **Siklusnya sedikit.** Hanya ada dua penurunan yang lebih dalam dari 70%, dan 2026 baru berisi 74 hari. '
    'Tanggal mulai juga sangat memengaruhi return: +430,41% sejak 1 Januari 2018 (tanpa biaya), tetapi +873,41% sejak 19 Juli 2018 (biaya 0,1%).\n'
    '- **Datanya dari satu bursa.** Harganya dalam USDT, bukan dolar AS, dan volume Binance tidak mewakili seluruh pasar. '
    'Promo tanpa biaya pada 2022–2023 juga membuat volumenya tidak sebanding dengan tahun lain.\n'
    '- **Banyak pola diuji pada data yang sama.** Makin banyak yang diuji, makin besar peluang ada yang terlihat nyata karena kebetulan. '
    'Hasil ujinya sudah dikoreksi, tetapi hanya di dalam tiap kelompok uji.\n'
    '- **Biaya sebenarnya lebih besar.** Uji strategi hanya menghitung biaya 0,1% per transaksi, tanpa pajak dan selisih harga beli dan jual.\n'
    '- **Hubungan bukan sebab-akibat.** Analisis ini tidak menguji penyebab perubahan harga atau volatilitas. '
    'Batas harinya juga memakai waktu UTC, jadi angka harian bisa sedikit berbeda dengan batas hari lain.')


# ---- Data ----

st.header('Dari mana datanya, dan apa yang dibersihkan?', anchor=False)
st.markdown(
    f'Data berasal dari [dataset Kaggle]({t.URL_DATASET}) yang merekam perdagangan BTC/USDT di Binance, 1 Januari 2018 sampai 15 Maret 2026. '
    'Isinya candle, yaitu ringkasan harga dan volume untuk satu selang waktu. Ada empat file, dan satu di antaranya rusak.')
st.markdown('''
| File | Baris mentah | Candle hilang | Dipakai? |
| :--- | ---: | ---: | :--- |
| 15 menit | 287.085 | 532 | Ya |
| 1 jam | 71.783 | 122 | Ya, juga untuk membentuk data harian |
| 4 jam | 17.961 | 16 | Hanya untuk pemeriksaan silang |
| 1 hari | 2.997 | 0 | Tidak, karena rusak sejak Juli 2025 |
''')
st.markdown(
    '- **File harian diganti.** Sejak Juli 2025 sebagian besar barisnya hanya merekam 1 sampai 2,5 jam pertama setiap hari. '
    'Data harian di dashboard ini dibentuk dari file 1 jam, dan hasilnya 2.996 hari tanpa hari yang kosong.\n'
    '- **Enam baris salinan dihapus.** Baris itu bertanggal Juli 2018, tetapi isinya salinan candle 4 Juli 2025 dengan harga sekitar 107.000 USDT.\n'
    '- **Tiga tanggal kosong diisi.** Baris terakhir di tiga file tidak punya tanggal, dan tanggalnya dicocokkan dengan arsip resmi Binance.\n'
    '- **Candle yang hilang tidak diisi.** Jumlahnya kurang dari 0,2% di setiap file. Tidak ada transaksi yang tercatat pada waktu itu, '
    'jadi mengisinya berarti mengarang harga.')
st.markdown(
    'Setelah dibersihkan, file 15 menit, 1 jam, dan 4 jam cocok satu sama lain hampir 100%. Kecocokan ini menunjukkan datanya konsisten, belum tentu harganya benar, '
    'karena ketiganya berasal dari sumber yang sama. Pencocokan dengan arsip resmi Binance baru dilakukan untuk sebagian data 1 jam.')

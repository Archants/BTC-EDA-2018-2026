"""Cocokkan angka dashboard dengan output btc_fix.ipynb.

Jalankan dari root proyek: python dashboard/periksa_angka.py
Berakhir dengan kode 1 kalau ada angka yang tidak cocok.
"""
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd

import perhitungan as p

PROSES = 4  # simulasi semua tanggal mulai dibagi ke beberapa proses supaya cepat
gagal = []


def cek(nama, hasil, notebook, desimal=2):
    # Cocok kalau hasilnya sama setelah dibulatkan seperti di notebook
    cocok = bool(abs(hasil - notebook) <= 0.5 * 10 ** -desimal + 1e-9)
    print(f"{'OK   ' if cocok else 'GAGAL'} {nama}: {hasil:,.{desimal}f} (notebook {notebook:,.{desimal}f})")
    if not cocok:
        gagal.append(nama)


def pastikan(nama, benar):
    print(f"{'OK   ' if benar else 'GAGAL'} {nama}")
    if not benar:
        gagal.append(nama)


def utc(teks):
    return pd.Timestamp(teks, tz='UTC')


def simulasi_banyak(harga, tanggal_mulai):
    """Nilai setelah 12 dan 36 bulan untuk tiap tanggal mulai, dan apakah semua simulasinya lengkap."""
    hasil, rapi = {12: {}, 36: {}}, True
    for mulai in tanggal_mulai:
        nilai = p.simulasi(harga, mulai)
        rapi &= bool(np.isfinite(nilai.to_numpy()).all() and nilai.index[0] == mulai and len(nilai) == len(harga.loc[mulai:]))
        for bulan in hasil:
            if (akhir := mulai + pd.DateOffset(months=bulan)) <= harga.index[-1]:
                hasil[bulan][mulai] = nilai.loc[akhir]
    return pd.DataFrame(hasil[12]).T, pd.DataFrame(hasil[36]).T, rapi


def periksa():
    harian, fase, pola = p.muat_harian(), p.muat_fase(), p.muat_pola_waktu()
    harga, r, lr = harian['Close'], harian['Return'], harian['Log return']

    print('Data')
    cek('Jumlah hari', len(harian), 2996, 0)
    pastikan('Data berakhir 15 Maret 2026', harga.index[-1] == utc('2026-03-15'))
    lengkap = fase[fase['Status'] == 'Lengkap']
    cek('Fase lengkap', len(lengkap), 42, 0)
    bull, bear = (lengkap.loc[lengkap['Fase'] == jenis, 'Durasi (hari)'] for jenis in ('Bull', 'Bear'))
    cek('Durasi median bull (hari)', bull.median(), 48, 0)
    cek('Durasi median bear (hari)', bear.median(), 49, 0)
    cek('Bull lebih dari 130 hari', (bull > 130).sum(), 6, 0)
    cek('Bear lengkap lebih dari 100 hari', (bear > 100).sum(), 1, 0)
    nomor = p.nomor_fase(harga.index, fase)
    pastikan('Tiap fase berisi hari sebanyak durasinya',
             all((nomor == i).sum() == durasi + (i == 0) for i, durasi in enumerate(fase['Durasi (hari)'])))  # fase pertama ditambah hari pertama data
    cek('Hari di akhir data yang belum masuk fase', (nomor == -1).sum(), 38, 0)

    print('\nReturn dan risiko')
    for n, notebook in [(0, 430.41), (5, 143.70), (10, 30.50), (20, -56.70)]:
        cek(f'Return total tanpa {n} hari terbaik (%)', ((1 + p.tanpa_hari_terbaik(r, n)).prod() - 1) * 100, notebook)
    cek('Return total tanpa 10 hari terburuk (%)', ((1 - p.tanpa_hari_terbaik(-r, 10)).prod() - 1) * 100, 3579.69)
    cek('Nilai akhir dari 1.000 USDT', 1000 * (1 + r).prod(), 5304.12)
    cek('Nilai akhir dari 1.000 USDT tanpa 10 hari terbaik', 1000 * (1 + p.tanpa_hari_terbaik(r, 10)).prod(), 1305.02)
    pastikan('Hari terakhir dari 10 hari terbaik 28 Februari 2022', r.nlargest(10).index.max() == utc('2022-02-28'))
    cek('CAGR (%)', p.hitung_cagr(r) * 100, 22.54)
    cek('Sharpe', p.hitung_sharpe(r), 0.64)
    cek('Drawdown maksimum (%)', harian['Drawdown'].min() * 100, -81.18)
    cek('Drawdown di akhir data (%)', harian['Drawdown'].iloc[-1] * 100, -41.64)
    cek('Hari di bawah puncak (%)', (harian['Drawdown'] < 0).mean() * 100, 97.26)
    cek('Hari lebih dari 50% di bawah puncak (%)', (harian['Drawdown'] < -0.5).mean() * 100, 37.18)
    cek('Drawdown terdalam 2021-2022 (%)', harian['Drawdown']['2021':'2023'].min() * 100, -76.63)
    episode = p.episode_terdalam(harga, harian['Open'].iloc[0])
    cek('Lama puncak sampai pulih (hari)', (episode['Pulih'] - episode['Puncak']).days, 1046, 0)
    pulih = p.waktu_pulih(harga, harian['Open'].iloc[0]).sort_values(ascending=False)
    cek('Waktu pulih terlama (hari)', pulih.iloc[0], 1046, 0)
    cek('Waktu pulih terlama kedua (hari)', pulih.iloc[1], 847, 0)
    pastikan('Penurunan terdalam juga yang paling lama pulih', pulih.index[0] == episode['Pulih'])
    tahunan = p.return_per_tahun(r) * 100
    for tahun, notebook in zip(range(2018, 2027), [-73.00, 94.31, 301.98, 59.79, -64.21, 155.61, 121.31, -6.33, -17.00]):
        cek(f'Return {tahun} (%)', tahunan[tahun], notebook)

    print('\nVolatilitas')
    cek('Gabungan 2018-2022 (%)', p.volatilitas(lr['2018':'2022']) * 100, 76.21)
    cek('Gabungan 2023-2025 (%)', p.volatilitas(lr['2023':'2025']) * 100, 46.25)
    cek('Seluruh periode (%)', p.volatilitas(lr) * 100, 66.47)
    cek('Perubahan 2023-2025 terhadap 2018-2022 (%)', (p.volatilitas(lr['2023':'2025']) / p.volatilitas(lr['2018':'2022']) - 1) * 100, -39.3, 1)
    vol_tahunan = p.volatilitas_per_tahun(lr) * 100
    for tahun, notebook in zip(range(2018, 2027), [84.03, 68.16, 80.95, 80.93, 64.41, 43.57, 52.68, 41.67, 62.26]):
        cek(f'Tahun {tahun} (%)', vol_tahunan[tahun], notebook)
    cek('Rolling 30 hari tertinggi (%)', p.volatilitas_rolling(lr, 30).max() * 100, 211.78)
    cek('Rolling 30 hari di akhir data (%)', p.volatilitas_rolling(lr, 30).iloc[-1] * 100, 49.12)
    rolling_90 = p.volatilitas_rolling(lr, 90) * 100
    cek('Rolling 90 hari tertinggi (%)', rolling_90.max(), 135.06)
    cek('Rolling 90 hari terendah (%)', rolling_90.min(), 27.68)
    cek('Rolling 90 hari di akhir data (%)', rolling_90.iloc[-1], 57.24)
    ewma = p.volatilitas_ewma(lr) * 100
    pastikan('EWMA mulai 31 Maret 2018', ewma.first_valid_index() == utc('2018-03-31'))
    cek('EWMA tertinggi (%)', ewma.max(), 245.90)
    cek('EWMA terendah (%)', ewma.min(), 20.38)
    cek('EWMA median (%)', ewma.median(), 55.99)
    cek('EWMA di akhir data (%)', ewma.iloc[-1], 55.08)
    cek('EWMA pada 11 April 2020 (%)', ewma[utc('2020-04-11')], 127.86)
    pastikan('Puncak EWMA 13 Maret 2020, dan puncak jendela 90 dan 365 hari memuat 12 Maret 2020',
             ewma.idxmax() == utc('2020-03-13')
             and all(0 <= (p.volatilitas_rolling(lr, j).idxmax() - utc('2020-03-12')).days < j for j in (90, 365)))
    cek('Return 12 Maret 2020 (%)', r[utc('2020-03-12')] * 100, -39.50)
    cek('Jumlah hari ekstrem', (lr.abs() >= lr.abs().quantile(0.95)).sum(), 150, 0)
    cek('Batas hari ekstrem, |log return| (%)', lr.abs().quantile(0.95) * 100, 7.31)
    cek('Korelasi return hari ini dan besok', lr.autocorr(1), -0.067, 3)
    semua, setelah = p.peluang_ekstrem(lr)
    cek('Peluang hari ekstrem, semua hari (%)', semua * 100, 5.01)
    cek('Peluang hari ekstrem setelah hari ekstrem (%)', setelah * 100, 12.00)

    print('\nAktivitas pasar')
    cek('Korelasi tekanan beli dan return hari yang sama', harian['Imbalance'].corr(lr), 0.393, 3)
    cek('Korelasi tekanan beli dan return besok', harian['Imbalance'].corr(lr.shift(-1)), 0.022, 3)
    cek('Variasi return hari yang sama yang dijelaskan tekanan beli (%)', harian['Imbalance'].corr(lr) ** 2 * 100, 15.5, 1)
    for nama, perubahan in [('hari yang sama', lr), ('besok', lr.shift(-1))]:
        pastikan(f'Diagram sebar {nama}: 15 hari di luar batas', ((harian['Imbalance'].abs() > 0.20) | (perubahan.abs() > 0.15)).sum() == 15)
    nomor = pd.qcut(harian['Imbalance'], 10, labels=False)
    cek('Hari naik di kelompok tekanan beli terendah (%)', (lr[nomor == 0] > 0).mean() * 100, 17.3, 1)
    cek('Hari naik di kelompok tekanan beli tertinggi (%)', (lr[nomor == 9] > 0).mean() * 100, 79.0, 1)
    volume_relatif = (harian['Volume'] / harian['Volume'].shift(1).rolling(30).median()).dropna()
    nomor, gerak = pd.qcut(volume_relatif, 5, labels=False), lr[volume_relatif.index]
    cek('Median |log return|, seperlima volume terendah (%)', gerak[nomor == 0].abs().median() * 100, 0.60)
    cek('Median |log return|, seperlima volume tertinggi (%)', gerak[nomor == 4].abs().median() * 100, 3.47)
    cek('Hari naik, seperlima volume tertinggi (%)', (gerak[nomor == 4] > 0).mean() * 100, 50.1, 1)
    kotak = pola.set_index(['Hari', 'Jam (UTC)'])['Volume relatif']
    pastikan('Kotak volume tertinggi Selasa 14:00 dan terendah Minggu 05:00',
             kotak.idxmax() == ('Selasa', 14) and kotak.idxmin() == ('Minggu', 5))
    cek('Volume relatif Selasa 14:00', kotak.max(), 1.90)
    cek('Volume relatif Minggu 05:00', kotak.min(), 0.55)
    akhir_pekan = pola['Nomor hari'] >= 5
    cek('Volume akhir pekan terhadap hari kerja (%)',
        (pola.loc[akhir_pekan, 'Volume relatif'].mean() / pola.loc[~akhir_pekan, 'Volume relatif'].mean() - 1) * 100, -37, 0)
    pastikan('Rata-rata return semua kotak di bawah biaya beli lalu jual 20 bps', pola['Rata-rata log return (bps)'].abs().max() < 2 * p.BIAYA * 1e4)
    # Heatmap return tidak ada di notebook, jadi rata-ratanya digabung kembali per jam lalu dicocokkan dengan profil 24 jam
    cek('Jumlah return per jam', pola['Jumlah return'].sum(), 71753, 0)
    berbobot = pola['Rata-rata log return (bps)'] * pola['Jumlah return']
    profil = berbobot.groupby(pola['Jam (UTC)']).sum() / pola['Jumlah return'].groupby(pola['Jam (UTC)']).sum()
    for jam, notebook in [(3, -2.66), (14, -2.64), (21, 3.85), (22, 3.59)]:
        cek(f'Rata-rata log return pukul {jam:02d}:00 (bps)', profil[jam], notebook)

    print('\nSimulasi strategi')
    awal, akhir = p.batas_tanggal_mulai(harga)
    pastikan('Batas tanggal mulai 19 Juli 2018 dan 15 Maret 2025', awal == utc('2018-07-19') and akhir == utc('2025-03-15'))
    ringkas = p.ringkas_simulasi(p.simulasi(harga, awal))
    cek('Beli sekali, nilai akhir (USDT)', ringkas.loc[p.BELI_SEKALI, 'Nilai akhir'], 9734.08)
    cek('Tren MA200, nilai akhir (USDT)', ringkas.loc[p.TREN, 'Nilai akhir'], 9966.82)
    cek('Beli sekali, drawdown maksimum (%)', ringkas.loc[p.BELI_SEKALI, 'Drawdown maksimum'] * 100, -76.63)
    cek('Tren MA200, drawdown maksimum (%)', ringkas.loc[p.TREN, 'Drawdown maksimum'] * 100, -64.04)

    # Semua tanggal mulai: ringkasan yang selalu tampil di samping simulasi. Sekaligus menguji setiap pilihan tanggal
    semua_mulai = harga.loc[awal:akhir].index
    with ProcessPoolExecutor(PROSES) as kolam:
        bagian = list(kolam.map(simulasi_banyak, [harga] * PROSES, [semua_mulai[i::PROSES] for i in range(PROSES)]))
    setelah_12 = pd.concat([b[0] for b in bagian]).sort_index()
    pastikan('Semua tanggal mulai jalan tanpa nilai kosong', all(b[2] for b in bagian))
    cek('Jumlah tanggal mulai', len(setelah_12), 2432, 0)
    setelah_36 = pd.concat([b[1] for b in bagian])
    cek('Jumlah tanggal mulai, 36 bulan', len(setelah_36), 1701, 0)
    menang_36 = setelah_36.idxmax(axis=1).value_counts(normalize=True) * 100
    for nama, porsi in [(p.BELI_SEKALI, 34.7), (p.CICIL, 35.5), (p.TREN, 29.8)]:
        cek(f'{nama}, tertinggi setelah 36 bulan (%)', menang_36[nama], porsi, 1)
    menang = setelah_12.idxmax(axis=1).value_counts(normalize=True) * 100
    for nama, porsi, median, terburuk in [(p.BELI_SEKALI, 63.9, 1590, 238), (p.CICIL, 10.6, 1326, 450), (p.TREN, 25.5, 1407, 359)]:
        cek(f'{nama}, tertinggi setelah 12 bulan (%)', menang[nama], porsi, 1)
        cek(f'{nama}, median setelah 12 bulan (USDT)', setelah_12[nama].median(), median, 0)
        cek(f'{nama}, terburuk setelah 12 bulan (USDT)', setelah_12[nama].min(), terburuk, 0)

    # Contoh di halaman Simulasi Strategi. Nilainya tidak ada di notebook, jadi hanya dicocokkan dengan teks halaman
    for mulai, pemenang, akhir_teks in [('2018-07-19', p.CICIL, 13768), ('2022-11-21', p.BELI_SEKALI, 4605), ('2025-03-15', p.TREN, 991)]:
        akhir_nilai = p.ringkas_simulasi(p.simulasi(harga, utc(mulai)))['Nilai akhir']
        pastikan(f'Contoh mulai {mulai}: {pemenang} tertinggi, {akhir_teks} USDT', akhir_nilai.idxmax() == pemenang and round(akhir_nilai.max()) == akhir_teks)
    pastikan('Pada contoh 15 Maret 2025 ketiganya rugi', akhir_nilai.max() < 1000)

    print('\nMenabung rutin')
    tabungan = p.menabung(harga, harga.index[0])
    kelipatan = tabungan['Nilai'] / tabungan['Setoran']
    cek('Total setoran sejak 1 Januari 2018', tabungan['Setoran'].iloc[-1], 9900, 0)
    cek('Nilai akhir sejak 1 Januari 2018', tabungan['Nilai'].iloc[-1], 46591, 0)
    cek('Nilai akhir / setoran sejak 1 Januari 2018', kelipatan.iloc[-1], 4.71)
    cek('Nilai / setoran terendah', kelipatan.min(), 0.44)
    pastikan('Titik terburuk pada 15 Desember 2018', kelipatan.idxmin() == utc('2018-12-15'))
    for tahun, kali in [(2019, 3.99), (2022, 1.80), (2024, 0.96), (2025, 0.77)]:
        j = p.menabung(harga, utc(f'{tahun}-01-01')).iloc[-1]
        cek(f'Nilai akhir / setoran sejak 1 Januari {tahun}', j['Nilai'] / j['Setoran'], kali)
    # Dinilai sebulan setelah setoran terakhir, jadi setoran yang jatuh pada tanggal penilaian dikeluarkan
    rasio = {12: [], 36: [], 60: []}
    for mulai in harga.index[harga.index <= akhir]:
        j = p.menabung(harga, mulai)
        for bulan in rasio:
            if (nilai_pada := mulai + pd.DateOffset(months=bulan)) <= harga.index[-1]:
                rasio[bulan].append((j.at[nilai_pada, 'Nilai'] - 100 * (1 - p.BIAYA)) / (100 * bulan))
    for bulan, jumlah, rugi, tengah, terburuk in [(12, 2631, 26.2, 1.32, 0.45), (36, 1900, 5.2, 2.14, 0.89), (60, 1170, 0.0, 3.12, 1.54)]:
        x = np.array(rasio[bulan])
        cek(f'{bulan} bulan: jumlah tanggal mulai', len(x), jumlah, 0)
        cek(f'{bulan} bulan: berakhir rugi (%)', (x < 1).mean() * 100, rugi, 1)
        cek(f'{bulan} bulan: nilai tengah (kali setoran)', np.median(x), tengah)
        cek(f'{bulan} bulan: nilai terburuk (kali setoran)', x.min(), terburuk)

    print('\nData dan keterbatasan')
    folder = p.FOLDER_DATA.parent
    for interval, mentah, menit, hilang in [('15m', 287085, 15, 532), ('1h', 71783, 60, 122), ('4h', 17961, 240, 16), ('1d', 2997, 1440, None)]:
        waktu = pd.read_csv(folder / f'btc_{interval}_data_2018_to_2025.csv', usecols=['Open time'])['Open time']
        cek(f'File {interval}: baris mentah', len(waktu), mentah, 0)
        if hilang:
            # Baris terakhir tidak bertanggal, jadi candle terakhirnya ditambahkan.
            ada = pd.to_datetime(waktu.dropna().str.strip(), utc=True).nunique() + 1
            seharusnya = (utc({'15m': '2026-03-15 23:30', '1h': '2026-03-15 22:00', '4h': '2026-03-15 16:00'}[interval]) - harga.index[0]) // pd.Timedelta(minutes=menit) + 1
            cek(f'File {interval}: candle hilang', seharusnya - ada, hilang, 0)
            pastikan(f'File {interval}: candle hilang kurang dari 0,2%', hilang / seharusnya < 0.002)
    cek('Hari dengan kerugian lebih dari 10%', (r < -0.10).sum(), 27, 0)
    cek('Hari di tahun 2026', len(harga['2026']), 74, 0)
    pastikan('Tidak ada hari yang kosong', len(harian) == (harga.index[-1] - harga.index[0]).days + 1)
    puncak = harga.cummax().clip(lower=harian['Open'].iloc[0])
    cek('Penurunan lebih dalam dari 70%', (harian['Drawdown'].groupby(puncak).min() < -0.70).sum(), 2, 0)

    print('\nBatas kontrol')
    pastikan('Setoran 10 dan 10.000 USDT hanya mengubah skala',
             all(np.allclose(p.menabung(harga, harga.index[0], s) / s, tabungan / 100) for s in (10, 10_000)))
    pastikan('Slider 0 sampai 20 hari: return selalu turun',
             bool((np.diff([(1 + p.tanpa_hari_terbaik(r, n)).prod() for n in range(21)]) < 0).all()))
    pastikan('Jendela volatilitas 90 dan 365 hari terisi penuh',
             all(p.volatilitas_rolling(lr, j).notna().sum() == len(lr) - j + 1 for j in (90, 365)))
    pastikan('Modal 100 dan 100.000 USDT hanya mengubah skala',
             all(np.allclose(p.simulasi(harga, awal, m) / m, p.simulasi(harga, awal) / 1000) for m in (100, 100_000)))
    for salah in (awal - pd.Timedelta(days=1), akhir + pd.Timedelta(days=1)):
        try:
            p.simulasi(harga, salah)
            ditolak = False
        except ValueError:
            ditolak = True
        pastikan(f'Tanggal mulai {salah.date()} ditolak', ditolak)

    print(f"\n{'Semua angka cocok.' if not gagal else f'{len(gagal)} pemeriksaan gagal: ' + ', '.join(gagal)}")
    return bool(gagal)


if __name__ == '__main__':
    sys.exit(periksa())

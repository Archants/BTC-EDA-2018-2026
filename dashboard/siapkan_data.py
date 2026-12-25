"""Ringkas data per jam menjadi tabel hari x jam yang kecil untuk dashboard.

Cukup dijalankan sekali dari root proyek: python dashboard/siapkan_data.py
Hasilnya: data/processed/btc_pola_hari_jam.csv (168 baris). Hari dan jam dalam UTC.
"""
import numpy as np
import pandas as pd

from perhitungan import FOLDER_DATA

HARI = ['Senin', 'Selasa', 'Rabu', 'Kamis', 'Jumat', 'Sabtu', 'Minggu']


def buat_pola_waktu(jam):
    waktu = jam.index
    # Volume dibagi rata-rata 168 jam pada minggu yang sama, hanya minggu yang lengkap (sama dengan notebook bagian 6)
    senin = waktu.normalize() - pd.to_timedelta(waktu.day_of_week, unit='D')
    per_minggu = jam['Volume'].groupby(senin)
    volume_relatif = (jam['Volume'] / per_minggu.transform('mean')).where(per_minggu.transform('count') == 168)
    # Return hanya dihitung antar candle yang berurutan, selain itu NaN
    berurutan = waktu.to_series().diff() == pd.Timedelta(hours=1)
    log_return_bps = np.log(jam['Close'] / jam['Close'].shift(1)).where(berurutan) * 1e4

    g = pd.DataFrame({'Volume': volume_relatif, 'Return': log_return_bps}).groupby([waktu.day_of_week, waktu.hour])
    pola = pd.DataFrame({
        'Volume relatif': g['Volume'].mean(),
        'Rata-rata log return (bps)': g['Return'].mean(),
        'Jumlah return': g['Return'].count(),
    }).rename_axis(['Nomor hari', 'Jam (UTC)']).reset_index()
    pola.insert(1, 'Hari', pola['Nomor hari'].map(dict(enumerate(HARI))))
    return pola


if __name__ == '__main__':
    jam = pd.read_csv(FOLDER_DATA / 'btc_1h_clean.csv', parse_dates=['Open time']).set_index('Open time')
    pola = buat_pola_waktu(jam)
    assert len(pola) == 168 and pola.notna().all().all()
    tujuan = FOLDER_DATA / 'btc_pola_hari_jam.csv'
    pola.to_csv(tujuan, index=False)
    print(f'{tujuan.name}: {len(pola)} baris, {tujuan.stat().st_size / 1024:.1f} KB')

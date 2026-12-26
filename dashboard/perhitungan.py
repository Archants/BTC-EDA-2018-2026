"""Fungsi perhitungan untuk dashboard, tanpa kode tampilan.

Rumus dan aturannya sama dengan btc_fix.ipynb. Semua waktu UTC dan harga dalam USDT.
"""
from pathlib import Path

import numpy as np
import pandas as pd

FOLDER_DATA = Path(__file__).resolve().parent.parent / 'data' / 'processed'

HARI_SETAHUN = 365           # BTC diperdagangkan setiap hari
BIAYA = 0.001                # 0,1% setiap kali membeli atau menjual
JENDELA_MA = 200
LAMBDA_EWMA = 0.94            # nilai baku RiskMetrics untuk data harian
CICILAN = 12                 # jumlah cicilan bulanan
BELI_SEKALI, CICIL, TREN = 'Beli sekali', 'Cicil modal 12 bulan', 'Tren MA200'


# ---- Muat data ----

def muat_harian():
    """Data harian ditambah kolom Return, Log return, Drawdown, dan Imbalance."""
    d = pd.read_csv(FOLDER_DATA / 'btc_1d_from_1h.csv', parse_dates=['Open time', 'Close time']).set_index('Open time')
    harga_awal = d['Open'].iloc[0]
    d['Return'] = d['Close'] / d['Close'].shift(1).fillna(harga_awal) - 1  # dasar hari pertama: Open 1 Januari 2018
    d['Log return'] = np.log1p(d['Return'])
    d['Drawdown'] = hitung_drawdown(d['Close'], harga_awal)
    d['Imbalance'] = 2 * d['Taker buy base asset volume'] / d['Volume'] - 1
    return d


def muat_fase():
    """Fase bull dan bear pada ambang 20%. Fase terakhir masih sementara."""
    return pd.read_csv(FOLDER_DATA / 'btc_fase_pasar.csv', parse_dates=['Mulai', 'Akhir', 'Akhir dikonfirmasi'])


def nomor_fase(hari, fase):
    """Baris fase untuk tiap hari, atau -1 kalau belum masuk fase mana pun (sesudah titik terendah sementara di akhir data).

    Aturannya sama dengan notebook: hari t masuk fase dengan Mulai < t <= Akhir. Hari pertama data masuk fase pertama.
    """
    nomor = pd.IntervalIndex.from_arrays(fase['Mulai'], fase['Akhir'], closed='right').get_indexer(hari)
    nomor[hari == fase['Mulai'].iloc[0]] = 0
    return nomor


def muat_pola_waktu():
    """Tabel hari x jam yang dibuat oleh siapkan_data.py."""
    return pd.read_csv(FOLDER_DATA / 'btc_pola_hari_jam.csv')


# ---- Return dan risiko ----

def hitung_drawdown(nilai, nilai_awal):
    """Jarak ke puncak berjalan (0 sampai -1). Puncaknya dimulai dari nilai_awal."""
    return nilai / nilai.cummax().clip(lower=nilai_awal) - 1


def hitung_cagr(r):
    return (1 + r).prod() ** (HARI_SETAHUN / len(r)) - 1


def hitung_sharpe(r):
    return r.mean() / r.std() * np.sqrt(HARI_SETAHUN)


def return_per_tahun(r):
    """Return tiap tahun kalender. Tahun 2026 baru berisi 74 hari."""
    return (1 + r).groupby(r.index.year).prod() - 1


def tanpa_hari_terbaik(r, n):
    """Return harian dengan n hari terbaik dianggap 0, yaitu tidak memegang BTC pada hari itu."""
    r = r.copy()
    r[r.nlargest(n).index] = 0
    return r


def episode_terdalam(harga, nilai_awal):
    """Puncak, lembah, dan tanggal pulih dari drawdown terdalam. Pulih = None kalau belum kembali ke puncak."""
    lembah = hitung_drawdown(harga, nilai_awal).idxmin()
    puncak = harga[:lembah].idxmax()
    sesudah = harga[lembah:]
    pulih = sesudah.index[sesudah >= harga[puncak]]
    return {'Puncak': puncak, 'Lembah': lembah, 'Pulih': pulih[0] if len(pulih) else None}


def waktu_pulih(harga, nilai_awal):
    """Lama pulih tiap episode dalam hari, dari puncak sampai harganya tercapai lagi. Indeksnya tanggal pulih.

    Episode di akhir data yang belum pulih tidak ikut.
    """
    puncak = harga.index[hitung_drawdown(harga, nilai_awal) == 0].to_series()
    jarak = puncak.diff().dt.days
    return jarak[jarak > 1].astype(int)


# ---- Volatilitas ----

def volatilitas(log_return):
    return log_return.std() * np.sqrt(HARI_SETAHUN)


def volatilitas_rolling(log_return, jendela):
    return log_return.rolling(jendela).std() * np.sqrt(HARI_SETAHUN)


def volatilitas_ewma(log_return):
    """Volatilitas EWMA: varians hari ini = 0,94 x varians kemarin + 0,06 x kuadrat return hari ini.

    89 hari pertama dikosongkan karena nilai awalnya belum stabil, jadi mulai 31 Maret 2018 seperti ringkasan di notebook.
    """
    varians = (log_return ** 2).ewm(alpha=1 - LAMBDA_EWMA, adjust=False, min_periods=90).mean()
    return np.sqrt(varians * HARI_SETAHUN)


def volatilitas_per_tahun(log_return):
    return log_return.groupby(log_return.index.year).std() * np.sqrt(HARI_SETAHUN)


def peluang_ekstrem(log_return):
    """Peluang hari ekstrem (5% |log return| terbesar): semua hari, dan sehari setelah hari ekstrem."""
    ekstrem = log_return.abs() >= log_return.abs().quantile(0.95)
    besok = ekstrem.to_numpy()[1:]
    return ekstrem.mean(), besok[ekstrem.to_numpy()[:-1]].mean()


# ---- Simulasi strategi ----

def batas_tanggal_mulai(harga):
    """Tanggal mulai pertama (MA200 pertama tersedia) dan terakhir (simulasi masih berisi 12 bulan)."""
    return harga.rolling(JENDELA_MA).mean().first_valid_index(), harga.index[-1] - pd.DateOffset(months=12)


def sinyal_ma200(harga):
    """Benar kalau harga di atas rata-rata 200 hari terakhir."""
    return harga > harga.rolling(JENDELA_MA).mean()


def _jalankan_sinyal(harga, sinyal, mulai, modal, biaya):
    # Sinyal diketahui saat Close, jadi posisi hari ini = sinyal kemarin. Modal berupa kas sampai tanggal mulai
    posisi = sinyal.shift(1).loc[mulai:].iloc[1:]
    transaksi = posisi.diff().abs()
    transaksi.iloc[0] = posisi.iloc[0]
    faktor = (1 - biaya * transaksi) * (1 + posisi * harga.pct_change().loc[posisi.index])
    return modal * faktor.cumprod()


def _jalankan_cicilan(harga, mulai, modal, biaya):
    # Cicilan pertama dibeli pada tanggal mulai, lalu sebulan sekali. Sisa modal berupa kas tanpa bunga
    tanggal = [mulai + pd.DateOffset(months=k) for k in range(CICILAN)]
    cicilan = modal / CICILAN
    hari = harga.loc[mulai:].index
    # Dua cicilan tidak pernah jatuh pada tanggal yang sama, jadi reindex aman
    btc = (cicilan * (1 - biaya) / harga.loc[tanggal]).reindex(hari, fill_value=0).cumsum()
    kas = modal - pd.Series(cicilan, index=tanggal).reindex(hari, fill_value=0).cumsum()
    return (btc * harga.loc[mulai:] + kas).iloc[1:]


def simulasi(harga, mulai, modal=1000, biaya=BIAYA):
    """Nilai modal harian ketiga strategi, dari tanggal mulai sampai akhir data.

    Transaksi terjadi di Close dan kas tidak berbunga. BTC di akhir data tidak dijual.
    Baris pertama adalah modal sebelum transaksi apa pun.
    """
    awal, akhir = batas_tanggal_mulai(harga)
    if not awal <= mulai <= akhir:
        raise ValueError(f'Tanggal mulai harus antara {awal.date()} dan {akhir.date()}')
    nilai = pd.DataFrame({
        BELI_SEKALI: _jalankan_sinyal(harga, pd.Series(1.0, index=harga.index), mulai, modal, biaya),
        CICIL: _jalankan_cicilan(harga, mulai, modal, biaya),
        TREN: _jalankan_sinyal(harga, sinyal_ma200(harga).astype(float), mulai, modal, biaya),
    })
    nilai.loc[mulai] = float(modal)
    return nilai.sort_index()


def menabung(harga, mulai, setoran=100, biaya=BIAYA):
    """Nilai tabungan dan total setoran harian, dari tanggal mulai sampai akhir data.

    Uang baru disetor sebulan sekali sejak tanggal mulai, langsung dibelikan BTC di Close, dan tidak pernah dijual.
    """
    akhir = harga.index[-1]
    if not harga.index[0] <= mulai <= akhir:
        raise ValueError(f'Tanggal mulai harus antara {harga.index[0].date()} dan {akhir.date()}')
    bulan = (akhir.year - mulai.year) * 12 + akhir.month - mulai.month + 1
    tanggal = [hari for k in range(bulan) if (hari := mulai + pd.DateOffset(months=k)) <= akhir]
    hari = harga.loc[mulai:].index
    btc = (setoran * (1 - biaya) / harga.loc[tanggal]).reindex(hari, fill_value=0).cumsum()
    total = pd.Series(setoran, index=tanggal).reindex(hari, fill_value=0).cumsum()
    return pd.DataFrame({'Nilai': btc * harga.loc[hari], 'Setoran': total})


def ringkas_simulasi(nilai):
    """Nilai akhir, return total, dan drawdown maksimum tiap strategi."""
    modal = nilai.iloc[0]
    return pd.DataFrame({
        'Nilai akhir': nilai.iloc[-1],
        'Return total': nilai.iloc[-1] / modal - 1,
        'Drawdown maksimum': nilai.apply(lambda n: hitung_drawdown(n, n.iloc[0]).min()),
    })

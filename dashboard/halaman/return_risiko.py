"""Halaman Return dan Risiko: fase pasar, return per tahun, tanpa N hari terbaik, dan drawdown."""
import numpy as np
import plotly.graph_objects as go
import streamlit as st

import perhitungan as p
import tampilan as t

harian, fase = t.data_harian(), t.data_fase()
harga, r, drawdown = harian['Close'], harian['Return'], harian['Drawdown']
harga_awal = harian['Open'].iloc[0]
MODAL = 1000

t.pembuka(
    'Return bergantung pada segelintir hari, dan pemulihannya bisa hampir 3 tahun',
    'Harga BTC naik 430,41% sejak 1 Januari 2018. Tanpa 10 hari terbaiknya, kenaikan itu tinggal 30,50%. '
    'Return berarti persentase perubahan harga, dan di halaman ini dihitung tanpa biaya transaksi.')


# ---- Fase bull dan bear ----

def grafik_fase():
    fig = go.Figure()
    # Satu trace per jenis fase, berisi satu kotak latar untuk tiap fase. Fase sementara di akhir data diberi garis miring
    sementara = fase['Status'].str.startswith('Sementara')
    bawah, atas = t.BATAS_HARGA
    for nama, pilih, warna, pola in [
            ('Bull (naik)', fase['Fase'] == 'Bull', 'bull', ''),
            ('Bear (turun)', ~sementara & (fase['Fase'] == 'Bear'), 'bear', ''),
            ('Bear sementara', sementara, 'bear', '/')]:
        x, y = [], []
        for f in fase[pilih].itertuples():
            x += [f.Mulai, f.Akhir, f.Akhir, f.Mulai, None]
            y += [bawah, bawah, atas, atas, None]
        latar = t.transparan(t.WARNA[warna], 0.3)
        # Pola garis memakai warna sendiri, jadi warna isinya tidak dipakai
        isi = dict(fillpattern=dict(shape=pola, fgcolor=t.transparan(t.WARNA[warna], 0.55), bgcolor='rgba(0,0,0,0)', size=7)) if pola else {}
        fig.add_scatter(x=x, y=y, name=nama, mode='lines', line=dict(width=0, color=latar), fill='toself', fillcolor=latar,
                        hoverinfo='skip', **isi)
    fig.add_scatter(x=harga.index, y=harga, name='Harga BTC', mode='lines', line=dict(color=t.WARNA['btc'], width=1.4), hoverinfo='none')

    keterangan = [f"{f.Fase} {t.persen(f.Perubahan, 1, tanda=True)} dalam {f.Durasi} hari{'' if f.Status == 'Lengkap' else ' (belum lengkap)'}"
                  for f in fase.assign(Perubahan=fase['Perubahan (%)'] / 100, Durasi=fase['Durasi (hari)']).itertuples()]
    keterangan.append('Belum masuk fase mana pun')  # dipakai oleh nomor -1
    t.kotak_keterangan(fig, harga.index, t.letak_log(harga, t.BATAS_HARGA),
                       [f'{t.tanggal(hari)}<br><b>{t.angka(h, 0)} USDT</b><br>{keterangan[n]}'
                        for hari, h, n in zip(harga.index, harga, p.nomor_fase(harga.index, fase))])
    t.sumbu_harga(fig)
    t.sumbu_tanggal(fig)
    return fig


t.grafik(grafik_fase(), 'Fase naik dan turun silih berganti, biasanya setelah sekitar 7 minggu',
         'Grafik garis harga penutupan harian BTC/USDT dari 2018 sampai 2026 dalam skala log, dengan latar hijau untuk fase bull dan merah untuk fase bear. '
         'Ada 44 fase, dan yang terakhir adalah bear sementara sejak 6 Oktober 2025.', 'fase')
st.markdown(
    '**Bull** adalah fase saat harga naik minimal 20% dari titik terendahnya, dan **bear** saat harga turun minimal 20% dari puncaknya. '
    'Separuh fase bull selesai dalam 48 hari dan separuh fase bear dalam 49 hari. Bedanya ada di fase yang panjang: '
    'enam bull berlangsung lebih dari 130 hari, sedangkan hanya satu bear lengkap yang melebihi 100 hari.')
st.markdown(
    'Pergantian fase baru bisa dipastikan setelah harga berbalik 20%, jadi latar warna ini tidak bisa dipakai sebagai sinyal. '
    'Bear terakhir masih sementara, karena titik terendahnya (5 Februari 2026) belum terkonfirmasi.')


# ---- Return per tahun ----

def grafik_tahunan():
    tahunan = p.return_per_tahun(r) * 100
    akhir = harga.groupby(harga.index.year).last()
    awal = akhir.shift(1).fillna(harga_awal)
    berjalan = tahunan.index == harga.index[-1].year
    x = tahunan.index.astype(str)
    warna = np.where(tahunan > 0, t.WARNA['naik'], t.WARNA['turun'])
    fig = go.Figure()
    for nama, pilih, pola in [('Tahun penuh', ~berjalan, {}),
                              ('Tahun berjalan, sampai 15 Maret 2026', berjalan, dict(shape='/', fgcolor=t.WARNA['turun'], bgcolor='#ffffff', size=7))]:
        fig.add_bar(x=x[pilih], y=tahunan[pilih], name=nama, width=0.62, showlegend=bool(pola), hoverinfo='none',
                    text=[t.persen(nilai / 100, 0, tanda=True) for nilai in tahunan[pilih]], textposition='outside', constraintext='none',
                    cliponaxis=False, textfont=dict(size=14, weight=600),
                    marker=dict(color=warna[pilih], line=dict(color=warna[pilih], width=1.5), pattern=pola))
    bawah, atas = -110, 350
    t.kotak_keterangan(fig, x, (tahunan - bawah) / (atas - bawah),
                       [f"{tahun}{' (sampai 15 Maret)' if b else ''}<br><b>{t.persen(nilai / 100, tanda=True)}</b><br>"
                        f'{t.angka(a, 0)} menjadi {t.angka(z, 0)} USDT'
                        for tahun, b, nilai, a, z in zip(tahunan.index, berjalan, tahunan, awal, akhir)])
    fig.update_layout(dragmode=False, barmode='overlay', showlegend=True, yaxis=dict(title_text='Return (%)', range=[bawah, atas], fixedrange=True, tickvals=[-100, 0, 100, 200, 300],
                                                 ticksuffix='%'))
    fig.update_xaxes(title_text='Tahun kalender (UTC)', type='category', fixedrange=True, autotickangles=[0, 60, 90])  # miring di layar ponsel
    fig.add_hline(y=0, line=dict(color=t.WARNA['acuan'], width=1))
    return fig


t.grafik(grafik_tahunan(), 'Lima dari delapan tahun penuh ditutup naik, tetapi hasilnya sangat berbeda-beda',
         'Grafik batang return BTC per tahun: 2018 −73%, 2019 +94%, 2020 +302%, 2021 +60%, 2022 −64%, 2023 +156%, 2024 +121%, 2025 −6%, '
         'dan 2026 sampai 15 Maret −17%.', 'tahunan')
st.markdown(
    'Return tahun penuh berkisar dari −73,00% (2018) sampai +301,98% (2020), jadi hasil satu tahun tidak bisa dipakai untuk memperkirakan tahun berikutnya. '
    'Batang 2026 bergaris karena baru berisi 74 hari, sehingga tidak sebanding dengan tahun penuh.')


# ---- Tanpa N hari terbaik ----

def grafik_tanpa_terbaik(n):
    semua = MODAL * (1 + r).cumprod()
    tanpa = MODAL * (1 + p.tanpa_hari_terbaik(r, n)).cumprod()
    dibuang = r.nlargest(n).sort_index()
    batas = (90, 14_000)  # cukup untuk semua pilihan slider, supaya sumbunya tidak ikut berubah
    fig = go.Figure()
    fig.add_scatter(x=semua.index, y=semua, name='Semua hari', mode='lines', line=dict(color=t.WARNA['btc'], width=1.4), hoverinfo='none')
    if n:
        fig.add_scatter(x=tanpa.index, y=tanpa, name=f'Tanpa {n} hari terbaik', mode='lines', line=dict(color=t.WARNA['teks'], width=1.4),
                        hoverinfo='none')
        fig.add_scatter(x=dibuang.index, y=semua[dibuang.index], name='Hari yang dibuang', mode='markers', hoverinfo='skip',
                        marker=dict(size=9, color='#ffffff', line=dict(color=t.WARNA['btc'], width=2)))
    # Kotaknya di atas garis teratas, atau di bawah garis terbawah kalau ruang di atas sudah sempit, supaya kedua garis tetap terlihat
    jarak, atas = 0.18, t.letak_log(semua, batas)
    t.kotak_keterangan(fig, semua.index, (atas + 2 * jarak).where(atas < 0.7, t.letak_log(tanpa, batas)),
                       [f'{t.tanggal(hari)}<br>Semua hari: <b>{t.angka(a, 0)} USDT</b>'
                        + (f'<br>Tanpa {n} hari terbaik: <b>{t.angka(b, 0)} USDT</b>' if n else '')
                        + (f'<br>Hari yang dibuang: {t.persen(dibuang[hari], tanda=True)}' if hari in dibuang.index else '')
                        for hari, a, b in zip(semua.index, semua, tanpa)], jarak)
    t.sumbu_log(fig, f'Nilai dari {t.angka(MODAL, 0)} USDT (skala log)', batas, [100, 200, 500, 1000, 2000, 5000, 10_000])
    t.sumbu_tanggal(fig)
    # Rentang ditetapkan karena titik penanda membuat Plotly menambah ruang kosong di tepi.
    fig.update_xaxes(range=[semua.index[0], semua.index[-1]])
    return fig


@st.fragment
def bagian_hari_terbaik():
    st.subheader('Tanpa 10 hari terbaik, return +430,41% tinggal +30,50%', anchor=False)
    n = st.slider('Jumlah hari terbaik yang dibuang', 0, 20, 10, width=460)
    tanpa = (1 + p.tanpa_hari_terbaik(r, n)).prod()
    semua = (1 + r).prod()
    t.angka_kunci([
        ('Semua hari', t.persen(semua - 1, tanda=True), f'{t.angka(MODAL, 0)} USDT menjadi {t.angka(MODAL * semua, 0)} USDT sejak 1 Januari 2018'),
        (f'Tanpa {n} hari terbaik', t.persen(tanpa - 1, tanda=True), f'{t.angka(MODAL, 0)} USDT menjadi {t.angka(MODAL * tanpa, 0)} USDT'),
        ('Porsi hari yang dibuang', t.persen(n / len(r)), f'{n} dari {t.angka(len(r), 0)} hari'),
    ])
    t.grafik(grafik_tanpa_terbaik(n), None,
             f'Grafik garis nilai 1.000 USDT sejak 1 Januari 2018 dalam skala log. Semua hari: {t.angka(MODAL * semua, 0)} USDT. '
             f'Tanpa {n} hari terbaik: {t.angka(MODAL * tanpa, 0)} USDT.', 'hari_terbaik')


bagian_hari_terbaik()
st.markdown(
    'Hari yang dibuang dihitung seolah-olah BTC tidak dipegang pada hari itu. Sepuluh hari terbaik semuanya terjadi sebelum Maret 2022, '
    'dan kalau 20 hari dibuang, hasilnya berubah menjadi rugi 56,70%.')
st.markdown(
    'Ini eksperimen pikiran, bukan strategi, karena hari terbaik baru diketahui setelah terjadi. '
    'Hari terburuk juga sama pentingnya: tanpa 10 hari terburuk, return-nya menjadi +3.579,69%.')


# ---- Drawdown ----

def grafik_drawdown():
    bawah, atas = -1.04, 0.02
    fig = go.Figure(go.Scatter(
        x=drawdown.index, y=drawdown, mode='lines', line=dict(color=t.WARNA['turun'], width=1.2), hoverinfo='none', showlegend=False, fill='tozeroy',
        # Makin pekat kalau penurunannya makin dalam, sama seperti arsiran di grafik harga halaman Ringkasan
        fillgradient=dict(type='vertical', start=drawdown.min(), stop=0,
                          colorscale=[(0, t.transparan(t.WARNA['turun'], 0.75)), (1, t.transparan(t.WARNA['turun'], 0.08))])))
    t.kotak_keterangan(fig, drawdown.index, (drawdown - bawah) / (atas - bawah),
                       [f'{t.tanggal(hari)}<br><b>{t.persen(d)}</b> dari puncak<br>'
                        + (f'Perlu naik {t.persen(1 / (1 + d) - 1)} untuk kembali' if d < 0 else 'Harga di puncak baru')
                        for hari, d in drawdown.items()])

    pulih = p.waktu_pulih(harga, harga_awal).nlargest(2)
    for i, (hari_pulih, lama) in enumerate(pulih.items()):
        lembah = drawdown[:hari_pulih].iloc[-lama:].idxmin()
        fig.add_annotation(x=lembah, y=drawdown[lembah], text=f'{t.persen(drawdown[lembah])}<br>Waktu pulih<br>{t.angka(lama, 0)} hari',
                           showarrow=False, yanchor='top', yshift=-2, font=dict(size=14, weight=600))
    fig.add_annotation(x=drawdown.index[-1], y=drawdown.iloc[-40:].min(), text=f'{t.persen(drawdown.iloc[-1])}<br>akhir data', showarrow=False,
                       xanchor='right', align='right', yanchor='top', yshift=-2, font=dict(size=14, weight=600))
    fig.update_layout(yaxis=dict(title_text='Jarak dari puncak (%)', range=[bawah, atas], fixedrange=True, tickvals=[0, -0.2, -0.4, -0.6, -0.8, -1],
                                 tickformat='.0%'))
    t.sumbu_tanggal(fig)
    return fig


t.grafik(grafik_drawdown(), 'Dua penurunan terdalam butuh lebih dari 2 tahun untuk pulih',
         'Grafik area jarak harga BTC dari puncak sebelumnya, 2018 sampai 2026. Penurunan terdalam 81,18% pada 15 Desember 2018 dengan waktu pulih 1.046 hari, '
         'lalu 76,63% pada 21 November 2022 dengan waktu pulih 847 hari. Data berakhir 41,64% di bawah puncak.', 'drawdown')
st.markdown(
    '**Drawdown** adalah jarak harga dari puncak tertinggi sebelumnya, dan **waktu pulih** dihitung dari puncak itu sampai harganya tercapai lagi. '
    'Pada 37,18% hari, harga berada lebih dari 50% di bawah puncaknya.')
st.markdown(
    'Penurunan yang dalam butuh kenaikan yang jauh lebih besar untuk kembali. Setelah turun 50%, harga harus naik 100%.')


st.header('Sebelum memakai hasil ini', anchor=False)
st.markdown(
    'Hasilnya bergantung pada tanggal awal dan akhir data, dan delapan tahun hanya memuat sedikit siklus besar. '
    'Jumlah dan lama fase juga bergantung pada batas 20%: dengan batas 30%, fase lengkapnya hanya 17, bukan 42. '
    'Drawdown memakai harga penutupan harian, jadi penurunan di dalam satu hari bisa lebih dalam.')
st.page_link('halaman/data_keterbatasan.py', label='Buka Data dan Keterbatasan')

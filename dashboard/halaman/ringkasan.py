"""Halaman Ringkasan: angka kunci, grafik harga, dan lima temuan utama."""
import numpy as np
import plotly.graph_objects as go
import streamlit as st

import perhitungan as p
import tampilan as t

harian = t.data_harian()
harga, r = harian['Close'], harian['Return']
harga_awal = harian['Open'].iloc[0]
episode = p.episode_terdalam(harga, harga_awal)  # sekaligus yang paling lama pulih, dipastikan di periksa_angka.py
waktu_pulih = f"{t.angka(p.waktu_pulih(harga, harga_awal).max(), 0)} hari"

t.pembuka(
    'Bitcoin memberi return besar, tetapi harganya pernah turun 81% dan butuh hampir 3 tahun untuk pulih',
    'Dari data 2018–2026, tidak ada cara yang terbukti bisa meramal arah harga berikutnya. '
    'Halaman ini merangkum hasilnya, dan buktinya ada di halaman lain.')

t.angka_kunci([
    ('Return total', t.persen((1 + r).prod() - 1, tanda=True),
     f'{t.tanggal(harga.index[0])} sampai {t.tanggal(harga.index[-1])}, tanpa biaya transaksi'),
    ('Return per tahun (CAGR)', t.persen(p.hitung_cagr(r), tanda=True),
     'Kenaikan per tahun kalau harga naik dengan laju tetap sampai mencapai return total itu'),
    ('Penurunan terdalam (drawdown)', t.persen(harian['Drawdown'].min()),
     f"Dari puncak ke titik terendah, {t.tanggal(episode['Puncak'])} sampai {t.tanggal(episode['Lembah'])}"),
    ('Waktu pulih terlama', waktu_pulih,
     f"Dari puncak {t.tanggal(episode['Puncak'])} sampai harga itu tercapai lagi pada {t.tanggal(episode['Pulih'])}"),
])


def grafik_harga():
    puncak = harga.cummax().clip(lower=harga_awal)
    fig = go.Figure()
    dd = harian['Drawdown']
    # Satu arsiran per periode penurunan: memudar ke arah puncak, dan makin pekat kalau penurunannya makin dalam
    di_bawah = dd < 0
    for _, hari in harga.index[di_bawah].groupby((~di_bawah).cumsum()[di_bawah]).items():
        i, j = harga.index.get_loc(hari[0]), harga.index.get_loc(hari[-1])
        x = harga.index[max(i - 1, 0):j + 2]  # dari hari puncak sampai hari pulih
        puncak_lama = puncak.iloc[i]
        pekat = 0.10 + 0.65 * dd[hari].min() / dd.min()
        fig.add_scatter(x=[*x, x[-1], x[0]], y=[*harga[x].clip(upper=puncak_lama), puncak_lama, puncak_lama], mode='lines', line_width=0,
                        fill='toself', fillgradient=dict(type='vertical', colorscale=[(0, f'rgba(214,10,34,{pekat:.2f})'), (1, 'rgba(214,10,34,0.08)')]),
                        showlegend=False, hoverinfo='skip')
    # Hanya digambar saat harga di bawahnya, supaya tidak tembus di belakang garis harga yang sedikit transparan
    fig.add_scatter(x=puncak.index, y=puncak.where(di_bawah | di_bawah.shift(-1, fill_value=False)), name='Puncak sebelumnya', mode='lines',
                    line=dict(color=t.WARNA['teks_kedua'], width=1.3, dash='5px,3px'), hoverinfo='skip')
    fig.add_scatter(x=harga.index, y=harga, name='Harga BTC', mode='lines', line=dict(color=t.WARNA['btc'], width=1.2), opacity=0.7,
                    hoverinfo='none')
    bawah, atas = np.log10(2300), np.log10(150_000)  # batas sumbu Y dalam skala log
    t.kotak_keterangan(fig, harga.index, (np.log10(harga) - bawah) / (atas - bawah),
                       [f'{t.tanggal(hari)}<br><b>{t.angka(h, 0)} USDT</b><br>Dari puncak: {t.persen(d)}'
                        for hari, h, d in zip(harga.index, harga, harian['Drawdown'])])

    def label(x, y, teks, **posisi):
        fig.add_annotation(x=x, y=np.log10(y), text=teks, showarrow=False, font=dict(size=14, weight=600), **posisi)

    label(episode['Puncak'], harga[episode['Puncak']], f'Waktu pulih<br>{waktu_pulih}', xanchor='left', align='left', yanchor='bottom', yshift=2)
    label(episode['Lembah'], harga[episode['Lembah']], t.persen(harian['Drawdown'].min()), yanchor='top', yshift=-4)
    label(harga.index[-1], harga.iloc[-1], t.persen(harian['Drawdown'].iloc[-1]), xanchor='right', yanchor='top', yshift=-22)

    fig.update_layout(yaxis=dict(title_text='Harga (USDT, skala log)', type='log', range=[bawah, atas], fixedrange=True,
                                 tickvals=[3_000, 5_000, 10_000, 20_000, 50_000, 100_000], tickformat=',.0f'))
    t.sumbu_tanggal(fig)
    return fig


t.grafik(grafik_harga(), 'Hampir setiap hari, harga berada di bawah puncak sebelumnya',
         'Grafik garis harga penutupan harian BTC/USDT dari 2018 sampai 2026 dalam skala log, dengan arsiran antara harga dan puncak sebelumnya. '
         'Penurunan terdalam 81,18% pada 15 Desember 2018, dan harga pulih 1.046 hari setelah puncaknya.', 'harga')
st.markdown(
    f"Harga berada di bawah puncak sebelumnya pada {t.persen((harian['Drawdown'] < 0).mean())} hari, dan data berakhir saat harganya "
    f"{t.persen(-harian['Drawdown'].iloc[-1])} di bawah puncak {t.tanggal(harga.idxmax())}. "
    'Pada skala log, jarak yang sama berarti persentase perubahan yang sama. '
    'Seret mendatar di grafik untuk memperbesar satu periode, lalu klik dua kali untuk kembali.')

st.header('Lima temuan utama', anchor=False)

# Teks temuan sengaja tetap. Angkanya dicocokkan dengan notebook oleh periksa_angka.py atau dikutip dari hasil ujinya
TEMUAN = [
    ('Return bergantung pada segelintir hari',
     'Tanpa 10 hari terbaik dari 2.996 hari, return +430,41% sejak 1 Januari 2018 tinggal +30,50%. '
     'Hari-hari itu baru diketahui setelah terjadi.',
     'return_risiko', 'Return dan Risiko'),
    ('Harga pernah turun 81%, dan butuh hampir 3 tahun untuk pulih',
     'Harga turun 81,18% dari puncaknya pada 2018. Butuh 1.046 hari sejak puncak itu untuk kembali, yang terlama dalam data ini. '
     'Pada 2021–2022 harga turun lagi 76,63%, dan butuh 847 hari.',
     'return_risiko', 'Return dan Risiko'),
    ('Pasar lebih tenang pada 2023–2025, tetapi gejolak tetap datang beruntun',
     'Volatilitas, yaitu besar naik-turunnya harga, turun dari 76,21% per tahun (2018–2022) menjadi 46,25% (2023–2025). '
     'Namun setelah hari yang ekstrem, peluang besok juga ekstrem 12,00%, dibandingkan 5,01% untuk semua hari.',
     'volatilitas', 'Volatilitas'),
    ('Volume, tekanan beli, dan waktu menunjukkan kapan pasar ramai, bukan ke mana harga bergerak',
     'Tekanan beli naik bersama harga pada hari yang sama (korelasi 0,393), tetapi hampir tidak berhubungan dengan harga besok (0,022). '
     'Korelasi 0 berarti tidak ada hubungan, dan 1 berarti selalu searah.',
     'aktivitas_pasar', 'Aktivitas Pasar'),
    ('Tidak ada strategi yang terbukti paling baik',
     'Strategi tren MA200 hanya memegang BTC saat harga di atas rata-rata 200 hari. Penurunan terdalamnya lebih ringan daripada beli sekali '
     '(−64,04% dan −76,63%, sejak 19 Juli 2018 dengan biaya 0,1%), tetapi imbal hasil terhadap risikonya tidak terbukti lebih baik.',
     'simulasi_strategi', 'Simulasi Strategi'),
]
for judul, bukti, berkas, nama_halaman in TEMUAN:
    kiri, kanan = st.columns([2, 3], gap='large')
    kiri.subheader(judul, anchor=False)
    kanan.markdown(bukti)
    kanan.page_link(f'halaman/{berkas}.py', label=f'Buka {nama_halaman}')

st.header('Sebelum memakai hasil ini', anchor=False)
st.markdown(
    'Hasilnya menggambarkan apa yang terjadi pada 2018–2026 dan belum tentu berulang. Datanya berasal dari satu bursa, '
    'dan periodenya hanya memuat dua penurunan yang lebih dalam dari 70%.')
st.page_link('halaman/data_keterbatasan.py', label='Buka Data dan Keterbatasan')

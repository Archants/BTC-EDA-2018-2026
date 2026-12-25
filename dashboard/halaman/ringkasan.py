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

def grafik_harga():
    puncak = harga.cummax().clip(lower=harga_awal)
    fig = go.Figure()
    # Garis tak terlihat ini menjadi batas bawah arsiran, supaya garis harga tetap digambar paling atas
    fig.add_scatter(x=harga.index, y=harga, mode='lines', line_width=0, showlegend=False, hoverinfo='skip')
    fig.add_scatter(x=puncak.index, y=puncak, name='Penurunan dari puncak sebelumnya', mode='lines',
                    line=dict(color=t.WARNA['acuan'], width=1.2), fill='tonexty', fillcolor='rgba(217,64,95,0.30)', hoverinfo='skip')
    fig.add_scatter(x=harga.index, y=harga, name='Harga BTC', mode='lines', line=dict(color=t.WARNA['btc'], width=2),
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


with st.container(key='utama'):
    with t.panel('angka'):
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
    with t.panel('harga'):
        t.grafik(grafik_harga(), 'Hampir setiap hari, harga berada di bawah puncak sebelumnya',
                 'Grafik garis harga penutupan harian BTC/USDT dari 2018 sampai 2026 dalam skala log, dengan arsiran antara harga dan puncak '
                 'sebelumnya. Penurunan terdalam 81,18% pada 15 Desember 2018, dan harga pulih 1.046 hari setelah puncaknya.', 'harga')
        st.markdown(
            f"Harga berada di bawah puncak sebelumnya pada {t.persen((harian['Drawdown'] < 0).mean())} hari, dan data berakhir saat harganya "
            f"{t.persen(-harian['Drawdown'].iloc[-1])} di bawah puncak {t.tanggal(harga.idxmax())}. "
            'Seret mendatar di grafik untuk memperbesar satu periode, lalu klik dua kali untuk kembali.')

st.header('Lima temuan utama', anchor=False)

# Teks temuan sengaja tetap. Angkanya dicocokkan dengan notebook oleh periksa_angka.py atau dikutip dari hasil ujinya
log_return, tekanan_beli = harian['Log return'], harian['Imbalance']
return_total = [(1 + p.tanpa_hari_terbaik(r, n)).prod() - 1 for n in (0, 10)]
pulih = p.waktu_pulih(harga, harga_awal).nlargest(2)
volatilitas = [p.volatilitas(log_return[awal:akhir]) for awal, akhir in (('2018', '2022'), ('2023', '2025'))]
korelasi = [tekanan_beli.corr(log_return), tekanan_beli.corr(log_return.shift(-1))]

with st.container(key='susunan'):
    with t.panel('hari_terbaik'):
        st.subheader('Return bergantung pada segelintir hari', anchor=False)
        t.batang_banding([('Semua 2.996 hari', return_total[0], t.persen(return_total[0], tanda=True)),
                          ('Tanpa 10 hari terbaik', return_total[1], t.persen(return_total[1], tanda=True))], 'btc')
        st.markdown('Return sejak 1 Januari 2018, tanpa biaya. Hari-hari terbaik itu baru diketahui setelah terjadi.')
        st.page_link('halaman/return_risiko.py', label='Buka Return dan Risiko')

    with t.panel('waktu_pulih'):
        st.subheader('Harga pernah turun 81%, dan butuh hampir 3 tahun untuk pulih', anchor=False)
        t.batang_banding([('Penurunan 2018 (−81,18%)', pulih.iloc[0], f'{t.angka(pulih.iloc[0], 0)} hari'),
                          ('Penurunan 2021–2022 (−76,63%)', pulih.iloc[1], f'{t.angka(pulih.iloc[1], 0)} hari')], 'turun')
        st.markdown('Waktu pulih dihitung dari puncak sampai harga itu tercapai lagi. Dua ini yang terlama dalam data.')
        st.page_link('halaman/return_risiko.py', label='Buka Return dan Risiko')

    with t.panel('volatilitas'):
        st.subheader('Pasar lebih tenang pada 2023–2025, tetapi gejolak tetap datang beruntun', anchor=False)
        t.batang_banding([('Volatilitas 2018–2022', volatilitas[0], t.persen(volatilitas[0])),
                          ('Volatilitas 2023–2025', volatilitas[1], t.persen(volatilitas[1]))], 'volatilitas')
        st.markdown('Volatilitas adalah besar naik-turunnya harga per tahun. Setelah hari yang ekstrem, peluang besok juga ekstrem 12,00%, '
                    'dibandingkan 5,01% untuk semua hari.')
        st.page_link('halaman/volatilitas.py', label='Buka Volatilitas')

    with t.panel('tekanan_beli'):
        st.subheader('Volume, tekanan beli, dan waktu menunjukkan kapan pasar ramai, bukan ke mana harga bergerak', anchor=False)
        t.batang_banding([('Tekanan beli dan harga hari ini', korelasi[0], t.angka(korelasi[0], 3)),
                          ('Tekanan beli dan harga besok', korelasi[1], t.angka(korelasi[1], 3))], 'btc', skala=1)
        st.markdown('Angkanya adalah korelasi: 0 berarti tidak ada hubungan, dan 1 (batang penuh) berarti selalu searah.')
        st.page_link('halaman/aktivitas_pasar.py', label='Buka Aktivitas Pasar')

    with t.panel('strategi'):
        st.subheader('Tidak ada strategi yang terbukti paling baik', anchor=False)
        t.rentang(-0.44, 0.10, 0.64, 'tren', batas=0.8)  # selang 95% dari uji di notebook bagian 7
        st.markdown('Selisih Sharpe (imbal hasil dibagi risiko) tren MA200 dan beli sekali, sejak 19 Juli 2018 dengan biaya 0,1%. Rentang 95%-nya '
                    'melewati nol, jadi MA200 tidak terbukti lebih baik. MA200 berarti hanya memegang BTC saat harga di atas rata-rata 200 hari.')
        st.page_link('halaman/simulasi_strategi.py', label='Buka Simulasi Strategi')

    with t.panel('keterbatasan'):
        st.subheader('Sebelum memakai hasil ini', anchor=False)
        st.markdown(
            'Hasilnya menggambarkan apa yang terjadi pada 2018–2026 dan belum tentu berulang. Datanya berasal dari satu bursa, '
            'dan periodenya hanya memuat dua penurunan yang lebih dalam dari 70%.')
        st.page_link('halaman/data_keterbatasan.py', label='Buka Data dan Keterbatasan')

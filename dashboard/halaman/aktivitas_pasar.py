"""Halaman Aktivitas Pasar: tekanan beli dan return, lalu pola volume dan return menurut hari dan jam."""
import plotly.graph_objects as go
import streamlit as st

import perhitungan as p
import tampilan as t

harian, pola = t.data_harian(), t.data_pola_waktu()
imbalance, log_return = harian['Imbalance'], harian['Log return']

t.pembuka(
    'Volume, tekanan beli, dan waktu menunjukkan kapan pasar ramai, bukan ke mana harga bergerak',
    'Tekanan beli sejalan dengan harga pada hari yang sama, tetapi hampir tidak memberi tahu arah harga besok. '
    'Pasar paling ramai pukul 21:00–23:00 WIB di hari kerja, dan itu juga bukan petunjuk arah.')


# ---- Tekanan beli ----

def grafik_tekanan():
    kelompok = p.return_menurut_tekanan_beli(harian) * 100
    bawah, atas = -3, 3
    x = kelompok.index.astype(str)
    fig = go.Figure()
    for kolom, nama, warna in [('Hari yang sama', 'Return hari yang sama', 'btc'), ('Besok', 'Return besok', 'teks')]:
        fig.add_bar(x=x, y=kelompok[kolom], name=nama, marker_color=t.WARNA[warna], hoverinfo='none')
    t.kotak_keterangan(fig, x, (kelompok['Hari yang sama'] - bawah) / (atas - bawah), [
        f"Kelompok {nomor}<br>Hari yang sama: <b>{t.persen(baris['Hari yang sama'] / 100, tanda=True)}</b>"
        f"<br>Besok: <b>{t.persen(baris['Besok'] / 100, tanda=True)}</b>"
        for nomor, baris in kelompok.iterrows()], jarak=0.16)
    fig.update_layout(dragmode=False, bargap=0.25, yaxis=dict(title_text='Rata-rata log return (%)', range=[bawah, atas], fixedrange=True,
                                                              tickvals=[-3, -2, -1, 0, 1, 2, 3], ticksuffix='%'))
    fig.update_xaxes(title_text='Kelompok tekanan beli<br>(1 = terendah, 10 = tertinggi)', type='category', fixedrange=True, tickangle=0)
    fig.add_hline(y=0, line=dict(color=t.WARNA['acuan'], width=1))
    return fig


st.subheader('Tekanan beli bergerak bersama harga hari ini, bukan harga besok', anchor=False)
t.angka_kunci([
    ('Korelasi dengan return hari yang sama', t.angka(imbalance.corr(log_return), 3), '0 berarti tidak ada hubungan, 1 berarti selalu searah'),
    ('Korelasi dengan return besok', t.angka(imbalance.corr(log_return.shift(-1)), 3), 'Hampir tidak ada hubungan'),
])
t.grafik(grafik_tekanan(), None,
         'Grafik batang rata-rata return menurut sepuluh kelompok tekanan beli. Return hari yang sama naik dari −2,40% di kelompok terendah '
         'ke +1,99% di kelompok tertinggi, sedangkan return besok selalu dekat dengan nol.', 'tekanan', bawah=125)
st.markdown(
    '**Tekanan beli** menunjukkan siapa yang lebih aktif, yaitu volume transaksi yang diawali pembeli dikurangi yang diawali penjual, dibagi total volume. '
    'Semua hari dibagi menjadi 10 kelompok sama besar. Harga naik pada 79,0% hari di kelompok tertinggi, dan hanya 17,3% di kelompok terendah.')
st.markdown(
    'Hubungan ini tidak menunjukkan mana yang menjadi penyebab, karena harga yang naik juga bisa menarik pembeli. '
    'Uji yang lebih rinci menemukan kaitan yang sangat lemah dengan return besok, tetapi belum terbukti berguna untuk meramal.')
st.markdown(
    'Volume juga menandai besar gerak, bukan arahnya. Pada seperlima hari dengan volume tertinggi, gerak harga hariannya biasanya 3,47%, '
    'dibandingkan 0,60% pada seperlima terendah. Namun harga naik hanya pada 50,1% hari bervolume tertinggi itu.')


# ---- Pola hari dan jam ----

VOLUME, RETURN = 'Volume', 'Rata-rata return'
HARI = list(pola['Hari'].unique())  # Senin sampai Minggu
RUANG_BAWAH = 150  # piksel di bawah peta warna, untuk label jam dan skala warna


def grafik_pola(pilihan):
    kolom = 'Volume relatif' if pilihan == VOLUME else 'Rata-rata log return (bps)'
    nilai = pola.pivot(index='Nomor hari', columns='Jam (UTC)', values=kolom)

    def isi(hari, jam):
        n = nilai.loc[hari, jam]
        wib = f'{HARI[(hari + (jam + 7) // 24) % 7]} {(jam + 7) % 24:02d}:00 WIB'
        teks = f'<b>{t.angka(n)}</b> kali rata-rata' if pilihan == VOLUME else f'<b>{t.angka(n, 1, tanda=True)} bps</b>'
        return f'{HARI[hari]} {jam:02d}:00 UTC<br>{wib}<br>{teks}'

    if pilihan == VOLUME:
        gaya = dict(zmin=0.5, zmax=2, colorscale=[(0, '#eef4fc'), (0.5, '#5b9be6'), (1, '#0d3b80')])
        judul_skala, skala = 'Volume (1 = rata-rata minggu itu)', dict(tickvals=[0.5, 1, 1.5, 2], tickformat='.1f')
    else:
        # Warna paling pekat = biaya beli lalu jual, supaya selisih kecil tidak terlihat besar. Tanda + dan − melengkapi warnanya
        biaya = 2 * p.BIAYA * 1e4
        gaya = dict(zmin=-biaya, zmax=biaya, colorscale=[(0, t.WARNA['turun']), (0.5, '#ffffff'), (1, t.WARNA['naik'])],
                    text=[['+' if n > 0 else '−' for n in baris] for baris in nilai.to_numpy()], texttemplate='%{text}',
                    textfont=dict(size=12, color=t.WARNA['teks_kedua']))
        judul_skala, skala = 'Rata-rata log return (bps)', dict(tickvals=[-20, -10, 0, 10, 20], ticktext=['−20', '−10', '0', '+10', '+20'])
    fig = go.Figure(go.Heatmap(
        z=nilai.to_numpy(), x=nilai.columns, y=HARI, xgap=1, ygap=1, customdata=[[isi(h, j) for j in nilai.columns] for h in nilai.index],
        hovertemplate='%{customdata}<extra></extra>',
        colorbar=dict(orientation='h', x=0, xanchor='left', y=0, yref='container', yanchor='bottom', lenmode='pixels', len=270, thickness=10,
                      outlinewidth=0, **skala), **gaya))
    # Judul bawaan skala warna menimpa batangnya, jadi ditulis sebagai teks terpisah. Letaknya dihitung dari RUANG_BAWAH
    fig.add_annotation(x=0, y=0, xref='paper', yref='paper', xanchor='left', yanchor='bottom', yshift=40 - RUANG_BAWAH, text=judul_skala, showarrow=False)
    fig.update_layout(dragmode=False, hovermode='closest', yaxis=dict(autorange='reversed', fixedrange=True, showgrid=False, ticks=''))
    jam = list(range(0, 24, 3))
    fig.update_xaxes(title_text='Jam (atas UTC, bawah WIB)', fixedrange=True, ticks='', tickangle=0, tickvals=jam,
                     ticktext=[f'{j:02d}<br>{(j + 7) % 24:02d}' for j in jam])
    return fig


@st.fragment
def bagian_pola():
    st.subheader('Pasar paling ramai pukul 21:00–23:00 WIB di hari kerja', anchor=False)
    pilihan = st.radio('Yang ditampilkan', [VOLUME, RETURN], horizontal=True)
    if pilihan == VOLUME:
        st.markdown('Makin gelap berarti makin ramai. Angka 1 berarti sama dengan rata-rata per jam pada minggu itu.')
        ringkasan = 'Volume tertinggi pada Selasa 14:00 UTC (1,90 kali rata-rata minggu itu) dan terendah pada Minggu 05:00 UTC (0,55 kali).'
    else:
        st.markdown('Tampilan ini hanya deskriptif, dan tiap kotaknya tidak diuji. Hijau (+) berarti rata-rata naik dan merah (−) berarti rata-rata turun. '
                    'Warna paling pekat setara 20 bps (0,20%), yaitu biaya beli lalu jual. Tidak ada kotak yang mencapainya.')
        ringkasan = 'Rata-rata return tiap jam kecil dan tidak ada yang mencapai 20 bps.'
    t.grafik(grafik_pola(pilihan), None, f'Peta warna {pilihan.lower()} BTC menurut hari dan jam UTC. {ringkasan}', 'pola', bawah=RUANG_BAWAH)


bagian_pola()
st.markdown(
    'Volume memuncak pada pukul 14:00–16:00 UTC, atau 21:00–23:00 WIB. Yang teramai adalah Selasa 14:00 UTC, dengan 1,90 kali rata-rata minggu itu. '
    'Akhir pekan sekitar 37% lebih sepi daripada hari kerja. Baris hari mengikuti UTC, jadi mulai 17:00 UTC di WIB sudah masuk hari berikutnya.')
st.markdown(
    'Tidak ada jam atau hari yang terbukti lebih menguntungkan. Jam menjelaskan 10,7% naik-turunnya volume, tetapi hanya 0,06% naik-turunnya return. '
    'Jam terbaik pada 2018–2022 hanya memberi rata-rata +2,77 bps pada 2023–2026, jauh di bawah biaya beli lalu jual 20 bps (1 bps = 0,01%).')


st.header('Sebelum memakai hasil ini', anchor=False)
st.markdown(
    'Volume dan tekanan beli hanya berasal dari satu bursa (Binance), jadi tidak mewakili seluruh pasar. '
    'Jam ramainya bergeser mengikuti waktu musim panas New York, tetapi itu bukan bukti bahwa bursa saham AS penyebabnya.')
st.page_link('halaman/data_keterbatasan.py', label='Buka Data dan Keterbatasan')

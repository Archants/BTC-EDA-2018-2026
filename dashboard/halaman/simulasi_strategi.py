"""Halaman Simulasi Strategi: ringkasan semua tanggal mulai, simulasi dari satu tanggal mulai pilihan pembaca, lalu menabung rutin."""
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

import perhitungan as p
import tampilan as t

harga = t.data_harian()['Close']
TANGGAL_AWAL, TANGGAL_AKHIR = p.batas_tanggal_mulai(harga)
WARNA = {p.BELI_SEKALI: t.WARNA['btc'], p.CICIL: t.WARNA['cicil'], p.TREN: t.WARNA['tren']}

t.pembuka(
    'Tidak ada strategi yang terbukti paling baik',
    'Beli sekali paling sering memberi hasil tertinggi setelah 12 bulan, tetapi urutannya berubah kalau tanggal mulainya berbeda. '
    'Semua simulasi di halaman ini memperhitungkan biaya 0,1% setiap kali membeli atau menjual.')

st.markdown(
    '- **Beli sekali:** seluruh modal dibelikan BTC pada tanggal mulai, lalu disimpan.\n'
    '- **Cicil modal 12 bulan:** modalnya sudah ada di awal, tetapi dibelikan sedikit demi sedikit selama 12 bulan, lalu disimpan.\n'
    '- **Tren MA200:** BTC hanya dipegang saat harga di atas rata-rata 200 hari terakhir (MA200). Selain itu modalnya berupa kas.')


# ---- Semua tanggal mulai ----

# Angkanya dikutip dari notebook dan dicocokkan oleh periksa_angka.py, karena menghitungnya butuh ribuan simulasi
st.subheader('Beli sekali sering unggul setelah 12 bulan, tetapi setelah 36 bulan ketiganya hampir seimbang', anchor=False)
st.markdown('''
| Modal 1.000 USDT, dari semua tanggal mulai | Beli sekali | Cicil modal | Tren MA200 |
| :--- | ---: | ---: | ---: |
| Menjadi yang tertinggi setelah 12 bulan | 63,9% | 10,6% | 25,5% |
| Menjadi yang tertinggi setelah 36 bulan | 34,7% | 35,5% | 29,8% |
| Nilai tengah setelah 12 bulan (USDT) | 1.590 | 1.326 | 1.407 |
| Nilai terburuk setelah 12 bulan (USDT) | 238 | 450 | 359 |
''')
st.markdown(
    'Setiap tanggal sejak 19 Juli 2018 dicoba sebagai tanggal mulai, 2.432 tanggal untuk 12 bulan dan 1.701 tanggal untuk 36 bulan. '
    'Beli sekali unggul saat harga naik setelah tanggal mulai. Kalau harga turun, cicil modal dan tren MA200 mengurangi kerugian terburuknya.')


# ---- Simulasi satu tanggal mulai ----

def tanda_sumbu(bawah, atas):
    """Angka penanda sumbu log yang bulat, dirapatkan kalau rentangnya sempit."""
    for kelipatan in ([1, 2, 5], [1, 1.5, 2, 3, 5, 7]):
        tanda = [k * 10 ** pangkat for pangkat in range(1, 8) for k in kelipatan if bawah <= k * 10 ** pangkat <= atas]
        if len(tanda) >= 4:
            break
    return tanda


def garis_strategi(fig, tabel):
    # Cicil modal digambar paling bawah dan lebih tebal, karena setelah cicilan selesai drawdown-nya sering sama persis dengan beli sekali
    for nama, tebal in [(p.CICIL, 3), (p.BELI_SEKALI, 1.4), (p.TREN, 1.6)]:
        fig.add_scatter(x=tabel.index, y=tabel[nama], name=nama, mode='lines', line=dict(color=WARNA[nama], width=tebal), hoverinfo='none',
                        legendrank=1001 + list(tabel.columns).index(nama))


def isi_kotak(tabel, tulis):
    nama_pendek = [nama.removesuffix(' 12 bulan') for nama in tabel.columns]  # supaya kotaknya muat di ponsel
    return [f'{t.tanggal(hari)}<br>' + '<br>'.join(f'{nama}: <b>{tulis(x)}</b>' for nama, x in zip(nama_pendek, baris))
            for hari, baris in zip(tabel.index, tabel.to_numpy())]


def grafik_nilai(nilai, modal):
    batas = (nilai.min().min() / 1.2, nilai.max().max() * 1.2)
    fig = go.Figure()
    fig.add_scatter(x=[nilai.index[0], nilai.index[-1]], y=[modal, modal], name='Modal awal', mode='lines',
                    line=dict(color=t.WARNA['acuan'], width=1.3, dash='5px,3px'), hoverinfo='skip')
    garis_strategi(fig, nilai)
    jarak = 0.2
    t.kotak_keterangan(fig, nilai.index, t.di_luar_garis(t.letak_log(nilai.max(axis=1), batas), t.letak_log(nilai.min(axis=1), batas), jarak),
                       isi_kotak(nilai, lambda x: t.angka(x, 0)), jarak)
    t.sumbu_log(fig, 'Nilai modal (USDT, skala log)', batas, tanda_sumbu(*batas))
    t.sumbu_tanggal(fig)
    return fig


def grafik_drawdown(drawdown):
    bawah, atas = drawdown.min().min() * 1.1, 0.02
    fig = go.Figure()
    garis_strategi(fig, drawdown)
    t.kotak_keterangan(fig, drawdown.index, (drawdown.min(axis=1) - bawah) / (atas - bawah), isi_kotak(drawdown, t.persen), 0.2)
    fig.update_layout(yaxis=dict(title_text='Jarak dari puncak (%)', range=[bawah, atas], fixedrange=True, tickformat='.0%'))
    t.sumbu_tanggal(fig)
    return fig


@st.fragment
def bagian_simulasi():
    st.subheader('Coba tanggal lain, dan urutannya bisa berubah', anchor=False)
    kiri, kanan = st.container(width=560).columns(2)
    mulai = kiri.date_input('Tanggal mulai', TANGGAL_AWAL.date(), min_value=TANGGAL_AWAL.date(), max_value=TANGGAL_AKHIR.date(), format='DD/MM/YYYY')
    modal = kanan.number_input('Modal (USDT)', 100, 100_000, 1000, step=100)
    mulai = pd.Timestamp(mulai, tz='UTC')
    nilai = p.simulasi(harga, mulai, modal)
    ringkas = p.ringkas_simulasi(nilai)

    st.markdown(f'**Mulai {t.tanggal(mulai)} dengan {t.angka(modal, 0)} USDT, dinilai pada {t.tanggal(nilai.index[-1])}**')
    st.markdown('| Strategi | Nilai akhir (USDT) | Return | Penurunan terdalam |\n| :--- | ---: | ---: | ---: |\n' + '\n'.join(
        f"| {nama} | {t.angka(b['Nilai akhir'], 0)} | {t.persen(b['Return total'], tanda=True)} | {t.persen(b['Drawdown maksimum'])} |"
        for nama, b in ringkas.iterrows()))
    kas = '' if p.sinyal_ma200(harga)[mulai] else ' Pada tanggal ini harga di bawah MA200, jadi strategi tren mulai dengan kas.'
    st.markdown(
        'Ini hasil dari satu tanggal mulai saja. Dari semua tanggal mulai, yang tertinggi setelah 12 bulan adalah beli sekali (63,9%), '
        f'tren MA200 (25,5%), dan cicil modal (10,6%).{kas}')

    nama_nilai = ', '.join(f"{nama} {t.angka(x, 0)} USDT" for nama, x in ringkas['Nilai akhir'].items())
    t.grafik(grafik_nilai(nilai, modal), 'Nilai modal', f'Grafik garis nilai modal tiga strategi sejak {t.tanggal(mulai)}. Nilai akhir: {nama_nilai}.', 'nilai')
    nama_dd = ', '.join(f'{nama} {t.persen(x)}' for nama, x in ringkas['Drawdown maksimum'].items())
    t.grafik(grafik_drawdown(nilai.apply(lambda n: p.hitung_drawdown(n, modal))), 'Penurunan dari puncak (drawdown)',
             f'Grafik garis jarak nilai modal dari puncak sebelumnya untuk tiga strategi. Penurunan terdalam: {nama_dd}.', 'drawdown')
    st.markdown('Setelah cicilan terakhir, beli sekali dan cicil modal sama-sama hanya menyimpan BTC. Karena itu garis penurunannya bisa berimpit.')


bagian_simulasi()
st.markdown(
    'Tiga contoh tanggal mulai memberi tiga pemenang yang berbeda, semuanya dengan modal 1.000 USDT:\n'
    '- **19 Juli 2018:** cicil modal tertinggi (13.768 USDT), karena cicilannya dibeli saat harga turun sampai Desember 2018.\n'
    '- **21 November 2022:** beli sekali tertinggi (4.605 USDT), karena itu titik terendah setelah penurunan sejak November 2021.\n'
    '- **15 Maret 2025:** tren MA200 tertinggi (991 USDT), walaupun ketiganya berakhir rugi.')
st.markdown(
    'Tren MA200 menurunkan risiko, tetapi tidak terbukti memberi hasil lebih baik terhadap risikonya. Sejak 19 Juli 2018 penurunan terdalamnya −64,04%, '
    'dibandingkan −76,63% untuk beli sekali, sebagian besar karena lebih sering memegang kas. '
    'Tidak terbukti lebih baik bukan berarti sama, karena datanya terlalu sedikit untuk memastikan.')


# ---- Menabung rutin ----

def grafik_menabung(tabungan):
    nilai, setoran = tabungan['Nilai'], tabungan['Setoran']
    terendah, tertinggi = tabungan.min(axis=1), tabungan.max(axis=1)
    batas = (terendah.min() / 1.2, tertinggi.max() * 1.2)
    fig = go.Figure()
    # Arsiran merah hanya terbentuk saat nilai tabungan di bawah total setoran
    fig.add_scatter(x=tabungan.index, y=terendah, mode='lines', line=dict(width=0), showlegend=False, hoverinfo='skip')
    fig.add_scatter(x=tabungan.index, y=setoran, name='Sedang rugi', mode='lines', line=dict(width=0), fill='tonexty',
                    fillcolor=t.transparan(t.WARNA['turun'], 0.35), hoverinfo='skip', legendrank=1002)
    fig.add_scatter(x=tabungan.index, y=setoran, name='Total setoran (batas impas)', mode='lines',
                    line=dict(color=t.WARNA['acuan'], width=1.5, dash='5px,3px'), hoverinfo='none', legendrank=1001)
    fig.add_scatter(x=tabungan.index, y=nilai, name='Nilai tabungan', mode='lines', line=dict(color=t.WARNA['menabung'], width=1.8), hoverinfo='none')
    isi = [f'{t.tanggal(hari)}<br>Nilai tabungan: <b>{t.angka(n, 0)}</b><br>Total setoran: <b>{t.angka(s, 0)}</b><br>Nilai / setoran: <b>{t.angka(n / s, 2)} kali</b>'
           for hari, n, s in zip(tabungan.index, nilai, setoran)]
    jarak = 0.2
    t.kotak_keterangan(fig, tabungan.index, t.di_luar_garis(t.letak_log(tertinggi, batas), t.letak_log(terendah, batas), jarak), isi, jarak)
    fig.update_layout(legend_traceorder='normal')
    t.sumbu_log(fig, 'Nilai (USDT, skala log)', batas, tanda_sumbu(*batas))
    t.sumbu_tanggal(fig)
    return fig


@st.fragment
def bagian_menabung():
    st.subheader('Coba tanggal mulai dan setoran lain', anchor=False)
    kiri, kanan = st.container(width=560).columns(2)
    awal = harga.index[0].date()
    mulai = kiri.date_input('Mulai menabung', awal, min_value=awal, max_value=TANGGAL_AKHIR.date(), format='DD/MM/YYYY')
    setoran = kanan.number_input('Setoran per bulan (USDT)', 10, 10_000, 100, step=10)
    mulai = pd.Timestamp(mulai, tz='UTC')
    tabungan = p.menabung(harga, mulai, setoran)
    total, nilai = tabungan['Setoran'].iloc[-1], tabungan['Nilai'].iloc[-1]
    kelipatan = tabungan['Nilai'] / tabungan['Setoran']

    st.markdown(f'**Menabung {t.angka(setoran, 0)} USDT per bulan sejak {t.tanggal(mulai)}, dinilai pada {t.tanggal(tabungan.index[-1])}**')
    t.angka_kunci([
        ('Total setoran', f'{t.angka(total, 0)} USDT', f'dari {t.angka(total / setoran, 0)} kali setoran'),
        ('Nilai akhir', f'{t.angka(nilai, 0)} USDT', 'setelah biaya 0,1% setiap membeli'),
        ('Nilai akhir dibagi setoran', f'{t.angka(kelipatan.iloc[-1], 2)} kali', '1 kali berarti impas'),
    ])
    t.grafik(grafik_menabung(tabungan), 'Nilai tabungan dan total setoran',
             f'Grafik garis nilai tabungan dan total setoran sejak {t.tanggal(mulai)}. Nilai akhir {t.angka(nilai, 0)} USDT dari setoran {t.angka(total, 0)} USDT.', 'menabung')
    st.markdown(f'Titik terburuknya pada {t.tanggal(kelipatan.idxmin())}, saat tabungan hanya bernilai {t.angka(kelipatan.min(), 2)} kali total setoran.')


st.header('Kalau uangnya baru ada setiap bulan', anchor=False)
st.markdown(
    'Menabung rutin berarti membeli BTC dari uang baru setiap bulan, misalnya dari gaji, bukan mencicil modal yang sudah ada. '
    'Karena itu hasilnya dibandingkan dengan total setoran, bukan dengan ketiga strategi di atas.')
st.subheader('Makin lama menabung, makin jarang berakhir rugi', anchor=False)
st.markdown('''
| Dari semua tanggal mulai sejak 1 Januari 2018 | Berakhir rugi | Nilai tengah | Nilai terburuk |
| :--- | ---: | ---: | ---: |
| Menabung 12 bulan | 26,2% | 1,32 kali setoran | 0,45 kali setoran |
| Menabung 36 bulan | 5,2% | 2,14 kali setoran | 0,89 kali setoran |
| Menabung 60 bulan | 0,0% | 3,12 kali setoran | 1,54 kali setoran |
''')
st.markdown(
    'Angka 0,0% setelah 60 bulan bukan jaminan. Datanya hanya setara sekitar 1,6 periode 60 bulan yang terpisah, dan harga BTC naik dalam periode itu. '
    'Tabungan yang dimulai 1 Januari 2025 masih rugi pada 15 Maret 2026, dengan nilai 0,77 kali setorannya.')
bagian_menabung()


st.header('Sebelum memakai hasil ini', anchor=False)
st.markdown(
    'Tanggal mulai yang berdekatan hampir sama hasilnya, jadi datanya hanya setara sekitar 8 periode 12 bulan dan 3 periode 36 bulan yang terpisah. '
    'Pajak dan selisih harga beli dan jual tidak dihitung, dan kas dianggap tidak berbunga, yang merugikan cicil modal dan tren MA200. '
    'Hasil ini bukan saran investasi.')
st.page_link('halaman/data_keterbatasan.py', label='Buka Data dan Keterbatasan')

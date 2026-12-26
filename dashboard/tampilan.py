"""Gaya bersama semua halaman: warna, format angka Indonesia, grafik, dan kaki halaman."""
import numpy as np
import plotly.graph_objects as go
import streamlit as st

import perhitungan as p

URL_REPO = 'https://github.com/Archants/BTC-EDA-2018-2026'
URL_NOTEBOOK = f'{URL_REPO}/blob/main/btc_fix.ipynb'
URL_DATASET = 'https://www.kaggle.com/datasets/novandraanugrah/bitcoin-historical-datasets-2018-2024'

# Satu warna punya satu makna di seluruh dashboard
WARNA = {
    'btc': '#257de0',          # harga BTC, dan strategi beli sekali
    'cicil': '#f47230',        # strategi cicil modal 12 bulan
    'tren': '#00b894',         # strategi tren MA200
    'menabung': '#8a6a00',    # menabung rutin dari uang baru
    'volatilitas': '#6a4ce2',
    'naik': '#037b66',         # selalu disertai tanda + atau arah batang
    'turun': '#d60a22',        # selalu disertai tanda − atau arah batang, juga untuk drawdown
    'bull': '#00c853',         # latar fase, lebih terang daripada naik dan turun
    'bear': '#ff1744',
    'acuan': '#7b8794',        # garis pembanding
    'teks': '#14213d',
    'teks_kedua': '#55627a',
    'garis': '#e3e8ef',
}
BATAS_HARGA = (2300, 150_000)  # batas sumbu harga (USDT), dipakai semua grafik harga
HURUF = "'Schibsted Grotesk', sans-serif"

BULAN = ['Januari', 'Februari', 'Maret', 'April', 'Mei', 'Juni', 'Juli',
         'Agustus', 'September', 'Oktober', 'November', 'Desember']


# ---- Format Indonesia ----

def angka(x, desimal=2, tanda=False):
    """1234.5 menjadi '1.234,50'."""
    teks = f'{x:{"+" if tanda else ""},.{desimal}f}'
    return teks.translate(str.maketrans({',': '.', '.': ',', '-': '−'}))


def persen(x, desimal=2, tanda=False):
    """Pecahan menjadi persen: 0.05 menjadi '5,00%'."""
    return angka(x * 100, desimal, tanda) + '%'


def transparan(warna, pekat):
    """'#d60a22' dan 0.2 menjadi 'rgba(214,10,34,0.2)'."""
    return f"rgba({','.join(str(int(warna[i:i + 2], 16)) for i in (1, 3, 5))},{pekat})"


def tanggal(t, singkat=False):
    bulan = BULAN[t.month - 1]
    return f'{t.day} {bulan[:3] if singkat else bulan} {t.year}'


# ---- Data ----

@st.cache_data
def data_harian():
    return p.muat_harian()


@st.cache_data
def data_fase():
    return p.muat_fase()


@st.cache_data
def data_pola_waktu():
    return p.muat_pola_waktu()


# ---- Komponen ----

def pasang_gaya():
    st.html('''<style>
    .stMainBlockContainer { max-width: none; padding: 5rem 5vw; }  /* isi memakai 90% lebar jendela */
    .stMainBlockContainer h1 { max-width: 22em; line-height: 1.12; letter-spacing: -0.02em; text-wrap: balance; }
    .stMainBlockContainer p, .stMainBlockContainer li { max-width: 46rem; }
    .pengantar { font-size: 1.2rem; line-height: 1.5; max-width: 40rem; margin: 0; }
    .angka-kunci { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 1.25rem 2rem;
                   margin: 0.75rem 0 0.5rem !important; padding: 0 !important; }
    .angka-kunci dt { font-weight: 600; margin: 0; padding: 0; }
    .angka-kunci dd { margin: 0; padding: 0; }
    .angka-kunci .nilai { font-size: 2rem; font-weight: 700; line-height: 1.25; letter-spacing: -0.01em; }
    .angka-kunci .arti { font-size: 0.9rem; line-height: 1.4; color: #55627a; }
    .stMainBlockContainer [class*="st-key-grafik"] { flex: none; height: clamp(420px, 55vh, 760px); }  /* grafik lebar tidak menjadi gepeng */
    .spikeline:not([stroke-dasharray]) { display: none; }  /* lapisan putih yang digambar Plotly di bawah garis penanda */
    /* Kotak keterangan diberi jarak mendatar dari titik. Di dekat tepi kanan grafik kotaknya pindah ke kiri (x teksnya negatif).
       Jarak tegaknya diatur di kotak_keterangan(), karena Plotly membatalkan geseran tegak dari CSS */
    .js-plotly-plot, .js-plotly-plot .main-svg { overflow: visible !important; }  /* kotak yang digeser di bawah ini tidak terpotong tepi grafik */
    .hovertext { translate: 14px 0; }
    .hovertext:has(text.nums[x^="-"]) { translate: -14px 0; }
    .stColumn h3 { padding-top: 0; }
    .stPageLink a { padding: 0; background: none; }
    .stPageLink a p { color: #1b64be; text-decoration: underline; text-underline-offset: 3px; }
    .kaki { font-size: 0.9rem; line-height: 1.6; color: #55627a; }
    .kaki a { color: #1b64be; }
    @media (max-width: 640px) {
        .stMainBlockContainer h1 { font-size: 1.9rem; }
        .angka-kunci { grid-template-columns: 1fr 1fr; gap: 1.1rem 1rem; }
        .angka-kunci .nilai { font-size: 1.55rem; }
        .stMarkdown th, .stMarkdown td { padding: 0.35rem 0.4rem !important; font-size: 0.8rem; }  /* tabel empat kolom muat di ponsel */
        .stHorizontalBlock { gap: 0.25rem; margin-bottom: 1rem; }
    }
    </style>''')


def pembuka(judul, pengantar):
    """Judul halaman berupa kesimpulannya, diikuti satu kalimat pelengkap."""
    st.title(judul, anchor=False)
    st.html(f'<p class="pengantar">{pengantar}</p>')


def angka_kunci(daftar):
    """Deretan angka kunci. Tiap isi: (nama, nilai, arti)."""
    st.html('<dl class="angka-kunci">' + ''.join(
        f'<div><dt>{nama}</dt><dd class="nilai">{nilai}</dd><dd class="arti">{arti}</dd></div>'
        for nama, nilai, arti in daftar) + '</dl>')


def grafik(fig, judul, keterangan, kunci, bawah=None):
    """Tampilkan grafik Plotly dengan gaya bersama. Keterangan dibaca oleh pembaca layar, kunci harus unik di tiap halaman.

    judul=None kalau judulnya sudah ditulis di atas kontrol grafik ini. bawah: ruang di bawah grafik (piksel) kalau bawaannya tidak cukup.
    """
    if judul:
        st.subheader(judul, anchor=False)
    berlegenda = any(trace.showlegend is not False for trace in fig.data)
    fig.update_layout(
        template='none', separators=',.',
        font=dict(family=HURUF, size=14, color=WARNA['teks']),
        paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
        margin=dict(l=8, r=8, t=16, b=bawah or (100 if berlegenda else 60)),
        legend=dict(orientation='h', x=0, xanchor='left', y=0, yref='container', yanchor='bottom'),
        modebar=dict(bgcolor='rgba(0,0,0,0)', color=WARNA['acuan'], activecolor=WARNA['btc']),
        hoverlabel=dict(showarrow=False, bgcolor='#ffffff', bordercolor=WARNA['garis'], font=dict(family=HURUF, size=14, color=WARNA['teks']), align='left'),
    )
    fig.update_xaxes(showgrid=False, zeroline=False, automargin=True, linecolor=WARNA['garis'], tickfont_color=WARNA['teks_kedua'],
                     title_font=dict(size=14, color=WARNA['teks_kedua']), title_standoff=12)
    fig.update_yaxes(gridcolor=WARNA['garis'], zeroline=False, automargin=True, tickfont_color=WARNA['teks_kedua'],
                     title_font=dict(size=14, color=WARNA['teks_kedua']), title_standoff=16)
    # Tingginya mengikuti wadah, yang diatur di pasang_gaya()
    st.container(key=f'grafik_{kunci}').plotly_chart(fig, theme=None, height='stretch', alt=keterangan, config={
        'displaylogo': False,
        'showTips': False,  # pesannya berbahasa Inggris
        'modeBarButtonsToRemove': ['zoom2d', 'select2d', 'lasso2d', 'zoomIn2d', 'zoomOut2d', 'pan2d', 'autoScale2d'],
    })


def sumbu_tanggal(fig):
    """Sumbu waktu dengan garis penanda. Tahun saat utuh, tanggal angka saat diperbesar (tanpa nama bulan bahasa Inggris)."""
    fig.update_xaxes(title_text='Tanggal (UTC)', hoverformat='%d/%m/%Y', tickformatstops=[
        dict(dtickrange=[None, 'M1'], value='%d/%m/%Y'),
        dict(dtickrange=['M1', 'M6'], value='%m/%Y'),
        dict(dtickrange=['M12', None], value='%Y'),
    ])
    # Garis penanda tegak dan mendatar yang bertemu di titik yang ditunjuk
    penanda = dict(showspikes=True, spikemode='across', spikesnap='hovered data', spikedash='4px,3px',
                   spikethickness=1, spikecolor=WARNA['teks_kedua'])
    fig.update_xaxes(**penanda)
    fig.update_layout(yaxis=penanda)  # hanya sumbu utama, bukan sumbu bantu kotak_keterangan()


def sumbu_log(fig, judul, batas, tanda):
    """Sumbu Y utama berskala log dengan batas dan angka penanda yang tetap."""
    fig.update_layout(yaxis=dict(title_text=judul, type='log', range=list(np.log10(batas)), fixedrange=True, tickvals=tanda, tickformat=',.0f'))


def letak_log(nilai, batas):
    """Letak nilai di sumbu log sebagai pecahan (0 = dasar grafik, 1 = puncak grafik), untuk kotak_keterangan()."""
    bawah, atas = np.log10(batas)
    return (np.log10(nilai) - bawah) / (atas - bawah)


def sumbu_harga(fig):
    sumbu_log(fig, 'Harga (USDT, skala log)', BATAS_HARGA, [3_000, 5_000, 10_000, 20_000, 50_000, 100_000])


def kotak_keterangan(fig, x, posisi, isi, jarak=0.12):
    """Kotak nilai saat kursor diarahkan, diletakkan agak jauh dari titiknya supaya garis datanya tetap terlihat.

    posisi: letak tiap titik di sumbu Y sebagai pecahan (0 = dasar grafik, 1 = puncak grafik).
    Kotak ada di bawah titik, atau di atasnya kalau titiknya dekat dasar grafik.
    Trace datanya sendiri perlu hoverinfo='none', supaya kotaknya tidak muncul dua kali.
    """
    letak = posisi - jarak
    fig.add_scatter(x=x, y=letak.where(letak > 0.1, posisi + jarak), yaxis='y2', mode='lines', line_width=0, showlegend=False,
                    customdata=isi, hovertemplate='%{customdata}<extra></extra>')
    fig.update_layout(hovermode='x', yaxis2=dict(overlaying='y', range=[0, 1], fixedrange=True, visible=False))


def di_luar_garis(atas, bawah, jarak):
    """Posisi untuk kotak_keterangan() supaya kotaknya di atas garis teratas, atau di bawah garis terbawah kalau ruang di atas sempit."""
    return (atas + 2 * jarak).where(atas < 0.7, bawah)


def batang_tahunan(nilai, warna, batas, isi, tanda=False):
    """Grafik batang per tahun kalender. Tahun terakhir bergaris miring, karena 2026 baru sampai 15 Maret.

    nilai: persen dengan indeks tahun. warna: satu warna, atau satu untuk tiap tahun. batas: batas sumbu Y. isi: teks kotak keterangan.
    Label batangnya tanpa desimal, supaya tidak bertumpuk di layar ponsel.
    """
    x, warna, berjalan = nilai.index.astype(str), np.broadcast_to(warna, len(nilai)), nilai.index == nilai.index[-1]
    fig = go.Figure()
    for nama, pilih, pola in [('Tahun penuh', ~berjalan, {}),
                              ('Tahun berjalan, sampai 15 Maret 2026', berjalan, dict(shape='/', fgcolor=warna[-1], bgcolor='#ffffff', size=7))]:
        fig.add_bar(x=x[pilih], y=nilai[pilih], name=nama, width=0.62, showlegend=bool(pola), hoverinfo='none',
                    text=[persen(n / 100, 0, tanda=tanda) for n in nilai[pilih]], textposition='outside', constraintext='none',
                    cliponaxis=False, textfont=dict(size=14, weight=600),
                    marker=dict(color=warna[pilih], line=dict(color=warna[pilih], width=1.5), pattern=pola))
    bawah, atas = batas
    kotak_keterangan(fig, x, (nilai - bawah) / (atas - bawah), isi)
    fig.update_layout(dragmode=False, barmode='overlay', showlegend=True, yaxis=dict(range=[bawah, atas], fixedrange=True, ticksuffix='%'))
    fig.update_xaxes(title_text='Tahun kalender (UTC)', type='category', fixedrange=True, autotickangles=[0, 60, 90])  # miring di layar ponsel
    return fig


def kaki_halaman():
    st.divider()
    st.html(
        '<p class="kaki">Data: candlestick BTC/USDT dari Binance (lewat Kaggle), 1 Januari 2018 sampai 15 Maret 2026, waktu UTC. '
        'Dibuat untuk belajar dan bukan saran investasi.<br>'
        f'<a href="{URL_NOTEBOOK}" target="_blank">Notebook analisis lengkap</a> dan '
        f'<a href="{URL_REPO}" target="_blank">repositori GitHub</a></p>')

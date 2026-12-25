"""Gaya bersama semua halaman: warna, format angka Indonesia, grafik, dan kaki halaman."""
import streamlit as st

import perhitungan as p

URL_REPO = 'https://github.com/Archants/BTC-EDA-2018-2026'
URL_NOTEBOOK = f'{URL_REPO}/blob/main/btc_fix.ipynb'

# Satu warna punya satu makna di seluruh dashboard. Semua warna data diuji untuk pembaca buta warna di atas warna panel
WARNA = {
    'btc': '#338ced',          # harga BTC, dan strategi beli sekali
    'cicil': '#e76624',        # strategi cicil modal 12 bulan
    'tren': '#00a888',         # strategi tren MA200
    'volatilitas': '#d28e05',
    'naik': '#5cb531',         # selalu disertai tanda + atau arah batang
    'turun': '#d9405f',        # selalu disertai tanda − atau arah batang, juga untuk drawdown
    'acuan': '#8b9ab8',        # garis pembanding
    'latar': '#0c1426',        # empat warna dasar ini sama dengan .streamlit/config.toml
    'panel': '#151f38',
    'teks': '#eaf0fb',
    'tautan': '#7db7f7',
    'teks_kedua': '#a3b1cc',
    'garis': '#2a385a',
}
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


def tanggal(t, singkat=False):
    bulan = BULAN[t.month - 1]
    return f'{t.day} {bulan[:3] if singkat else bulan} {t.year}'


# ---- Data ----

@st.cache_data
def data_harian():
    return p.muat_harian()


# ---- Komponen ----

def pasang_gaya():
    variabel = ' '.join(f'--{nama.replace("_", "-")}: {kode};' for nama, kode in WARNA.items())
    st.html(f'<style>.stApp {{ {variabel} }}</style>')
    st.html('''<style>
    .stMainBlockContainer { max-width: none; padding: 5rem 5vw; }  /* isi memakai 90% lebar jendela */
    .stMainBlockContainer h1 { max-width: 30em; line-height: 1.15; letter-spacing: -0.02em; text-wrap: balance; }
    .stMainBlockContainer p { max-width: 46rem; }
    .pengantar { font-size: 1.15rem; line-height: 1.5; margin: 0; color: var(--teks-kedua); }

    /* Panel dan susunannya. flex perlu diatur, karena Streamlit mengabaikan height pada wadah */
    .stMainBlockContainer [class*="st-key-panel_"] { flex: 1 1 auto; height: auto; align-self: stretch; padding: 1.4rem 1.5rem; gap: 0.9rem;
                                                     background: var(--panel); border-radius: 10px; }
    .stMainBlockContainer [class*="st-key-panel_"] h3 { padding: 0 0 0.9rem; line-height: 1.3; text-wrap: balance; }
    .stMainBlockContainer [class*="st-key-panel_"] > :last-child:has(.stPageLink) { margin-top: auto; }
    .stMainBlockContainer .st-key-utama, .stMainBlockContainer .st-key-susunan { display: grid; align-items: stretch; gap: 1.1rem; }
    .stMainBlockContainer .st-key-utama > *, .stMainBlockContainer .st-key-susunan > * { align-self: stretch; height: auto; }
    .stMainBlockContainer .st-key-utama { grid-template-columns: minmax(15rem, 1fr) 3.6fr; margin-top: 0.6rem; }
    .stMainBlockContainer .st-key-susunan { grid-template-columns: repeat(3, minmax(0, 1fr)); }

    /* Angka kunci */
    .stMainBlockContainer .st-key-panel_angka > *, .st-key-panel_angka .stHtml { flex: 1 1 auto; height: 100%; }
    .angka-kunci { display: flex; flex-direction: column; justify-content: space-between; gap: 1.5rem; height: 100%; margin: 0 !important; padding: 0 !important; }
    .angka-kunci dt { font-weight: 600; margin: 0; padding: 0; }
    .angka-kunci dd { margin: 0; padding: 0; }
    .angka-kunci .nilai { font-size: clamp(2rem, 2.1vw, 3rem); font-weight: 700; line-height: 1.25; letter-spacing: -0.01em; }
    .angka-kunci > :first-child .nilai { font-size: clamp(2.4rem, 3.5vw, 5rem); line-height: 1.1; letter-spacing: -0.03em; }
    .angka-kunci .arti { font-size: clamp(0.9rem, 0.75vw, 1.1rem); line-height: 1.4; color: var(--teks-kedua); }

    /* Visual kecil: batang perbandingan dan rentang */
    .banding { display: grid; gap: 0.8rem; }
    .banding .baris, .rentang .ujung { display: flex; justify-content: space-between; gap: 1rem; }
    .banding .nama, .rentang .ujung { color: var(--teks-kedua); }
    .banding .nilai { font-weight: 700; white-space: nowrap; }
    .banding .jalur { height: 12px; margin-top: 0.3rem; }
    .banding .jalur.skala { background: var(--garis); border-radius: 0 4px 4px 0; }
    .banding .batang { height: 100%; min-width: 3px; border-radius: 0 4px 4px 0; }
    .rentang .bidang { position: relative; height: 3.6rem; }
    .rentang .nol { position: absolute; top: 1.5rem; bottom: 0; border-left: 1px dashed var(--acuan); }
    .rentang .pita { position: absolute; top: 2.2rem; height: 12px; border-radius: 4px; opacity: 0.5; }
    .rentang .titik { position: absolute; top: calc(2.2rem - 2px); width: 16px; height: 16px; margin-left: -8px; border-radius: 50%;
                      border: 2px solid var(--panel); }
    .rentang .label { position: absolute; top: 0; translate: -50% 0; white-space: nowrap; }
    .rentang .label.nilai { font-weight: 700; translate: 0 0; }

    /* Grafik */
    .stMainBlockContainer [class*="st-key-grafik"] { flex: none; height: clamp(420px, 55vh, 760px); }  /* grafik lebar tidak menjadi gepeng */
    .spikeline:not([stroke-dasharray]) { display: none; }  /* lapisan latar yang digambar Plotly di bawah garis penanda */
    /* Kotak keterangan diberi jarak mendatar dari titik. Di dekat tepi kanan grafik kotaknya pindah ke kiri (x teksnya negatif).
       Jarak tegaknya diatur di kotak_keterangan(), karena Plotly membatalkan geseran tegak dari CSS */
    .hovertext { translate: 14px 0; }
    .hovertext:has(text.nums[x^="-"]) { translate: -14px 0; }

    .stPageLink a { padding: 0; background: none; }
    .stPageLink a p { color: var(--tautan); text-decoration: underline; text-underline-offset: 3px; }
    .kaki { font-size: 0.9rem; line-height: 1.6; color: var(--teks-kedua); }
    .kaki a { color: var(--tautan); }

    @media (max-width: 960px) {
        .stMainBlockContainer .st-key-utama { grid-template-columns: minmax(0, 1fr); }
        .stMainBlockContainer .st-key-susunan { grid-template-columns: repeat(2, minmax(0, 1fr)); }
        .angka-kunci { display: grid; grid-template-columns: repeat(auto-fit, minmax(8.5rem, 1fr)); gap: 1.2rem 1rem; }
        .angka-kunci .nilai, .angka-kunci > :first-child .nilai { font-size: 1.55rem; line-height: 1.25; }
    }
    @media (max-width: 640px) {
        .stMainBlockContainer h1 { font-size: 1.8rem; }
        .stMainBlockContainer .st-key-susunan { grid-template-columns: minmax(0, 1fr); }
        .stMainBlockContainer [class*="st-key-panel_"] { padding: 1.1rem; }
    }
    </style>''')


def pembuka(judul, pengantar):
    """Judul halaman berupa kesimpulannya, diikuti satu kalimat pelengkap."""
    st.title(judul, anchor=False)
    st.html(f'<p class="pengantar">{pengantar}</p>')


def panel(kunci):
    """Wadah berlatar panel. Kunci harus unik di tiap halaman."""
    return st.container(key=f'panel_{kunci}')


def angka_kunci(daftar):
    """Deretan angka kunci, yang pertama paling besar. Tiap isi: (nama, nilai, arti)."""
    st.html('<dl class="angka-kunci">' + ''.join(
        f'<div><dt>{nama}</dt><dd class="nilai">{nilai}</dd><dd class="arti">{arti}</dd></div>'
        for nama, nilai, arti in daftar) + '</dl>')


def batang_banding(baris, warna, skala=None):
    """Batang perbandingan kecil yang dimulai dari nol. Tiap baris: (nama, nilai, tulisan nilai), dan nilainya tidak boleh negatif.

    skala: nilai saat batang penuh. Kalau diisi, jalur penuhnya ikut ditampilkan. Kalau kosong, dipakai nilai terbesar.
    """
    penuh = skala or max(nilai for _, nilai, _ in baris)
    st.html('<div class="banding">' + ''.join(
        f'<div><div class="baris"><span class="nama">{nama}</span><span class="nilai">{tulisan}</span></div>'
        f'<div class="jalur{" skala" if skala else ""}"><div class="batang" style="width:{nilai / penuh * 100:.2f}%;background:{WARNA[warna]}"></div></div></div>'
        for nama, nilai, tulisan in baris) + '</div>')


def rentang(bawah, titik, atas, warna, batas):
    """Selang kepercayaan mendatar dengan garis nol. batas: ujung kiri dan kanan bidang, yaitu -batas dan +batas."""
    letak = [(nilai + batas) / (2 * batas) * 100 for nilai in (bawah, titik, atas)]
    st.html(
        '<div class="rentang"><div class="bidang">'
        '<span class="nol" style="left:50%"></span><span class="label" style="left:50%;translate:-100% 0;padding-right:0.4rem">Nol</span>'
        f'<span class="pita" style="left:{letak[0]:.2f}%;width:{letak[2] - letak[0]:.2f}%;background:{WARNA[warna]}"></span>'
        f'<span class="titik" style="left:{letak[1]:.2f}%;background:{WARNA[warna]}"></span>'
        f'<span class="label nilai" style="left:{letak[1]:.2f}%">{angka(titik, tanda=True)}</span></div>'
        f'<div class="ujung" style="padding:0.2rem {100 - letak[2]:.2f}% 0 {letak[0]:.2f}%">'
        f'<span>{angka(bawah, tanda=True)}</span><span>{angka(atas, tanda=True)}</span></div></div>')


def grafik(fig, judul, keterangan, kunci):
    """Tampilkan grafik Plotly dengan gaya bersama. Keterangan dibaca oleh pembaca layar, kunci harus unik di tiap halaman."""
    st.subheader(judul, anchor=False)
    fig.update_layout(
        template='none', separators=',.',
        font=dict(family=HURUF, size=14, color=WARNA['teks']),
        paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
        margin=dict(l=8, r=8, t=16, b=100),
        legend=dict(orientation='h', x=0, xanchor='left', y=0, yref='container', yanchor='bottom'),
        modebar=dict(bgcolor='rgba(0,0,0,0)', color=WARNA['acuan'], activecolor=WARNA['btc']),
        hoverlabel=dict(showarrow=False, bgcolor=WARNA['latar'], bordercolor=WARNA['acuan'], font=dict(family=HURUF, size=14, color=WARNA['teks']), align='left'),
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


def kaki_halaman():
    st.divider()
    st.html(
        '<p class="kaki">Data: candlestick BTC/USDT dari Binance (lewat Kaggle), 1 Januari 2018 sampai 15 Maret 2026, waktu UTC. '
        'Dibuat untuk belajar dan bukan saran investasi.<br>'
        f'<a href="{URL_NOTEBOOK}" target="_blank">Notebook analisis lengkap</a> dan '
        f'<a href="{URL_REPO}" target="_blank">repositori GitHub</a></p>')

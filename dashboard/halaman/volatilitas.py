"""Halaman Volatilitas: volatilitas per tahun, volatilitas dari waktu ke waktu, dan gejolak yang datang beruntun."""
import plotly.graph_objects as go
import streamlit as st

import perhitungan as p
import tampilan as t

harian = t.data_harian()
log_return = harian['Log return']
sebelum, sesudah = p.volatilitas(log_return['2018':'2022']), p.volatilitas(log_return['2023':'2025'])
seluruh = p.volatilitas(log_return)

t.pembuka(
    'Pasar lebih tenang pada 2023–2025, tetapi gejolak tetap datang beruntun',
    'Volatilitas 2023–2025 sekitar 40% lebih rendah daripada 2018–2022. '
    'Volatilitas berarti besar naik-turunnya harga, tanpa melihat arahnya, dan di sini ditulis dalam persen per tahun.')


# ---- Volatilitas per tahun ----

def per_hari(volatilitas):
    """Volatilitas per tahun dikembalikan ke ukuran harian."""
    return t.persen(volatilitas / p.HARI_SETAHUN ** 0.5, 1)


t.angka_kunci([
    ('Volatilitas 2018–2022', t.persen(sebelum), f'Kira-kira {per_hari(sebelum)} per hari'),
    ('Volatilitas 2023–2025', t.persen(sesudah), f'Kira-kira {per_hari(sesudah)} per hari'),
    ('Perubahan', t.persen(sesudah / sebelum - 1, 1), '2023–2025 dibandingkan 2018–2022'),
])


def grafik_tahunan():
    tahunan = p.volatilitas_per_tahun(log_return)
    fig = t.batang_tahunan(tahunan * 100, t.WARNA['volatilitas'], (0, 102), [
        f"{tahun}{' (sampai 15 Maret)' if tahun == 2026 else ''}<br><b>{t.persen(nilai)}</b> per tahun<br>Kira-kira {per_hari(nilai)} per hari"
        for tahun, nilai in tahunan.items()])
    fig.update_layout(yaxis=dict(title_text='Volatilitas (% per tahun)', tickvals=[0, 20, 40, 60, 80, 100]))
    return fig


t.grafik(grafik_tahunan(), 'Tiga tahun paling tenang adalah 2023, 2024, dan 2025',
         'Grafik batang volatilitas BTC per tahun: 2018 84%, 2019 68%, 2020 81%, 2021 81%, 2022 64%, 2023 44%, 2024 53%, 2025 42%, '
         'dan 2026 sampai 15 Maret 62%.', 'tahunan')
st.markdown(
    'Penurunannya belum terbukti terjadi sedikit demi sedikit setiap tahun. Volatilitas 2024 lebih tinggi daripada 2023, '
    'dan satu pergeseran sekitar Oktober 2022 sedikit lebih cocok dengan data daripada penurunan bertahap.')
st.markdown(
    'Volatilitas 2026 sudah mencapai 62,26%. Angka ini baru mencakup 74 hari, jadi tidak sebanding dengan tahun penuh.')


# ---- Volatilitas dari waktu ke waktu ----

EWMA = 'EWMA'  # pilihan lainnya adalah jumlah hari


def grafik_waktu(vol, nama):
    atas = vol.max() * 1.15
    fig = go.Figure()
    fig.add_scatter(x=[vol.index[0], vol.index[-1]], y=[seluruh, seluruh], name=f'Seluruh periode ({t.persen(seluruh)})', mode='lines',
                    line=dict(color=t.WARNA['acuan'], width=1.3, dash='5px,3px'), hoverinfo='skip')
    fig.add_scatter(x=vol.index, y=vol, name=f'Volatilitas {nama}', mode='lines',
                    line=dict(color=t.WARNA['volatilitas'], width=1.6), hoverinfo='none')
    terisi = vol.dropna()
    t.kotak_keterangan(fig, terisi.index, terisi / atas,
                       [f'{t.tanggal(hari)}<br><b>{t.persen(nilai)}</b> per tahun<br>Volatilitas {nama}' for hari, nilai in terisi.items()])
    fig.add_annotation(x=vol.idxmax(), y=vol.max(), text='Setelah 12 Maret 2020', showarrow=False, xanchor='left', yanchor='bottom', yshift=2,
                       font=dict(size=14, weight=600))
    fig.update_layout(yaxis=dict(title_text='Volatilitas (% per tahun)', range=[0, atas], fixedrange=True, tickformat='.0%'))
    t.sumbu_tanggal(fig)
    fig.update_xaxes(range=[vol.index[0], vol.index[-1]])  # sama untuk semua pilihan, walaupun awal garisnya berbeda
    return fig


@st.fragment
def bagian_waktu():
    st.subheader('Satu hari pada Maret 2020 mendorong volatilitas ke tingkat tertingginya', anchor=False)
    pilihan = st.radio('Cara menghitung volatilitas', [EWMA, 90, 365], horizontal=True,
                       format_func=lambda x: 'Terkini (EWMA)' if x == EWMA else f'{x} hari terakhir')
    if pilihan == EWMA:
        vol, nama = p.volatilitas_ewma(log_return), EWMA
    else:
        vol, nama = p.volatilitas_rolling(log_return, pilihan), f'{pilihan} hari'
    t.angka_kunci([
        (f'Tertinggi ({nama})', t.persen(vol.max()), t.tanggal(vol.idxmax())),
        (f'Terendah ({nama})', t.persen(vol.min()), t.tanggal(vol.idxmin())),
        (f'Akhir data ({nama})', t.persen(vol.iloc[-1]), t.tanggal(vol.index[-1])),
    ])
    t.grafik(grafik_waktu(vol, nama), None,
             f'Grafik garis volatilitas BTC ({nama}), 2018 sampai 2026. Tertinggi {t.persen(vol.max())} pada {t.tanggal(vol.idxmax())}, '
             f'terendah {t.persen(vol.min())} pada {t.tanggal(vol.idxmin())}.', 'waktu')


bagian_waktu()
st.markdown(
    '**EWMA** memberi bobot terbesar pada hari terbaru, lalu pengaruh hari yang lebih lama memudar pelan-pelan. '
    'Karena itu garisnya cocok untuk melihat kapan gejolak muncul dan mereda. '
    'Pilihan 90 dan 365 hari menghitung semua hari dengan bobot sama, sehingga lebih cocok untuk melihat tingkat gejolak jangka panjang.')
st.markdown(
    'Pada pilihan 90 dan 365 hari, garisnya bisa anjlok tanpa ada perubahan di pasar. Pada 12 Maret 2020 harga turun 39,50% dalam sehari, '
    'dan garisnya langsung turun begitu hari itu tidak lagi masuk hitungan.')


# ---- Gejolak beruntun ----

semua, setelah = p.peluang_ekstrem(log_return)
st.subheader('Hari ekstrem 2,4 kali lebih mungkin terjadi setelah hari ekstrem', anchor=False)
t.angka_kunci([
    ('Peluang pada semua hari', t.persen(semua), '150 dari 2.996 hari termasuk ekstrem'),
    ('Peluang sehari setelah hari ekstrem', t.persen(setelah), 'Hari berikutnya juga ekstrem'),
])
st.markdown(
    '**Hari ekstrem** adalah 5% hari dengan gerak harga terbesar, yaitu naik atau turun sekitar 7% atau lebih. '
    'Pengaruhnya melemah dari hari ke hari, tetapi masih terlihat sampai sekitar 30 hari.')
st.markdown(
    'Yang beruntun adalah besar geraknya, bukan arahnya. Arah harga hari ini hampir tidak berhubungan dengan arah besok (korelasi −0,067, '
    'dan 0 berarti tidak ada hubungan). Peluang 12,00% juga berarti sebagian besar hari ekstrem tidak langsung diikuti hari ekstrem lain.')


st.header('Sebelum memakai hasil ini', anchor=False)
st.markdown(
    'Delapan tahun data belum cukup untuk menyimpulkan bahwa pasar akan terus tenang, dan analisis ini tidak menjelaskan penyebab turunnya volatilitas. '
    'Gejolak yang beruntun adalah keterkaitan antar hari, bukan sebab-akibat.')
st.page_link('halaman/data_keterbatasan.py', label='Buka Data dan Keterbatasan')

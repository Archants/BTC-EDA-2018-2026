"""Dashboard analisis harga Bitcoin 2018-2026.

Jalankan dari root proyek: streamlit run dashboard/app.py
"""
import streamlit as st

import tampilan as t

st.set_page_config(page_title='Analisis Bitcoin 2018–2026', page_icon=':material/currency_bitcoin:', layout='wide')
t.pasang_gaya()

halaman = st.navigation([
    st.Page('halaman/ringkasan.py', title='Ringkasan', default=True),
    st.Page('halaman/return_risiko.py', title='Return dan Risiko'),
    st.Page('halaman/volatilitas.py', title='Volatilitas'),
    st.Page('halaman/aktivitas_pasar.py', title='Aktivitas Pasar'),
    st.Page('halaman/simulasi_strategi.py', title='Simulasi Strategi'),
    st.Page('halaman/data_keterbatasan.py', title='Data dan Keterbatasan'),
], position='top')
halaman.run()
t.kaki_halaman()

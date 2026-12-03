from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components
st.set_page_config(page_title='Derechos. Son tuyos. Defiéndelos.',layout='wide',initial_sidebar_state='collapsed')
st.markdown('''<style>html,body,[data-testid="stAppViewContainer"]{overflow:hidden!important}iframe[title="streamlit.components.v1.html"]{position:fixed!important;inset:0!important;width:100vw!important;height:100dvh!important;border:0!important;z-index:9999}header[data-testid="stHeader"]{display:none}</style>''',unsafe_allow_html=True)
components.html(Path(__file__).with_name('index.html').read_text(encoding='utf-8'),height=800,scrolling=True)

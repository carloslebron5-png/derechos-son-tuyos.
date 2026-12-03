from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title='Derechos. Son tuyos. Defiéndelos.',
    layout='wide',
    initial_sidebar_state='collapsed',
)

# The game owns the viewport; Streamlit's outer shell must not add top spacing.
st.markdown('''<style>
html, body, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
    margin: 0 !important; padding: 0 !important; overflow: hidden !important;
}
[data-testid="stMainBlockContainer"], .block-container {
    padding: 0 !important; margin: 0 !important; max-width: none !important;
}
header[data-testid="stHeader"], [data-testid="stToolbar"] { display: none !important; }
iframe[title="streamlit.components.v1.html"], iframe[data-testid="stIFrame"] {
    position: fixed !important; inset: 0 !important;
    width: 100vw !important; height: 100vh !important; height: 100dvh !important;
    max-width: none !important; margin: 0 !important; padding: 0 !important;
    border: 0 !important; display: block !important; z-index: 9999 !important;
}
</style>''', unsafe_allow_html=True)

components.html(
    Path(__file__).with_name('index.html').read_text(encoding='utf-8'),
    height=800,
    scrolling=True,
)

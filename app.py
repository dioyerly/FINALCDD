from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Tarifa social y colectivos · AMBA 2013-2019", page_icon="🚌", layout="wide")

# Ocultar el menú, el encabezado y los márgenes de Streamlit para que la presentación ocupe toda la pantalla
st.markdown("""<style>
#MainMenu, header, footer {visibility:hidden;}
.block-container {padding:0 !important; max-width:100% !important;}
[data-testid="stAppViewContainer"] {background:#0A1020;}
iframe {border:none;}
</style>""", unsafe_allow_html=True)

ALTO = 880  # alto de la presentación en píxeles
html = Path(__file__).with_name("presentacion.html").read_text(encoding="utf-8")
components.html(html, height=ALTO, scrolling=False)

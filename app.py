from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="My Tools", page_icon="🧰", layout="wide")

html_path = Path(__file__).parent / "index.html"
html_content = html_path.read_text(encoding="utf-8")

# Option A: Embed in an iframe with enough height and scrolling for all cards
components.html(html_content, height=950, scrolling=True)

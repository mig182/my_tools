from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="My Tools", page_icon="🧰", layout="wide", )

html_file = Path(__file__).parent / "index.html"
html_content = html_file.read_text(encoding="utf-8")

components.html(html_content, height=1100, scrolling=True)

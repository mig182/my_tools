from pathlib import Path
import streamlit as st

icon_path = Path(__file__).parent / "favicon.ico"

st.set_page_config(page_title="My Tools", page_icon=str(icon_path) if icon_path.exists() else "🧰", layout="wide", )

html_path = Path(__file__).parent / "index.html"

if not html_path.exists():
    st.error(f"Missing `index.html` at `{html_path}`")
    st.stop()

html_content = html_path.read_text(encoding="utf-8")
st.html(html_content)

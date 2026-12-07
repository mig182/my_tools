from pathlib import Path

import streamlit as st

icon_path = Path(__file__).parent / "favicon.ico"

st.set_page_config(page_title="My Tools", page_icon=str(icon_path) if icon_path.exists() else "🧰", layout="wide", )

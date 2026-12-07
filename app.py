from pathlib import Path
import streamlit as st

icon_path = Path(__file__).parent / "favicon.ico"

st.set_page_config(page_title="My Tools", page_icon=str(icon_path) if icon_path.exists() else "🧰", layout="wide", )

st.markdown("""
    <style>
        .stApp {
            background-color: #f4f6fb;
            color: #0f172a;
        }
        .block-container {
            max-width: 1040px;
            padding-top: 2rem;
            padding-bottom: 3rem;
        }
    </style>
    """, unsafe_allow_html=True, )

BASE_URL = "https://mig182.github.io/my_tools"

TOOLS = [{"title": "Price Comparator", "icon": "🏷️", "category": "Markets & Finance", "tag": "Shopping",
    "desc": "Compare equivalent unit prices across multiple shops to spot better deals.",
    "url": f"{BASE_URL}/price-comparator/", },
    {"title": "Stock Target (Individual)", "icon": "🎯", "category": "Markets & Finance", "tag": "Markets",
        "desc": "Calculate individual stock target levels and upside/downside scenarios.",
        "url": f"{BASE_URL}/stock-target-indv-clear/", },
    {"title": "Currency Convertor", "icon": "💱", "category": "Converters", "tag": "Converters",
        "desc": "Convert amounts across currencies quickly and cleanly.", "url": f"{BASE_URL}/curr-conv/", },
    {"title": "Length Conversion", "icon": "📏", "category": "Converters", "tag": "Converters",
        "desc": "Convert between metric and imperial length units with precision.",
        "url": f"{BASE_URL}/length-conv/", },
    {"title": "Weight Conversion", "icon": "⚖️", "category": "Converters", "tag": "Converters",
        "desc": "Convert grams, kilograms, pounds, and ounces effortlessly.", "url": f"{BASE_URL}/weight-conv/", },
    {"title": "Area Conversion", "icon": "📐", "category": "Converters", "tag": "Converters",
        "desc": "Convert square meters, square feet, acres, and land measurements.", "url": f"{BASE_URL}/area-conv/", },
    {"title": "Volume Conversion", "icon": "🧪", "category": "Converters", "tag": "Converters",
        "desc": "Convert liters, milliliters, gallons, and cubic measurements.", "url": f"{BASE_URL}/vol-conv/", },
    {"title": "Interest Calculation", "icon": "🧮", "category": "Markets & Finance", "tag": "Finance",
        "desc": "Compute simple and compound interest across custom tenures and rates.",
        "url": f"{BASE_URL}/int-calc/", },
    {"title": "G-Sec Calculations", "icon": "🏛️", "category": "Markets & Finance", "tag": "Fixed Income",
        "desc": "Calculate government security yields, pricing, and cash flows.", "url": f"{BASE_URL}/gsec-calc/", },
    {"title": "Test Tool", "icon": "🔬", "category": "Labs", "tag": "Experimental",
        "desc": "Sandbox space for testing new calculators and experimental utilities.",
        "url": f"{BASE_URL}/test/", }, ]

st.title("🧰 My Tools")
st.caption("Quick-access calculators, market targets, and unit conversion utilities.")

c1, c2 = st.columns([2, 2])
with c1:
    query = st.text_input("Search tools", placeholder="Search by name or description...").strip().lower()
with c2:
    category = st.radio("Category", ["All", "Markets & Finance", "Converters", "Labs"], horizontal=True, )

filtered = [t for t in TOOLS if (category == "All" or t["category"] == category) and (
            not query or query in t["title"].lower() or query in t["desc"].lower())]

if not filtered:
    st.info("No matching tools found.")
else:
    cols = st.columns(3)
    for idx, tool in enumerate(filtered):
        with cols[idx % 3]:
            with st.container(border=True):
                st.markdown(f"### {tool['icon']} {tool['title']}")
                st.caption(tool["tag"])
                st.write(tool["desc"])
                st.link_button("Open Tool →", tool["url"], use_container_width=True, type="primary")

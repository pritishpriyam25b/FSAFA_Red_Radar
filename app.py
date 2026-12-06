"""RedFlag Radar on Streamlit.

The dashboard is a self-contained HTML/JavaScript app (scoring engine, data,
guided tour and FSAFA Wizard all inside one file). Streamlit hosts it and adds
a sidebar with the supporting files.
"""
import re
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

ROOT = Path(__file__).parent


BUILD_RE = re.compile(r'<meta name="rfr-build" content="([^"]+)"')


def build_of(path: Path) -> str:
    """Build stamp written into the dashboard file ("" for files made before 6 Dec)."""
    with path.open(encoding="utf-8", errors="ignore") as f:
        m = BUILD_RE.search(f.read(4000))
    return m.group(1) if m else ""


def find_dashboard():
    """Newest dashboard file anywhere in the repo, however it was uploaded."""
    hits = [h for h in ROOT.rglob("*.html") if ".streamlit" not in h.parts]
    if not hits:
        return None
    return max(hits, key=lambda h: (build_of(h), "RedFlag_Radar_Dashboard" in h.name))


def find(name: str, folder: str):
    """Find a file in its folder or anywhere in the repo, however it was uploaded."""
    direct = ROOT / folder / name
    if direct.exists():
        return direct
    for hit in sorted(ROOT.rglob(name)):
        return hit
    for hit in sorted(ROOT.rglob("*" + Path(name).suffix)):
        if ".streamlit" not in hit.parts:
            return hit
    return None


DASHBOARD = find_dashboard()
WORKBOOK = find("RedFlag_Radar_Data_and_Calculations.xlsx", "data")

st.set_page_config(
    page_title="RedFlag Radar | Lender Early-Warning Score",
    page_icon="🚩",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Let the dashboard use the full page width and height.
st.markdown(
    """
    <style>
      .block-container {padding: 3.2rem 0.8rem 0 0.8rem; max-width: 100%;}
      footer {visibility: hidden;}
      iframe {border-radius: 12px; border: 1px solid #1f4266;}
    </style>
    """,
    unsafe_allow_html=True,
)


def load_dashboard() -> str:
    # Read fresh on every run: a cached copy survives redeploys and would hide updates.
    return Path(DASHBOARD).read_text(encoding="utf-8")


def load_bytes(path: Path) -> bytes:
    return path.read_bytes()


with st.sidebar:
    st.markdown("### RedFlag Radar")
    st.caption(
        "Lender Early-Warning Score for bank and NBFC credit officers. "
        "FSAFA Working with AI project, IIM Ranchi."
    )
    height = st.slider("Dashboard height (px)", 700, 1600, 920, 20)
    st.divider()
    st.markdown("**Supporting files**")
    if WORKBOOK:
        st.download_button(
            "Data and calculations (.xlsx)",
            load_bytes(WORKBOOK),
            file_name=WORKBOOK.name,
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True,
        )
    else:
        st.caption("Workbook not found in the repository: upload RedFlag_Radar_Data_and_Calculations.xlsx to show this download.")
    if DASHBOARD:
        st.download_button(
            "Offline dashboard (.html)",
            load_bytes(DASHBOARD),
            file_name=DASHBOARD.name,
            mime="text/html",
            use_container_width=True,
        )
    st.divider()
    if DASHBOARD:
        st.caption(f"Dashboard build: {build_of(DASHBOARD) or 'older than 6 Dec 2026'}")
    st.caption(
        "Sign in with any display name and a role. Decisions, uploads and the "
        "audit trail are saved in your browser. To see maker-checker, switch "
        "role and sign in under a second name as Credit Approver."
    )

if DASHBOARD is None:
    st.error(
        "RedFlag_Radar_Dashboard.html was not found in the repository. "
        "Upload it (in a folder called dashboard, or next to app.py) and reboot the app."
    )
    st.stop()

if not build_of(DASHBOARD):
    st.warning(
        "This is an older copy of RedFlag_Radar_Dashboard.html, in which the left menu does not work on Streamlit. "
        "Replace it in the repository with the latest file."
    )

components.html(load_dashboard(), height=height, scrolling=True)

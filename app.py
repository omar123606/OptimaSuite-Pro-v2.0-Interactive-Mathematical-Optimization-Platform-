"""
app.py
OptimaSuite Pro — Main Application Entry Point
"""
import streamlit as st

# ── Page config (must be first Streamlit call) ──────────────
st.set_page_config(
    page_title="OptimaSuite Pro",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Imports after page config ────────────────────────────────
from utils.styling import load_css, sidebar_brand
from pages import home, gaussian, linear_programming, gradient_descent, newton_method, lagrange

# ── Apply global CSS ─────────────────────────────────────────
load_css()

# ── Navigation map ───────────────────────────────────────────
PAGES = {
    "🏠  Home":                    home,
    "🔢  Gaussian Elimination":    gaussian,
    "📐  Linear Programming":      linear_programming,
    "⬇️  Gradient Descent":        gradient_descent,
    "📈  Newton's Method":         newton_method,
    "🎯  Lagrange Multipliers":    lagrange,
}

# ── Sidebar ──────────────────────────────────────────────────
sidebar_brand()

st.sidebar.markdown(
    "<div style='font-family:Orbitron,monospace;font-size:11px;"
    "color:#00d4ff;letter-spacing:2px;margin-bottom:12px'>📍 NAVIGATION</div>",
    unsafe_allow_html=True,
)

selected = st.sidebar.radio(
    label="",
    options=list(PAGES.keys()),
    label_visibility="collapsed",
)

# ── Status indicator ─────────────────────────────────────────
st.sidebar.markdown("<br>", unsafe_allow_html=True)
st.sidebar.markdown("""
<div style="background:rgba(0,212,255,0.05);border:1px solid rgba(0,212,255,0.15);
            border-radius:10px;padding:14px;margin-top:10px">
    <div style="font-family:'Orbitron',monospace;font-size:10px;color:#00d4ff;
                letter-spacing:2px;margin-bottom:8px">● SYSTEM STATUS</div>
    <div style="font-family:'JetBrains Mono',monospace;font-size:11px;
                color:#475569;line-height:1.9">
        Engine: <span style="color:#00ff88">ONLINE</span><br>
        Solvers: <span style="color:#00ff88">5 ACTIVE</span><br>
        SymPy: <span style="color:#00ff88">LOADED</span><br>
        Plotly: <span style="color:#00ff88">READY</span>
    </div>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("""
<div style="margin-top:20px;font-family:'JetBrains Mono',monospace;font-size:10px;
            color:#1e293b;text-align:center">
    OptimaSuite Pro v2.0<br>Built with Streamlit + SymPy
</div>
""", unsafe_allow_html=True)

# ── Render active page ───────────────────────────────────────
PAGES[selected].render()

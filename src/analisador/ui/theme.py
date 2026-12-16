"""Cool-toned sidebar styling, dark mode toggle, and Altair theme helper."""

from __future__ import annotations

from typing import cast

import altair as alt
import streamlit as st

from analisador.ui.state import STATE_DARK_MODE

_LIGHT_SIDEBAR_CSS = """
:root { color-scheme: light; }
.stApp, [data-testid="stAppViewContainer"],
[data-testid="stHeader"], [data-testid="stMain"] {
    background-color: #FFFFFF !important;
    color: #0F172A !important;
}
section[data-testid="stSidebar"] {
    background-color: #13263E !important;
    border-right: 1px solid #243B55;
}
section[data-testid="stSidebar"] :is(a, span, label, p) {
    color: #F1F5F9 !important;
}
section[data-testid="stSidebar"] a:hover {
    background-color: #1A3352 !important;
}
section[data-testid="stSidebar"] :is(a[aria-current="page"], [aria-selected="true"]) {
    background-color: #1E3A5F !important;
    color: #FFFFFF !important;
}
section[data-testid="stSidebar"] hr { border-color: #243B55; }
"""

_DARK_THEME_CSS = """
:root { color-scheme: dark; }
.stApp, [data-testid="stAppViewContainer"],
[data-testid="stHeader"], [data-testid="stMain"] {
    background-color: #0B1220 !important;
    color: #FFFFFF !important;
}
[data-testid="stMain"] :is(h1, h2, h3, h4, p, label, span, li, small) {
    color: #FFFFFF !important;
}
[data-testid="stCaptionContainer"],
[data-testid="stCaptionContainer"] p,
[data-testid="stFileUploaderDropzoneInstructions"] :is(div, span, small) {
    color: #F1F5F9 !important;
    opacity: 1 !important;
}
section[data-testid="stSidebar"] {
    background-color: #081120 !important;
    border-right: 1px solid #1E2D45;
}
section[data-testid="stSidebar"] :is(a, span, label, p) {
    color: #FFFFFF !important;
}
section[data-testid="stSidebar"] a:hover {
    background-color: #102036 !important;
}
section[data-testid="stSidebar"] :is(a[aria-current="page"], [aria-selected="true"]) {
    background-color: #132238 !important;
    color: #FFFFFF !important;
}
section[data-testid="stSidebar"] hr { border-color: #1E2D45; }
[data-testid="stFileUploaderDropzone"], [data-testid="stFileUploader"] section,
[data-testid="stExpander"], [data-testid="stExpanderDetails"],
[data-testid="stSelectbox"] .react-aria-ComboBox > [role="group"],
[data-testid="stMultiSelect"] [data-rac][role="group"],
[data-testid="stDateInputField"],
[data-testid="stTextInput"] > div > div,
[data-testid="stTextInput"] [data-baseweb="base-input"],
.react-aria-Popover, [role="listbox"], [data-testid="stAlert"],
[data-testid="stBaseButton-secondary"], [data-testid="stDownloadButton"] button,
[data-testid="stFileUploader"] button {
    background-color: #141F33 !important;
    border-color: #334B6E !important;
    color: #FFFFFF !important;
}
[data-testid="stMultiSelectTagsContainer"],
[data-testid="stMultiSelect"] span[role="group"],
[data-testid="stSelectbox"] button, [data-testid="stMultiSelect"] button,
[data-testid="stDateInputField"] :is(div, span),
[data-testid="stMain"] :is(input, textarea) {
    background-color: transparent !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    caret-color: #60A5FA !important;
}
[data-testid="stMain"] :is(input, textarea)::placeholder {
    color: #CBD5E1 !important;
    -webkit-text-fill-color: #CBD5E1 !important;
}
[data-testid="stMultiSelect"] [data-tag] {
    background-color: #1D4ED8 !important;
    border-color: #1D4ED8 !important;
    color: #FFFFFF !important;
}
[data-testid="stMultiSelect"] [data-tag] :is(span, button, svg) {
    background-color: transparent !important;
    color: #FFFFFF !important;
    fill: #FFFFFF !important;
}
[role="option"] {
    background-color: #141F33 !important;
    color: #FFFFFF !important;
}
[role="option"]:is(:hover, [data-focused="true"], [aria-selected="true"]) {
    background-color: #1E2D45 !important;
}
[data-testid="stSelectbox"] svg, [data-testid="stMultiSelect"] svg,
[data-testid="stDateInput"] svg, [data-testid="stTooltipIcon"] svg,
[data-testid="stExpander"] summary svg, [data-testid="stFileUploader"] svg {
    fill: #F1F5F9 !important;
    color: #F1F5F9 !important;
}
button[data-baseweb="tab"], button[data-baseweb="tab"] p {
    color: #E2E8F0 !important;
}
button[data-baseweb="tab"][aria-selected="true"],
button[data-baseweb="tab"][aria-selected="true"] p {
    color: #60A5FA !important;
    border-bottom-color: #60A5FA !important;
}
[data-testid="stMetricLabel"] p { color: #F1F5F9 !important; opacity: 1 !important; }
[data-testid="stMetricValue"] { color: #FFFFFF !important; }
[data-testid="stDataFrame"] {
    filter: invert(0.91) hue-rotate(180deg);
    border-radius: 0.5rem;
    overflow: hidden;
}
code { background-color: #141F33 !important; color: #93C5FD !important; }
"""


def is_dark_mode() -> bool:
    """Return True when dark mode is enabled in session state."""
    return bool(st.session_state.get(STATE_DARK_MODE, False))


def render_sidebar_theme_controls() -> bool:
    """Render the light/dark toggle in the sidebar and inject matching CSS."""
    if STATE_DARK_MODE not in st.session_state:
        st.session_state[STATE_DARK_MODE] = False
    with st.sidebar:
        dark_enabled = st.toggle("Modo escuro", key=STATE_DARK_MODE)
    css = _DARK_THEME_CSS if dark_enabled else _LIGHT_SIDEBAR_CSS
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)
    return bool(dark_enabled)


def apply_chart_theme[TChart: (alt.Chart, alt.LayerChart)](
    chart: TChart, *, dark_mode: bool | None = None
) -> TChart:
    """Apply dark palette configuration to an Altair chart when dark mode is active."""
    use_dark = is_dark_mode() if dark_mode is None else dark_mode
    if not use_dark:
        return chart
    styled = (
        chart.properties(background="#0B1220")
        .configure_axis(
            labelColor="#F1F5F9",
            titleColor="#FFFFFF",
            gridColor="#1E293B",
            domainColor="#334155",
            tickColor="#334155",
        )
        .configure_legend(
            labelColor="#F1F5F9",
            titleColor="#FFFFFF",
        )
        .configure_view(strokeOpacity=0)
    )
    return cast(TChart, styled)


__all__ = [
    "apply_chart_theme",
    "is_dark_mode",
    "render_sidebar_theme_controls",
]

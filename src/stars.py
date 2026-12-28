"""Animated star background."""

import streamlit as st

STARS = """
<style>
.stApp {
    background-color: #070B1F;
    background-image:
        radial-gradient(2px 2px at 30px 40px, #FFFFFF, transparent),
        radial-gradient(1px 1px at 120px 160px, #C7D2FE, transparent),
        radial-gradient(1.5px 1.5px at 200px 90px, #FFFFFF, transparent),
        radial-gradient(1px 1px at 70px 210px, #A5F3FC, transparent),
        radial-gradient(1px 1px at 160px 20px, #FFFFFF, transparent);
    background-size: 250px 250px, 250px 250px, 350px 350px, 350px 350px, 150px 150px;
    animation: move-stars 40s linear infinite;
}
/* Each layer moves by whole tiles, so the loop has no jump */
@keyframes move-stars {
    from { background-position: 0 0, 0 0, 0 0, 0 0, 0 0; }
    to {
        background-position: -500px 1000px, -250px 500px, -350px 700px,
            0 350px, 0 300px;
    }
}
.stApp::after {
    content: "";
    position: fixed;
    top: 8%;
    left: 110%;
    width: 160px;
    height: 2px;
    background: linear-gradient(90deg, #FFFFFF, transparent);
    transform: rotate(-25deg);
    pointer-events: none;
    animation: shooting-star 7s ease-in infinite;
}
@keyframes shooting-star {
    0% { left: 110%; top: 5%; opacity: 1; }
    20%, 100% { left: -20%; top: 65%; opacity: 0; }
}
[data-testid="stHeader"] { background: transparent; }
[data-testid="stMetric"], [data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(30, 41, 75, 0.75) !important;
    box-shadow: 0 0 22px rgba(99, 102, 241, 0.25) !important;
}
@media (prefers-reduced-motion: reduce) {
    .stApp, .stApp::after { animation: none; }
}
</style>
"""


def show_stars() -> None:
    """Add the moving stars behind the app."""
    st.markdown(STARS, unsafe_allow_html=True)

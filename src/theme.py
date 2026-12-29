"""Look of the app: a resume screening theme."""

import streamlit as st

PAGE = """
<style>
.banner {display:flex; justify-content:space-between; align-items:center; gap:1rem;
background:linear-gradient(120deg,#0F2A5F,#2563EB); border-radius:18px;
padding:1.6rem 2rem; margin-bottom:1rem; color:white;}
.banner h2 {color:white; margin:0; padding:0; font-size:2.2rem;}
.banner p {margin:.4rem 0 0; opacity:.9;}
.sheets {display:flex; gap:12px;}
.sheet {position:relative; overflow:hidden; width:74px; height:96px; background:white;
border-radius:8px; padding:10px; box-shadow:0 8px 18px rgba(0,0,0,.25);}
.sheet i {display:block; width:22px; height:22px; border-radius:50%; background:#93C5FD;}
.sheet b {display:block; height:5px; margin-top:8px; border-radius:3px; background:#CBD5E1;}
.sheet b.short {width:60%;}
.sheet em {position:absolute; top:8px; right:8px; color:#16A34A; font-style:normal;
font-weight:bold; font-size:18px;}
.sheet::after {content:""; position:absolute; left:0; right:0; top:0; height:3px;
background:#22D3EE; box-shadow:0 0 12px 3px #22D3EE; animation:scan 2.4s ease-in-out infinite;}
.sheet:nth-child(2)::after {animation-delay:.4s;}
.sheet:nth-child(3)::after {animation-delay:.8s;}
@keyframes scan {0%,100% {top:0;} 50% {top:93px;}}
@media (max-width:700px) {.sheets {display:none;}}
</style>
"""

SHEET = (
    '<div class="sheet"><i></i><em>&#10003;</em><b></b><b class="short"></b>'
    '<b></b><b class="short"></b></div>'
)

BANNER = (
    '<div class="banner"><div><h2>TalentLens AI</h2>'
    "<p>Upload resumes. Match skills. Shortlist the right candidates faster.</p></div>"
    f'<div class="sheets">{SHEET * 3}</div></div>'
)


def show_theme() -> None:
    """Show the page style and the banner with scanning resumes."""
    st.markdown(PAGE + BANNER, unsafe_allow_html=True)

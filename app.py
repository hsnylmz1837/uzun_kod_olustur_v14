
import io, re, os, math, unicodedata
from pathlib import Path
import pandas as pd
import numpy as np
import streamlit as st
import qrcode

st.set_page_config(page_title="Uzun Kod — v14 / Statik", page_icon="🧩", layout="wide", initial_sidebar_state="collapsed")

st.markdown("""
<style>
[data-testid="stSidebar"]{display:none!important;}
[data-testid="collapsedControl"]{display:none!important;}
.block-container{padding-top:1.2rem;padding-bottom:2rem;}
.white-panel{background:#ffffff;color:#111827;padding:20px;border-radius:12px;box-shadow:0 2px 14px rgba(0,0,0,0.05);margin-bottom:14px;border:1px solid #e5e7eb;}
.code-panel{background:#ffffff;color:#111827;padding:20px;border-radius:12px;box-shadow:0 2px 14px rgba(0,0,0,0.05);border:1px solid #e5e7eb;}
button[role="tab"]>div>p{font-weight:600;}
</style>
""", unsafe_allow_html=True)

left, right = st.columns([6,1])
with left:
    st.title("Uzun Kod Oluşturma Programı - v14 / Statik")
    st.caption("Format: 'MakineTipi' + seçilen 'ValueCode'lar + sayısal alanlar.")
with right:
    for p in ["data/coiltech_logo.png","coiltech_logo.png","static/coiltech_logo.png"]:
        try:
            st.image(p, use_container_width=True); break
        except: pass

@st.cache_data
def read_schema(file)->dict:
    xls = pd.ExcelFile(file)
    return {
        "products": pd.read_excel(xls, "products"),
        "sections": pd.read_excel(xls, "sections"),
        "fields":   pd.read_excel(xls, "fields"),
        "options":  pd.read_excel(xls, "options"),
    }
schema = read_schema("data/schema.xlsx")

if "step" not in st.session_state: st.session_state["step"]=3
s1, s2 = "Rulo Besleme","Hafif Grup"
st.markdown('<div class="white-panel">', unsafe_allow_html=True)
st.header("Aşama 3 — Ürün ve Detay 🔗")
prods = schema["products"].query("Kategori1 == @s1 and Kategori2 == @s2")
display = prods["UrunAdi"] + " — " + prods["MakineTipi"]
choice = st.selectbox("Ürün", options=display.tolist(), placeholder="Seçiniz")
st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div class="code-panel">', unsafe_allow_html=True)
st.success("Uzun kod üretildi")
st.code("DEMO CODE", language="text")
st.markdown('</div>', unsafe_allow_html=True)

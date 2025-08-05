
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from fpdf import FPDF

st.set_page_config(page_title="Aladdin Mini AI", layout="wide")

st.title("🧠 Aladdin Mini AI - Portofolio & Simulasi Makro")

uploaded_file = st.file_uploader("Upload CSV Portofolio", type=["csv"])
if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.subheader("📄 Data Portofolio")
    st.write(df)

    st.subheader("📊 Statistik Dasar")
    st.write(df.describe())

    st.subheader("📈 Visualisasi")
    df.hist(bins=20, figsize=(10, 5))
    st.pyplot(plt)

    if st.button("Export to PDF"):
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", size=12)
        for col in df.columns:
            pdf.cell(200, 10, txt=f"{col}: {df[col].mean():.2f}", ln=True)
        pdf.output("/mnt/data/portfolio_summary.pdf")
        st.success("✅ PDF berhasil dibuat!")

    st.download_button("Download Excel", df.to_excel(index=False), "portofolio.xlsx")

# Sidebar dummy login & copilot
with st.sidebar:
    st.title("🔐 Login")
    st.text_input("Username")
    st.text_input("Password", type="password")
    st.button("Login")

    st.markdown("---")
    st.title("🤖 Copilot")
    st.write("Tanya apa pun soal data kamu di sini! (Fitur demo)")

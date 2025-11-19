import streamlit as st
import pandas as pd
import plotly.express as px
import os

st.title("📊 Dashboard Analisis Data - Finance Syafitri")

st.write("Aplikasi ini bisa berjalan tanpa upload data. Jika ingin, kamu juga bisa upload file Excel/CSV.")

# Tentukan lokasi file default
default_file_path = "data/contoh_data.xlsx"   # sesuaikan dengan nama file kamu

# Upload file optional
file = st.file_uploader("Upload file Excel atau CSV (opsional)", type=["xlsx", "csv"])

# Jika user upload → gunakan file upload
if file:
    if file.name.endswith(".xlsx"):
        df = pd.read_excel(file)
    else:
        df = pd.read_csv(file)

# Jika user TIDAK upload → gunakan file default
else:
    df = pd.read_excel(default_file_path)

# Tampilkan data
st.subheader("📁 Data yang Ditampilkan")
st.dataframe(df)

# Pilih kolom numerik untuk grafik
numeric_cols = df.select_dtypes(include=["int", "float"]).columns

if len(numeric_cols) > 1:
    x_col = st.selectbox("Pilih Kolom X", numeric_cols)
    y_col = st.selectbox("Pilih Kolom Y", numeric_cols)

    fig = px.line(df, x=x_col, y=y_col, title=f"Grafik {y_col} berdasarkan {x_col}")
    st.plotly_chart(fig)
else:
    st.info("Data tidak memiliki kolom numerik yang cukup untuk membuat grafik.")


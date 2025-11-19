import streamlit as st
import pandas as pd
import plotly.express as px
import os
from groq import Groq
from dotenv import load_dotenv

# Load API key Groq
load_dotenv()
groq_api_key = os.getenv("GROQ_API_KEY")

# Client AI (opsional)
client = Groq(api_key=groq_api_key) if groq_api_key else None

# Judul Aplikasi
st.title("📊 Dashboard Analisis Data - Finance Syafitri")

st.write("Upload file Excel/CSV untuk visualisasi data secara otomatis.")

# Upload file
file = st.file_uploader("Upload file Excel atau CSV", type=["xlsx", "csv"])

if file:
    # Baca data
    if file.name.endswith(".xlsx"):
        df = pd.read_excel(file)
    else:
        df = pd.read_csv(file)

    st.subheader("📁 Data Anda")
    st.dataframe(df)

    # Pilih kolom numerik
    numeric_cols = df.select_dtypes(include=["int", "float"]).columns

    if len(numeric_cols) > 1:
        x_col = st.selectbox("Pilih Kolom X", numeric_cols)
        y_col = st.selectbox("Pilih Kolom Y", numeric_cols)

        fig = px.line(df, x=x_col, y=y_col, title=f"Grafik {y_col} berdasarkan {x_col}")
        st.plotly_chart(fig)

    # Analisis AI (opsional)
    if client and st.button("Jalankan Analisis AI"):
        prompt = f"Analisis data berikut:\n\n{df.head().to_string()}"
        response = client.chat.completions.create(
            model="llama3-8b-8192",
            messages=[{"role": "user", "content": prompt}]
        )
        st.write("### 📘 Analisis AI")
        st.write(response.choices[0].message["content"])

import streamlit as st
import pandas as pd
import numpy as np

from src.preprocessing import smooth_spectra, normalize_spectra
from src.peak_detection import detect_peaks
from src.visualization import plot_spectra

# ===============================
# PAGE CONFIG
# ===============================
st.set_page_config(
    page_title="Spectra Visualizer",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Spectra Visualizer for Chemical Analysis")
st.markdown("""
Aplikasi ini digunakan untuk memvisualisasikan dan mengolah data spektra  
(**UV-Vis, FTIR, Raman**) untuk keperluan pembelajaran dan praktikum.
""")

# ===============================
# SIDEBAR
# ===============================
st.sidebar.header("⚙️ Pengaturan")

uploaded_file = st.sidebar.file_uploader(
    "Upload file spektra (CSV)",
    type=["csv"]
)

smoothing = st.sidebar.checkbox("Aktifkan smoothing")
window_size = st.sidebar.slider(
    "Window smoothing",
    min_value=3,
    max_value=51,
    step=2,
    value=11
)

normalization = st.sidebar.checkbox("Normalisasi intensitas")

peak_detection = st.sidebar.checkbox("Deteksi puncak")

# ===============================
# MAIN LOGIC
# ===============================
if uploaded_file:
    df = pd.read_csv(uploaded_file)

    st.subheader("📄 Preview Data")
    st.dataframe(df.head())

    x = df.iloc[:, 0].values
    y = df.iloc[:, 1].values

    if smoothing:
        y = smooth_spectra(y, window_size)

    if normalization:
        y = normalize_spectra(y)

    peaks_x, peaks_y = None, None
    if peak_detection:
        peaks_x, peaks_y = detect_peaks(x, y)

    st.subheader("📊 Visualisasi Spektra")
    fig = plot_spectra(x, y, peaks_x, peaks_y)
    st.plotly_chart(fig, use_container_width=True)

    st.success("Visualisasi berhasil ditampilkan!")

else:
    st.info("Silakan upload file CSV spektra untuk memulai.")

from pathlib import Path
import pandas as pd
import streamlit as st

# Judul aplikasi
st.title("Penjualan Kantin")
st.subheader("Aplikasi untuk Memantau Penjualan Kantin")

# Membaca file CSV
data = pd.read_csv(
    Path(__file__).with_name("penjualan_kantin.csv")
)

# Mengubah kolom tanggal menjadi format tanggal
data["tanggal"] = pd.to_datetime(data["tanggal"])

# Menghitung omset otomatis
data["omset"] = data["jumlah"] * data["harga_satuan"]

# Filter di sidebar
st.sidebar.header("Filter Penjualan")

tanggal_awal = data["tanggal"].min().date()
tanggal_akhir = data["tanggal"].max().date()

periode = st.sidebar.date_input(
    "Pilih Periode Tanggal",
    value=(tanggal_awal, tanggal_akhir)
)

# Memeriksa pilihan tanggal
if not isinstance(periode, (tuple, list)) or len(periode) != 2:
    st.info("Silakan pilih tanggal awal dan tanggal akhir")
    st.stop()

# Filter data berdasarkan periode
data = data[
    data["tanggal"].dt.date.between(
        periode[0], periode[1]
    )
]

# Memeriksa data
if data.empty:
    st.warning("Data penjualan tidak ditemukan")
    st.stop()

# Menghitung total omset dan jumlah penjualan
kolom1, kolom2 = st.columns(2)

total_omset = data["omset"].sum()
total_jumlah = data["jumlah"].sum()

omset = f"Rp {total_omset:,.0f}".replace(",", ".")

kolom1.metric(
    "Omset Penjualan",
    omset
)

kolom2.metric(
    "Jumlah Penjualan",
    f"{total_jumlah} unit"
)

# Grafik omset per hari
st.subheader("Omset Per Hari")

omset_harian = data.groupby(
    data["tanggal"].dt.date
)["omset"].sum()

st.line_chart(omset_harian)

# Rincian penjualan
st.subheader("Rincian Penjualan")

st.dataframe(
    data,
    hide_index=True,
    use_container_width=True
)

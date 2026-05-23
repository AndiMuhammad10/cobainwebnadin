import streamlit as st
import pandas as pd
import random
import time
from datetime import datetime

# ==========================================
# KONFIGURASI HALAMAN
# ==========================================

st.set_page_config(
    page_title="Lab Environment Monitoring System",
    page_icon="🌡️",
    layout="wide"
)

# ==========================================
# JUDUL APLIKASI
# ==========================================

st.title("🌡️ Lab Environment Monitoring System")

st.write(
    "Aplikasi monitoring suhu, kelembapan, dan tekanan "
    "laboratorium berbasis Python dan Streamlit."
)

st.divider()

# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.header("⚙️ Pengaturan Monitoring")

refresh_rate = st.sidebar.slider(
    "Refresh Data (detik)",
    1,
    10,
    3
)

max_data = st.sidebar.slider(
    "Jumlah Data Grafik",
    5,
    30,
    10
)

# ==========================================
# PENYIMPAN DATA
# ==========================================

if "data" not in st.session_state:
    st.session_state.data = pd.DataFrame(
        columns=["Waktu", "Suhu", "Kelembapan", "Tekanan"]
    )

# ==========================================
# TEMPAT DASHBOARD
# ==========================================

placeholder = st.empty()

# ==========================================
# LOOP MONITORING
# ==========================================

while True:

    # ======================================
    # SIMULASI DATA SENSOR
    # ======================================

    suhu = random.randint(22, 35)
    kelembapan = random.randint(40, 90)
    tekanan = random.randint(990, 1020)

    waktu = datetime.now().strftime("%H:%M:%S")

    # ======================================
    # SIMPAN DATA
    # ======================================

    new_data = pd.DataFrame({
        "Waktu": [waktu],
        "Suhu": [suhu],
        "Kelembapan": [kelembapan],
        "Tekanan": [tekanan]
    })

    st.session_state.data = pd.concat(
        [st.session_state.data, new_data],
        ignore_index=True
    )

    # Batasi jumlah data
    st.session_state.data = st.session_state.data.tail(max_data)

    # ======================================
    # TAMPILAN DASHBOARD
    # ======================================

    with placeholder.container():

        st.subheader("📊 Dashboard Monitoring")

        # METRIC
        col1, col2, col3 = st.columns(3)

        col1.metric(
            "🌡️ Suhu",
            f"{suhu} °C"
        )

        col2.metric(
            "💧 Kelembapan",
            f"{kelembapan} %"
        )

        col3.metric(
            "🌪️ Tekanan",
            f"{tekanan} hPa"
        )

        st.divider()

        # ==================================
        # STATUS KONDISI LAB
        # ==================================

        st.subheader("🚨 Status Laboratorium")

        if suhu > 30:
            st.error("⚠️ Suhu laboratorium terlalu tinggi!")

        elif suhu < 24:
            st.warning("⚠️ Suhu laboratorium terlalu rendah!")

        else:
            st.success("✅ Suhu laboratorium normal")

        if kelembapan > 80:
            st.warning("⚠️ Kelembapan terlalu tinggi!")

        elif kelembapan < 45:
            st.warning("⚠️ Kelembapan terlalu rendah!")

        else:
            st.success("✅ Kelembapan normal")

        st.divider()

        # ==================================
        # GRAFIK
        # ==================================

        st.subheader("📈 Grafik Monitoring")

        st.line_chart(
            st.session_state.data.set_index("Waktu")
        )

        st.divider()

        # ==================================
        # TABEL DATA
        # ==================================

        st.subheader("📋 Data Monitoring")

        st.dataframe(
            st.session_state.data,
            use_container_width=True
        )

        # ==================================
        # DOWNLOAD CSV
        # ==================================

        csv = st.session_state.data.to_csv(index=False)

        st.download_button(
            label="⬇️ Download Data CSV",
            data=csv,
            file_name="lab_monitoring_data.csv",
            mime="text/csv"
        )

    # ======================================
    # REFRESH OTOMATIS
    # ======================================

    time.sleep(refresh_rate)

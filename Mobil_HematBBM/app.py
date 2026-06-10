import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px


# =========================
# KONFIGURASI HALAMAN
# =========================
st.set_page_config(
    page_title="SPK Mobil Irit BBM",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================
# CUSTOM CSS
# =========================
st.markdown("""
<style>

/* =========================
BACKGROUND
========================= */
.stApp {
    background-color: #d4d4d8;
}


/* =========================
SIDEBAR
========================= */
section[data-testid="stSidebar"] {
    background:
        linear-gradient(
            180deg,
            #8b003f 0%,
            #5b174f 55%,
            #0b3c5d 100%
        );

    width: 290px !important;

    padding-top: 0px;
}


/* =========================
SIDEBAR TEXT
========================= */
section[data-testid="stSidebar"] * {
    color: white !important;
}


/* =========================
BUTTON
========================= */
.stButton > button {

    width: 220px;

    height: 40px;

    border-radius: 40px;

    background: linear-gradient(
        90deg,
        #dfe4ea 0%,
        #3f7db5 100%
    );

    color: white;

    border: none;

    font-size: 24px;

    font-weight: 500;

    text-align: left;

    padding-left: 25px;

    margin-left: 10px;

    margin-bottom: 35px;

    box-shadow:
        0 10px 20px rgba(0,0,0,0.25),
        inset 0 1px 1px rgba(255,255,255,0.3);

    transition: all 0.3s ease;
}


/* =========================
BUTTON HOVER
========================= */
.stButton > button:hover {

    transform: translateY(-3px);

    background: linear-gradient(
        90deg,
        #f8fafc 0%,
        #4f8ed0 100%
    );

    color: white;

    box-shadow:
        0 15px 25px rgba(0,0,0,0.35);
}


/* =========================
TITLE
========================= */
.main-title {
    text-align: center;

    font-size: 72px;

    font-weight: bold;

    color: #b0004f;

    text-shadow:
        3px 3px 10px rgba(0,0,0,0.3);

    margin-top: -40px;

    margin-bottom: -20px;
}


/* =========================
SUBTITLE
========================= */
.sub-title {
    text-align: center;
    font-size: 45px;
    color: black;
}


/* =========================
DESCRIPTION
========================= */
.desc {
    text-align: center;
    font-size: 20px;
    color: black;
    margin-bottom: 30px;
}


/* =========================
INFO CARD
========================= */
.info-card {
    background: linear-gradient(
        90deg,
        #0b4f75,
        #7a003c
    );

    padding: 20px;

    border-radius: 20px;

    color: white;

    text-align: center;

    box-shadow: 0px 5px 15px rgba(0,0,0,0.3);
}


/* =========================
METRIC
========================= */
.metric-title {
    font-size: 22px;
    font-weight: bold;
}

.metric-value {
    font-size: 55px;
    font-weight: bold;
}


/* =========================
DATAFRAME
========================= */
[data-testid="stDataFrame"] {
    border-radius: 15px;
    overflow: hidden;
}


/* =========================
INPUT NUMBER
========================= */
.stNumberInput input {
    border-radius: 10px;
    color: black !important;        
}


/* =========================
TEXT
========================= */
h1, h2, h3, h4, h5, h6,
p,
label,
button,
input,
textarea {

    font-family: 'Instrument Sans', sans-serif !important;

    color: black;
}


/* =========================
HILANGKAN HEADER STREAMLIT
========================= */
header {
    visibility: visible;
}


/* =========================
HILANGKAN MENU STREAMLIT
========================= */
#MainMenu {
    visibility:  visible;
}


/* =========================
HILANGKAN FOOTER
========================= */
footer {
    visibility: hidden;
}


/* =========================
SELECTBOX
========================= */
.stSelectbox div[data-baseweb="select"] {

    background-color: white;

    border-radius: 15px;
}


/* =========================
FILTER TITLE
========================= */
h2 {

    color: #8b003f !important;

    font-weight: bold;
}
            
/* =========================
SELECTBOX
========================= */
.stSelectbox > div > div {

    background:
        linear-gradient(
            90deg,
            #8b003f 0%,
            #5b174f 50%,
            #0b3c5d 100%
        ) !important;

    color: white !important;

    border-radius: 10px !important;

    border: none !important;

    min-height: 55px;

    font-size: 18px;

    font-weight: 500;

    box-shadow:
        0 5px 15px rgba(0,0,0,0.25);
}


/* =========================
TEXT SELECTBOX
========================= */
.stSelectbox label {

    color: #8b003f !important;

    font-size: 18px;

    font-weight: bold;
}


/* =========================
DROPDOWN MENU
========================= */
div[role="listbox"] {

    background-color: white !important;

    border-radius: 15px !important;
}


/* =========================
ITEM DROPDOWN
========================= */
div[role="option"] {

    color: black !important;

    background-color: white !important;
}


/* =========================
HOVER OPTION
========================= */
div[role="option"]:hover {

    background:
        linear-gradient(
            90deg,
            #8b003f,
            #0b3c5d
        ) !important;

    color: white !important;
}

/* =========================
IMPORT FONT
========================= */
@import url('https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600;700&display=swap');


/* =========================
GLOBAL FONT
========================= */
html, body, [class*="css"]  {

    font-family: 'Instrument Sans', sans-serif !important;
}

</style>
""", unsafe_allow_html=True)




# =========================
# LOAD DATASET
# =========================
df = pd.read_csv("mobil_bersih.csv")
filtered_df = df.copy()

CSV_FILE = "mobil_bersih.csv"

def simpan_data(df):
    df.to_csv(CSV_FILE, index=False)

# =========================
# SIDEBAR MENU
# =========================
st.sidebar.title("Sistem Pendukung Keputusan")

# =========================
# SESSION STATE MENU
# =========================
if "menu" not in st.session_state:
    st.session_state.menu = "Dashboard"


# =========================
# SIDEBAR BUTTON
# =========================
if st.sidebar.button("DASHBOARD"):
    st.session_state.menu = "Dashboard"

if st.sidebar.button("Dataset"):
    st.session_state.menu = "Dataset"

if st.sidebar.button("Visualisasi"):
    st.session_state.menu = "Visualisasi"

if st.sidebar.button("Tentang"):
    st.session_state.menu = "Tentang"


# =========================
# ACTIVE MENU
# =========================
menu = st.session_state.menu


st.sidebar.markdown("---")

st.sidebar.title("Perhitungan SAW")
st.sidebar.subheader("Input Bobot Kriteria (%)")


# =========================
# INPUT BOBOT
# =========================
bobot_comb08 = st.sidebar.number_input(
    "Bobot Konsumsi BBM Gabungan",
    min_value=0,
    max_value=100,
    value=30
)

bobot_city08 = st.sidebar.number_input(
    "Bobot Konsumsi BBM Kota",
    min_value=0,
    max_value=100,
    value=20
)

bobot_highway08 = st.sidebar.number_input(
    "Bobot Konsumsi BBM Highway",
    min_value=0,
    max_value=100,
    value=20
)

bobot_co2 = st.sidebar.number_input(
    "Bobot Emisi CO2",
    min_value=0,
    max_value=100,
    value=20
)

bobot_displ = st.sidebar.number_input(
    "Bobot Kapasitas Mesin",
    min_value=0,
    max_value=100,
    value=10
)


# =========================
# TOTAL BOBOT
# =========================
total_bobot = (
    bobot_comb08 +
    bobot_city08 +
    bobot_highway08 +
    bobot_co2 +
    bobot_displ
)

st.sidebar.info(f"Total Bobot: {total_bobot}%")


# =========================
# BUTTON SAW
# =========================
hitung = st.sidebar.button("Hitung SAW")


# =========================
# DASHBOARD
# =========================
if menu == "Dashboard":

    st.markdown(
        """
        <div class="main-title">
            Sistem Pendukung Keputusan
        </div>

        <div class="sub-title">
            Pemilihan Mobil Irit BBM
        </div>

        <div class="desc">
            Sistem Pendukung Keputusan menggunakan metode
            SAW (Simple Additive Weighting) untuk menentukan
            mobil paling irit BBM berdasarkan beberapa kriteria.
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")

    # =========================
    # INFORMASI DATASET
    # =========================
    st.markdown(
        """
        <div class="info-card">
            <h1>Informasi Dataset</h1>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            f"""
            <div class="info-card">
                <div class="metric-title">Jumlah Data</div>
                <div class="metric-value">{len(df)}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            f"""
            <div class="info-card">
                <div class="metric-title">Jumlah Merk</div>
                <div class="metric-value">{df['make'].nunique()}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            f"""
            <div class="info-card">
                <div class="metric-title">Tahun Maksimum</div>
                <div class="metric-value">{df['year'].max()}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.write("")
    st.write("")

    # =========================
    # GAMBAR MOBIL
    # =========================
    st.image(
        "https://images.unsplash.com/photo-1503376780353-7e6692767b70",
        use_container_width=True
    )


# =========================
# DATASET
# =========================
elif menu == "Dataset":

    # =========================
    # TITLE
    # =========================
    st.markdown(
        """
        <div class="main-title">
            Dataset Mobil
        </div>

        <div class="sub-title">
            Pemilihan Mobil Irit BBM
        </div>

        <div class="desc">
            Sistem Pendukung Keputusan menggunakan metode
            SAW (Simple Additive Weighting) untuk menentukan
            mobil paling irit BBM berdasarkan beberapa kriteria.
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")

    # =========================
    # FILTER
    # =========================
    st.markdown("""
        <h2 style='color:#8b003f;'>
        Filter Dataset
        </h2>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        filter_make = st.selectbox(
            "Filter Merk Mobil",
            ["Semua"] + sorted(df['make'].unique().tolist())
        )

    with col2:
        filter_model = st.selectbox(
            "Filter Model Mobil",
            ["Semua"] + sorted(df['model'].unique().tolist())
        )

    with col3:
        filter_year = st.selectbox(
            "Filter Tahun",
            ["Semua"] + sorted(df['year'].unique().tolist())
        )


    # =========================
    # CRUD DATASET
    # =========================
    st.markdown("---")
    st.subheader("CRUD Dataset Mobil")

    tab1, tab2, tab3 = st.tabs(
        ["Tambah", "Edit", "Hapus"]
    )

    # =========================
    # TAMBAH DATA
    # =========================
    with tab1:

        col1, col2 = st.columns(2)

        with col1:
            make = st.text_input("Merk")
            model = st.text_input("Model")
            year = st.number_input(
                "Tahun",
                min_value=1990,
                max_value=2035,
                value=2024
            )

        with col2:
            comb08 = st.number_input("Comb08", value=0)
            city08 = st.number_input("City08", value=0)
            highway08 = st.number_input("Highway08", value=0)
            co2 = st.number_input("CO2", value=0.0)
            displ = st.number_input("Displacement", value=0.0)

        if st.button("Tambah Data"):

            data_baru = pd.DataFrame({
                "make":[make],
                "model":[model],
                "year":[year],
                "comb08":[comb08],
                "city08":[city08],
                "highway08":[highway08],
                "co2TailpipeGpm":[co2],
                "displ":[displ]
            })

            df = pd.concat(
                [df, data_baru],
                ignore_index=True
            )

            df.to_csv(
                "mobil_bersih.csv",
                index=False
            )

            st.success("Data berhasil ditambahkan")
            st.rerun()

    # =========================
    # EDIT DATA
    # =========================
    with tab2:

        idx_edit = st.selectbox(
            "Pilih Data",
            df.index
        )

        make_edit = st.text_input(
            "Merk",
            value=df.loc[idx_edit, "make"]
        )

        model_edit = st.text_input(
            "Model",
            value=df.loc[idx_edit, "model"]
        )

        year_edit = st.number_input(
            "Tahun",
            value=int(df.loc[idx_edit, "year"])
        )

        if st.button("Update Data"):

            df.loc[idx_edit, "make"] = make_edit
            df.loc[idx_edit, "model"] = model_edit
            df.loc[idx_edit, "year"] = year_edit

            df.to_csv(
                "mobil_bersih.csv",
                index=False
            )

            st.success("Data berhasil diupdate")
            st.rerun()

    # =========================
    # HAPUS DATA
    # =========================
    with tab3:

        idx_hapus = st.selectbox(
            "Pilih Data Yang Akan Dihapus",
            df.index,
            key="hapus"
        )

        st.dataframe(
            df.loc[[idx_hapus]],
            use_container_width=True
        )

        if st.button("Hapus Data"):

            df = df.drop(idx_hapus)

            df = df.reset_index(drop=True)

            df.to_csv(
                "mobil_bersih.csv",
                index=False
            )

            st.success("Data berhasil dihapus")
            st.rerun()

    # =========================
    # FILTER DATA
    # =========================
    filtered_df = df.copy()

    if filter_make != "Semua":
        filtered_df = filtered_df[
            filtered_df['make'] == filter_make
        ]

    if filter_model != "Semua":
        filtered_df = filtered_df[
            filtered_df['model'] == filter_model
        ]

    if filter_year != "Semua":
        filtered_df = filtered_df[
            filtered_df['year'] == filter_year
        ]

    st.write("")

    # =========================
    # DATAFRAME
    # =========================
    st.dataframe(
        filtered_df,
        use_container_width=True,
        height=650
    )



# =========================
# VISUALISASI
# =========================
elif menu == "Visualisasi":

    import plotly.express as px

    # =========================
    # TITLE
    # =========================
    st.markdown(
        """
        <div class="main-title">
            Visualisasi Data
        </div>

        <div class="sub-title">
            Pemilihan Mobil Irit BBM
        </div>

        <div class="desc">
            Sistem Pendukung Keputusan menggunakan metode
            SAW (Simple Additive Weighting) untuk menentukan
            mobil paling irit BBM berdasarkan beberapa kriteria.
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")

    # =========================
    # DATA SAMPLE
    # =========================
    sample_df = df.head(20)

    # =========================
    # BAR CHART
    # =========================
    st.subheader("Grafik Konsumsi BBM Gabungan")

    fig1 = px.bar(
        sample_df,
        x=sample_df.index,
        y='comb08',
        color='comb08',
        color_continuous_scale=[
            "#8b003f",
            "#5b174f",
            "#0b3c5d"
        ]
    )

    fig1.update_layout(

        plot_bgcolor="white",

        paper_bgcolor="#d4d4d8",

        font=dict(
            color="black",
            size=15
        ),

        title_font=dict(
            color="black"
        ),

        coloraxis_showscale=False
    )

    st.plotly_chart(
        fig1,
        use_container_width=True
    )

    # =========================
    # LINE CHART
    # =========================
    st.subheader("Grafik Konsumsi BBM Kota")

    fig2 = px.line(
        sample_df,
        x=sample_df.index,
        y='city08'
    )

    fig2.update_traces(
        line=dict(
            color="#8b003f",
            width=5
        )
    )

    fig2.update_layout(

        plot_bgcolor="white",

        paper_bgcolor="#d4d4d8",

        font=dict(
            color="black",
            size=15
        )
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

    # =========================
    # AREA CHART
    # =========================
    st.subheader("Grafik Konsumsi BBM Highway")

    fig3 = px.area(
        sample_df,
        x=sample_df.index,
        y='highway08'
    )

    fig3.update_traces(

        line=dict(
            color="#0b3c5d",
            width=3
        ),

        fillcolor="rgba(139,0,63,0.4)"
    )

    fig3.update_layout(

        plot_bgcolor="white",

        paper_bgcolor="#d4d4d8",

        font=dict(
            color="black",
            size=15
        )
    )

    st.plotly_chart(
        fig3,
        use_container_width=True
    )


# =========================
# TENTANG
# =========================
elif menu == "Tentang":

    st.title("Tentang Kelompok")

    st.write("""
    ### Nama Anggota
    - Tanti Eka Lestari (123240059)
    - Intan Ramadhani (123240089)

    ### Metode
    Simple Additive Weighting (SAW)

    ### Tema
    Sistem Pendukung Keputusan Pemilihan Mobil Irit BBM
    """)


# =========================
# PERHITUNGAN SAW
# =========================
if hitung:

    if total_bobot != 100:

        st.error("Total bobot harus 100%")

    else:

        st.title("Hasil Perhitungan SAW")

        # =========================
        # KRITERIA
        # =========================
        kriteria = filtered_df[
            [
                'comb08',
                'city08',
                'highway08',
                'co2TailpipeGpm',
                'displ'
            ]
        ]

        # =========================
        # BOBOT
        # =========================
        bobot = np.array([
            bobot_comb08,
            bobot_city08,
            bobot_highway08,
            bobot_co2,
            bobot_displ
        ]) / 100

        # =========================
        # NORMALISASI
        # =========================
        normalisasi = kriteria.copy()

        # BENEFIT
        normalisasi['comb08'] = (
            kriteria['comb08'] /
            kriteria['comb08'].max()
        )

        normalisasi['city08'] = (
            kriteria['city08'] /
            kriteria['city08'].max()
        )

        normalisasi['highway08'] = (
            kriteria['highway08'] /
            kriteria['highway08'].max()
        )

        # COST
        normalisasi['co2TailpipeGpm'] = (
            kriteria['co2TailpipeGpm'].min() /
            kriteria['co2TailpipeGpm']
        )

        normalisasi['displ'] = (
            kriteria['displ'].min() /
            kriteria['displ']
        )

        # =========================
        # HITUNG SKOR
        # =========================
        normalisasi['skor'] = (
            normalisasi * bobot
        ).sum(axis=1)

        # =========================
        # HASIL
        # =========================
        hasil = filtered_df.copy()

        hasil['skor'] = normalisasi['skor']

        hasil = hasil.sort_values(
            by='skor',
            ascending=False
        )

        hasil.index = range(1, len(hasil)+1)

        # =========================
        # TOP 5
        # =========================
        st.subheader("Top 5 Mobil Terbaik")

        st.dataframe(
            hasil[
                [
                    'make',
                    'model',
                    'year',
                    'skor'
                ]
            ].head(5),
            use_container_width=True
        )

        st.write("")

        # =========================
        # HASIL LENGKAP
        # =========================
        st.subheader("Ranking Lengkap")

        st.dataframe(
            hasil[
                [
                    'make',
                    'model',
                    'year',
                    'comb08',
                    'city08',
                    'highway08',
                    'co2TailpipeGpm',
                    'displ',
                    'skor'
                ]
            ],
            use_container_width=True,
            height=700
        )
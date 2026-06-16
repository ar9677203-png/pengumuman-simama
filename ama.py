import streamlit as st

# 1. Mengatur konfigurasi halaman agar responsif
st.set_page_config(
    page_title="Pengumuman SIMAMA POLTEKKES",
    page_icon="🎓",
    layout="centered"
)

# 2. Menyisipkan CSS Kustom untuk menyamakan desain dari file Screenshot_2026-06-16-15-47-00-742_com.google.android.googlequicksearchbox-edit.jpg
st.markdown("""
    <style>
    /* Mengubah background utama aplikasi */
    .stApp {
        background: linear-gradient(180deg, #1fa38a 0%, #a3d9cf 100%);
    }
    
    /* Header Navbar atas */
    .nav-header {
        text-align: center;
        color: white;
        font-family: 'Arial', sans-serif;
        padding-top: 10px;
        padding-bottom: 20px;
    }
    .nav-title {
        font-weight: bold;
        font-size: 1.3rem;
        letter-spacing: 1px;
        border-bottom: 2px solid rgba(255,255,255,0.3);
        padding-bottom: 8px;
        margin-bottom: 8px;
    }
    .nav-links {
        font-size: 0.9rem;
        opacity: 0.9;
    }
    .section-title {
        font-size: 1.4rem;
        font-weight: 500;
        margin-top: 20px;
        text-align: left;
    }

    /* Kotak Pengumuman Putih di Tengah */
    .announcement-card {
        background-color: white;
        border-radius: 12px;
        padding: 30px 25px;
        box-shadow: 0px 4px 15px rgba(0, 0, 0, 0.15);
        color: #333333;
        font-family: 'Arial', sans-serif;
        margin-top: 15px;
    }
    
    /* Judul Kelulusan yang Tebal dan Besar */
    .success-title {
        color: #111111;
        font-size: 1.6rem;
        font-weight: 800;
        text-align: center;
        line-height: 1.3;
        margin-bottom: 35px;
        text-transform: uppercase;
    }
    
    /* Styling untuk tabel data mahasiswa */
    .info-table {
        width: 100%;
        margin-bottom: 30px;
        font-size: 1rem;
        border-collapse: collapse;
    }
    .info-table td {
        padding: 6px 0;
        vertical-align: top;
    }
    .label-col {
        width: 30%;
        color: #444444;
    }
    .colon-col {
        width: 5%;
        text-align: center;
        color: #444444;
    }
    .value-col {
        width: 65%;
        font-weight: bold;
        color: #111111;
    }
    
    /* Teks instruksi di bagian bawah */
    .footer-text {
        font-size: 0.95rem;
        color: #444444;
        line-height: 1.4;
    }
    .download-link {
        color: #1fa38a;
        font-weight: bold;
        text-decoration: none;
        border-bottom: 1px dashed #1fa38a;
    }
    .download-link:hover {
        color: #167a67;
    }
    </style>
""", unsafe_allow_html=True)

# 3. Struktur HTML Halaman Pengumuman
st.markdown("""
    <div class="nav-header">
        <div class="nav-title">SIMAMA POLTEKKES KEMENKES 2021</div>
        <div class="nav-links">Pusat Informasi &nbsp;&bull;&nbsp; Bantuan &nbsp;&bull;&nbsp; Keluar</div>
        <div class="section-title">Pengumuman</div>
    </div>
""", unsafe_allow_html=True)

# Bagian Card Putih isi data Siti Rahma Aulia
st.markdown("""
    <div class="announcement-card">
        <div class="success-title">
            SELAMAT ANDA LULUS UTAMA UJIAN TULIS CBT SIMAMA POLTEKKES
        </div>
        
        <table class="info-table">
            <tr>
                <td class="label-col">No. Peserta</td>
                <td class="colon-col">:</td>
                <td class="value-col">2140500XXXXX</td>
            </tr>
            <tr>
                <td class="label-col">Nama Lengkap</td>
                <td class="colon-col">:</td>
                <td class="value-col">Siti Rahma Aulia</td>
            </tr>
            <tr>
                <td class="label-col">Program Studi</td>
                <td class="colon-col">:</td>
                <td class="value-col">PROGRAM STUDI DIPLOMA III ANALISIS FARMASI DAN MAKANAN</td>
            </tr>
            <tr>
                <td class="label-col">Poltekkes</td>
                <td class="colon-col">:</td>
                <td class="value-col">Poltekkes Kemenkes Aceh</td>
            </tr>
        </table>
        
        <div class="footer-text">
            Untuk proses selanjutnya silahkan unduh berkas <a class="download-link" href="#">DISINI</a>.
        </div>
    </div>
""", unsafe_allow_html=True)

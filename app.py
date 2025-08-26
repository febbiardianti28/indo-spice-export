# app.py
import streamlit as st
import os

# --- Konfigurasi halaman ---
st.set_page_config(page_title="Indo Spice Export", page_icon="🌍", layout="wide")

# --- Custom CSS ---
st.markdown("""
    <style>
    /* Background dan font */
    .stApp {
        background-color: #fff8f0;
        font-family: 'Trebuchet MS', sans-serif;
    }

    /* Judul utama */
    h1, h2, h3 {
        color: #b3541e;
    }

    /* Card produk */
    .card {
        background-color: white;
        padding: 15px;
        border-radius: 15px;
        box-shadow: 2px 2px 10px rgba(0,0,0,0.1);
        text-align: center;
    }

    /* Footer */
    .footer {
        margin-top: 30px;
        padding: 10px;
        text-align: center;
        font-size: 13px;
        color: gray;
    }
    </style>
""", unsafe_allow_html=True)

# --- Path gambar ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def get_image_path(filename):
    return os.path.join(BASE_DIR, filename)

# --- Sidebar Navigasi ---
st.sidebar.title("🌍 Navigasi")
menu = st.sidebar.radio("Pilih Halaman:", ["🏠 Beranda", "ℹ️ Tentang", "🛍 Produk", "📦 Layanan", "📞 Kontak"])

# ================================
# Halaman Beranda
# ================================
if menu == "🏠 Beranda":
    st.title("🌶️ Indo Spice Export")
    st.markdown("### Rempah Nusantara Mendunia ✨")
    st.image(get_image_path("rempah.jpg"), use_container_width=True, caption="Rempah Nusantara")

# ================================
# Halaman Tentang
# ================================
elif menu == "ℹ️ Tentang":
    st.header("Tentang Kami")
    col1, col2 = st.columns(2)
    with col1:
        st.image(get_image_path("rempah.jpg"), use_container_width=True, caption="Rempah Indonesia")
    with col2:
        st.markdown("""
        Indonesia adalah **surga rempah dunia** sejak abad ke-15.  
        Kami menghadirkan rempah-rempah terbaik dari **nusantara** dengan kualitas ekspor premium. 🌍  

        💡 Produk unggulan kami:  
        - 🌰 **Pala Maluku**  
        - 🌿 **Jahe Nusantara**  
        - ⚫ **Lada Lampung**  
        """)

# ================================
# Halaman Produk
# ================================
elif menu == "🛍 Produk":
    st.header("Produk Unggulan")
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.image(get_image_path("pala.jpg"), use_container_width=True)
        st.subheader("🌰 Pala")
        st.write("Harum, berkualitas tinggi, dari Maluku.")
        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.image(get_image_path("jahe.jpg"), use_container_width=True)
        st.subheader("🌿 Jahe")
        st.write("Jahe merah & emprit segar, cocok ekspor.")
        st.markdown('</div>', unsafe_allow_html=True)

    with col3:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.image(get_image_path("lada.jpg"), use_container_width=True)
        st.subheader("⚫ Lada")
        st.write("Lada hitam & putih dengan cita rasa kuat.")
        st.markdown('</div>', unsafe_allow_html=True)

# ================================
# Halaman Layanan
# ================================
elif menu == "📦 Layanan":
    st.header("Layanan Kami")
    st.success("✅ Ekspor rempah ke berbagai negara")
    st.info("📦 Kemasan sesuai standar internasional")
    st.warning("🌍 Kualitas premium & terjamin")
    st.success("💬 Konsultasi & pemesanan custom")

# ================================
# Halaman Kontak
# ================================
elif menu == "📞 Kontak":
    st.header("Hubungi Kami")
    st.write("""
    📍 **Alamat**: Jl. Nusantara No. 123, Jakarta  
    📞 **Telepon**: +62 812-3456-7890  
    ✉️ **Email**: info@indospiceexport.com  
    """)

    st.subheader("📦 Formulir Pemesanan")
    with st.form("order_form"):
        nama = st.text_input("Nama Lengkap")
        email = st.text_input("Email")
        produk = st.selectbox("Pilih Produk", ["Pala", "Jahe", "Lada"])
        jumlah = st.number_input("Jumlah (kg)", min_value=1)
        kirim = st.form_submit_button("Kirim Pesanan")

        if kirim:
            st.success(f"🎉 Terima kasih {nama}, pesanan {jumlah} kg {produk} sudah kami terima. Kami akan hubungi via {email}.")

# --- Footer ---
st.markdown('<div class="footer">✨ Indo Spice Export - Rempah Nusantara Mendunia 🌍</div>', unsafe_allow_html=True)

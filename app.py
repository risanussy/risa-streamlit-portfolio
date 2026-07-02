import streamlit as st
import streamlit as st
try:
    from streamlit_option_menu import option_menu
    HAS_OPTION_MENU = True
except ImportError:
    HAS_OPTION_MENU = False

# Set page config
st.set_page_config(page_title="Risa Nussy | Portfolio", page_icon="🚀", layout="wide")

# Custom CSS for Premium Look
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Outfit', sans-serif;
    }

    .main {
        background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
        color: #ffffff;
    }

    .stApp {
        background: transparent;
    }

    /* Gradient Text */
    .gradient-text {
        background: linear-gradient(90deg, #00d2ff 0%, #3a7bd5 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 700;
        font-size: 3.5rem;
        margin-bottom: 0;
    }

    .sub-gradient-text {
        background: linear-gradient(90deg, #fceabb 0%, #f8b500 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 600;
        font-size: 1.5rem;
    }

    /* Profile Card */
    .profile-card {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        padding: 40px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        text-align: center;
        transition: transform 0.3s ease;
    }
    
    .profile-card:hover {
        transform: translateY(-5px);
        border-color: rgba(0, 210, 255, 0.5);
    }

    /* Skill Badge */
    .skill-badge {
        display: inline-block;
        background: rgba(255, 255, 255, 0.1);
        padding: 8px 15px;
        border-radius: 50px;
        margin: 5px;
        font-size: 0.9rem;
        border: 1px solid rgba(255, 255, 255, 0.2);
    }

    /* Section Header */
    .section-header {
        font-size: 2rem;
        font-weight: 600;
        margin-top: 50px;
        margin-bottom: 20px;
        border-left: 5px solid #00d2ff;
        padding-left: 15px;
    }

    /* Hide Streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# Navigation
with st.sidebar:
    if HAS_OPTION_MENU:
        selected = option_menu(
            menu_title="Navigasi",
            options=["Home", "Skills", "Projects", "Contact"],
            icons=["house", "cpu", "folder", "envelope"],
            menu_icon="cast",
            default_index=0,
            styles={
                "container": {"padding": "5!important", "background-color": "#0f0c29"},
                "icon": {"color": "#00d2ff", "font-size": "25px"}, 
                "nav-link": {"font-size": "16px", "text-align": "left", "margin":"0px", "--hover-color": "#302b63"},
                "nav-link-selected": {"background-color": "#3a7bd5"},
            }
        )
    else:
        st.title("Navigasi")
        selected = st.radio("Menu", ["Home", "Skills", "Projects", "Contact"])

if selected == "Home":
    st.markdown('<div class="profile-card">', unsafe_allow_html=True)
    st.markdown('<h1 class="gradient-text">Risa Nussy</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-gradient-text">Fullstack Developer & Data Analyst</p>', unsafe_allow_html=True)
    st.write("---")
    st.write("""
    Halo! Saya **Risa Nussy**, seorang profesional yang bergerak di persimpangan antara pengembangan perangkat lunak 
    dan analisis data. Saya memiliki hasrat besar untuk membangun aplikasi web yang skalabel sekaligus mengekstrak 
    wawasan berharga dari data yang kompleks.
    """)
    st.markdown('</div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<div class="section-header">Backend & Frontend</div>', unsafe_allow_html=True)
        st.write("Fokus pada pembuatan sistem yang efisien dengan antarmuka yang modern dan responsif.")
    with col2:
        st.markdown('<div class="section-header">Data Intelligence</div>', unsafe_allow_html=True)
        st.write("Mengubah raw data menjadi visualisasi dan model yang membantu pengambilan keputusan bisnis.")

elif selected == "Skills":
    st.markdown('<h1 class="section-header">Keahlian Teknis</h1>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.subheader("🌐 Web Development")
        skills_web = ["Python", "JavaScript", "React.js", "Next.js", "Node.js", "PostgreSQL", "Tailwind CSS"]
        for s in skills_web:
            st.markdown(f'<span class="skill-badge">{s}</span>', unsafe_allow_html=True)
            
    with col2:
        st.subheader("📊 Data Science")
        skills_data = ["Pandas", "NumPy", "Matplotlib", "Seaborn", "Scikit-Learn", "SQL", "Streamlit"]
        for s in skills_data:
            st.markdown(f'<span class="skill-badge">{s}</span>', unsafe_allow_html=True)
            
    with col3:
        st.subheader("🛠 Tools & Others")
        skills_tools = ["Git/GitHub", "Docker", "AWS", "Figma", "Excel", "Tableau", "PowerBI"]
        for s in skills_tools:
            st.markdown(f'<span class="skill-badge">{s}</span>', unsafe_allow_html=True)

elif selected == "Projects":
    st.markdown('<h1 class="section-header">Proyek Terbaru</h1>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        with st.container():
            st.image("https://via.placeholder.com/600x400/0f0c29/00d2ff?text=Dashboard+Analisis+Data", use_column_width=True)
            st.subheader("Dashboard Analisis Penjualan")
            st.write("Visualisasi performa penjualan menggunakan data real-time dengan integrasi database SQL.")
            st.button("Lihat Detail", key="btn1")
            
    with col2:
        with st.container():
            st.image("https://via.placeholder.com/600x400/0f0c29/00d2ff?text=Aplikasi+E-Commerce", use_column_width=True)
            st.subheader("Platform E-Commerce Fullstack")
            st.write("Membangun sistem toko online dari nol dengan fitur pembayaran dan manajemen inventaris.")
            st.button("Lihat Detail", key="btn2")

elif selected == "Contact":
    st.markdown('<h1 class="section-header">Hubungi Saya</h1>', unsafe_allow_html=True)
    st.write("Mari berkolaborasi untuk proyek Anda berikutnya!")
    
    with st.form("contact_form"):
        name = st.text_input("Nama Anda")
        email = st.text_input("Email")
        message = st.text_area("Pesan")
        submit = st.form_submit_button("Kirim Pesan")
        
        if submit:
            st.success("Terima kasih! Pesan Anda telah dikirim (simulasi).")

    st.write("---")
    st.write("📧 Email: risa.nussy@example.com")
    st.write("🔗 LinkedIn: [linkedin.com/in/risanussy](https://linkedin.com)")
    st.write("💻 GitHub: [github.com/risanussy](https://github.com)")

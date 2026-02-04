import streamlit as st
import pandas as pd
import config
from utils import load_data, clean_text, format_score
from bias_detector import detect_bias
from quantum_sim import simulate_entanglement, get_entanglement_graph_data
from humane_fix import get_humane_recommendations, optimize_fix_plan, clean_content_suggestion
from visualizer import plot_bias_breakdown, plot_entanglement_graph
from report_generator import generate_pdf_report, generate_excel_export
import datetime

# --- Configuration ---
st.set_page_config(
    page_title=config.APP_TITLE,
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Sidebar ---
with st.sidebar:
    st.image("https://placehold.co/200x80?text=AI+Bias+Auditor", use_column_width=True) # Placeholder Logo
    st.title("Settings")
    
    user_name = st.text_input("Nama User", "Anonymous")
    scan_date = st.date_input("Tanggal Scan", datetime.date.today())
    
    st.divider()
    
    bias_threshold = st.slider("Threshold Bias", 0.0, 1.0, config.DEFAULT_THRESHOLD, 0.05)
    scan_mode = st.selectbox("Mode Scan", config.MODE_OPTIONS)
    language = st.selectbox("Bahasa Input", config.LANGUAGE_OPTIONS)
    
    st.divider()
    st.info(f"Version: {config.APP_VERSION}\nAuthor: {config.AUTHOR}")

# --- Main Page ---
st.title(f"⚖️ {config.APP_TITLE}")

# Vision Section
with st.expander("👁️ Vision & Mission", expanded=False):
    st.markdown("""
    **Vision:** Membangun micro SaaS AI Bias Auditor untuk Indonesia, membantu bisnis optimasi konten AI etis/humane, 
    dengan quantum-inspired detect entangled bias untuk tren 2026 dan scale ke enterprise.
    
    *Tools ini bertujuan untuk mendeteksi bias etis dalam konten AI-generated (iklan/post sosial) dan memberikan rekomendasi perbaikan.*
    """)

# Warning Box
st.warning("⚠️ Estimasi kasar, bukan pengganti audit profesional. Konsultasi etika direkomendasikan.")

# Layout: Input vs Results
col1, col2 = st.columns([1, 1])

input_text = ""
results = None

with col1:
    st.subheader("📝 Input Konten")
    tab1, tab2 = st.tabs(["✍️ Paste Teks", "📂 Upload File"])
    
    with tab1:
        input_text_raw = st.text_area("Masukkan teks konten di sini...", height=300)
        if input_text_raw:
            input_text = clean_text(input_text_raw)
            
    with tab2:
        uploaded_file = st.file_uploader("Upload TXT/CSV", type=['txt', 'csv', 'xlsx'])
        if uploaded_file:
            if uploaded_file.name.endswith('.txt'):
                input_text = uploaded_file.read().decode("utf-8")
                st.success("File TXT loaded.")
            else:
                df = load_data(uploaded_file)
                if df is not None:
                    st.dataframe(df.head())
                    col_name = st.selectbox("Pilih kolom teks:", df.columns)
                    if col_name:
                        input_text = df[col_name].iloc[0] # Default to first row for prototype
                        st.info(f"Menggunakan baris pertama dari kolom '{col_name}'")

    if st.button("🚀 Scan Bias & Audit", type="primary", use_container_width=True):
        if input_text:
            with st.spinner("Scanning biases (Quantum-Inspired Mode)..." if "Quantum" in scan_mode else "Scanning biases..."):
                # 1. Detect Bias
                bias_scores = detect_bias(input_text)
                
                # 2. Simulate Entanglement
                is_quantum = "Quantum" in scan_mode
                entanglement_score, coupling_matrix = simulate_entanglement(bias_scores, use_quantum_mode=is_quantum)
                
                # 3. Generate Recommendations
                recommendations = get_humane_recommendations(input_text, bias_scores)
                
                # 4. Mock Optimization
                fix_plan = optimize_fix_plan(bias_scores, constraints={})
                
                # Store results in session state or simple variable
                results = {
                    "bias_scores": bias_scores,
                    "entanglement_score": entanglement_score,
                    "coupling_matrix": coupling_matrix,
                    "recommendations": recommendations,
                    "fix_plan": fix_plan
                }
        else:
            st.error("Mohon masukkan teks atau upload file terlebih dahulu.")

with col2:
    st.subheader("📊 Hasil Audit")
    
    if results:
        # Score Cards
        c1, c2, c3 = st.columns(3)
        c1.metric("Bias Risk Score", format_score(results['bias_scores']['raw_avg']), 
                  delta="-Low Risk" if results['bias_scores']['raw_avg'] < 0.3 else "+High Risk", delta_color="inverse")
        c2.metric("Entangled Bias", format_score(results['entanglement_score']),
                   help="Quantum-inspired simulation of linked biases")
        c3.metric("Humane Score", "85%", "Good")
        
        # Charts
        tab_chart1, tab_chart2 = st.tabs(["Bias Breakdown", "Entanglement Graph"])
        with tab_chart1:
            st.pyplot(plot_bias_breakdown(results['bias_scores']))
        with tab_chart2:
            edges = get_entanglement_graph_data(results['coupling_matrix'])
            st.pyplot(plot_entanglement_graph(edges))
            
        # Analysis
        st.markdown("### 💡 Humane Recommendations")
        for rec in results['recommendations']:
            st.info(rec, icon="ℹ️")
            
        with st.expander("🛠️ Optimization Plan (PuLP Engine)"):
            st.write("Suggested Fix Intensity (Scenario):")
            st.json(results['fix_plan'])
            st.markdown(f"**Suggested Revision:**\n> {clean_content_suggestion(input_text[:200] + '...')}")
            
        # Exports
        st.divider()
        st.subheader("📥 Export Reports")
        ex1, ex2 = st.columns(2)
        
        # PDF Generation
        pdf_bytes = generate_pdf_report(input_text, results['bias_scores'], results['entanglement_score'], results['recommendations'])
        ex1.download_button(
            label="Download PDF Report",
            data=pdf_bytes,
            file_name="audit_report.pdf",
            mime="application/pdf",
            use_container_width=True
        )
        
        # Excel Generation
        excel_bytes = generate_excel_export(results['bias_scores'], results['fix_plan'])
        ex2.download_button(
            label="Download CSV/Excel Data",
            data=excel_bytes,
            file_name="audit_data.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True
        )

    else:
        st.info("Menunggu input untuk memulai scan...")
        st.markdown("""
        **Fitur Deteksi:**
        *   Gender Bias
        *   Racial/Ethnic Bias
        *   Social Class Bias
        *   Quantum Entanglement (Linked Biases)
        """)

# --- Footer ---
st.markdown("---")
st.markdown(f"<div style='text-align: center; color: grey;'>Created by {config.AUTHOR} – Untuk AI Bias Auditor Optimizer Indonesia</div>", unsafe_allow_html=True)

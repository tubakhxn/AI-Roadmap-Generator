import streamlit as st
from roadmap_generator import generate_roadmap, export_roadmap_text, export_roadmap_pdf

st.set_page_config(page_title="AI Roadmap Generator", layout="centered")
st.title("AI Roadmap Generator")

st.markdown("""
Generate a personalized, practical learning roadmap for your AI or software career goal.
""")

with st.form("roadmap_form"):
    career_goal = st.text_input("Career Goal", placeholder="e.g. ML Intern, Backend Developer")
    current_level = st.selectbox("Current Level", ["Beginner", "Intermediate"])
    time_per_day = st.number_input("Time Available Per Day (hours)", min_value=0.5, max_value=12.0, value=1.0, step=0.5)
    submitted = st.form_submit_button("Generate Roadmap")

if submitted:
    with st.spinner("Generating roadmap..."):
        roadmap = generate_roadmap(career_goal, current_level, time_per_day)
    if roadmap:
        st.header("Your Personalized Roadmap")
        for week, section in enumerate(roadmap, 1):
            st.subheader(f"Week {week}")
            st.markdown(f"**Topics:** {section['topics']}")
            st.markdown(f"**Project:** {section['project']}")
        st.markdown("---")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("Export as Text"):
                text = export_roadmap_text(roadmap)
                st.download_button("Download Roadmap.txt", text, file_name="roadmap.txt")
        with col2:
            if st.button("Export as PDF"):
                pdf_bytes = export_roadmap_pdf(roadmap)
                if pdf_bytes:
                    st.download_button("Download Roadmap.pdf", pdf_bytes, file_name="roadmap.pdf")
                else:
                    st.warning("PDF export requires the 'fpdf' package. Please install it.")
    else:
        st.error("Could not generate roadmap. Please check your input or try again.")

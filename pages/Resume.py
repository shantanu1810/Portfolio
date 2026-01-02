import streamlit as st
from PIL import Image

icon=Image.open("resume.jpg")
title="Resume"

st.set_page_config(page_icon=icon,page_title=title,layout="wide",initial_sidebar_state="collapsed")

st.markdown(
    """
    <style>
        div[data-testid="stToolbar"] {
        visibility: hidden;
        height: 0%;
        position: fixed;
        }
        div[data-testid="stDecoration"] {
        visibility: hidden;
        height: 0%;
        position: fixed;
        }
        div[data-testid="stStatusWidget"] {
        visibility: hidden;
        height: 0%;
        position: fixed;
        }
        #MainMenu {
        visibility: hidden;
        height: 0%;
        }
        header {
        visibility: hidden;
        height: 0%;
        }
        footer {
        visibility: hidden;
        height: 0%;
        }
    </style>
    """,
    unsafe_allow_html=True
)

col0,col1,col2,col3=st.columns(4)
with col0:
    st.page_link("index.py",label="Home")
with col1:
    st.page_link("pages/projects.py",label="Projects")
with col2:
    st.page_link("pages/Contact.py",label="Contact")
with col3:
    st.page_link("pages/Resume.py",label="Resume")

st.title("My Resume")
st.write("##### You can download my resume from here.")
try:
    with open("Shantanu_pramanik_resume.pdf", "rb") as file:
        download=st.download_button(
            label="Download Resume",
            data=file,
            file_name="Shantanu_pramanik_resume.pdf",
            mime="application/pdf"
        )
    if download:
        st.success("Resume Download Successfully")
except FileNotFoundError:
    st.error("Some Error Occurs")



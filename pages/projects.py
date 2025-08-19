import streamlit as st
from PIL import Image


icon=Image.open("projects.jpg")
title="Projects"
st.set_page_config(page_title=title,page_icon=icon,layout="wide",initial_sidebar_state="collapsed")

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
projects=list([
    {'name':"Quize Application using Django\n","desc":"""   It is a Quize Application Where user can practice their knowlwdge.\n
    • Generating Question for quize and after the user submit the answers show them the correct answers using HTML, CSS, and JavaScript.\n
    • Storing new question in the Database and also present the users rank according to their Scores.
""", "link":"https://github.com/shantanu1810/Django-Project","deploy":""},
    {'name':"Sorting and Searching Visualization \n","desc":"""    • Created a visualization technique of searching algorithms (linear and binary search) and some sorting algorithms (Bubble, Selection, and Insertion sort).\n
    • It is created using JavaScript and display in web by using HTML and CSS. Using DOM technique with React JS to handle the events.
""", "link":"https://github.com/shantanu1810/Sorting-and-Searching-Visualization","deploy":"https://shantanu1810.github.io/Sorting-and-Searching-Visualization/"},
    {'name':"Motion Detection and Temperature Alert System in IOT\n","desc":"""    • Components - Raspberry Pi Pico W, PIR sensor, Buzzer, IR Sensor, RCWL 0516, and DHT11 Temperature & Humidity sensor.\n
    • Programming Language - Python, Software - Thorny \n
    • It is a simple Motion and temperature monitoring system that send alert to the system when motion detected and alert buzzer is on when temperature is much high.\n
""", "link":"","deploy":""}]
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

st.markdown("### <u>PROJECTS</u>",unsafe_allow_html=True)
i=1
for p in projects:
    st.markdown(f"##### <u>{i}. {p['name']} </u>",unsafe_allow_html=True)
    st.write(f"{p['desc']}")
    if(not p['link']==""):
        st.write(f"Code link - {p['link']}")
    if(not p['deploy']==""):
        st.write(f"Deploy link - {p['deploy']}")
    i+=1



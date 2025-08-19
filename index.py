import streamlit as st
from PIL import Image

Page_title="Shantanu Pramanik"
icon=Image.open("portfolio.png")
st.set_page_config(page_title=Page_title,page_icon=icon,layout="wide",initial_sidebar_state="collapsed")

st.markdown(
    """
    <style>
        div.stColumn{
            width:25%;
        }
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

name="Shantanu Pramanik"
contact="9330097696"
email="shantanupramanik62@gmail.com"
github="https://github.com/shantanu1810"
linkedle="https://www.linkedin.com/in/shantanu-pramanik-474b97272?utm_source=share&utm_campaign=share_via&utm_content=profile&utm_medium=android_app"


col0,col1,col2,col3=st.columns(4)
with col0:
    st.page_link("index.py",label="Home")
with col1:
    st.page_link("pages/projects.py",label="Projects")
with col2:
    st.page_link("pages/Contact.py",label="Contact")
with col3:
    st.page_link("pages/Resume.py",label="Resume")

column1,column2=st.columns([1,4])
with column1:
    image=Image.open("ShantanuPramanik_photo.jpg")
    st.image(image,width=180)

with column2:
    st.title(name)
    st.write("Computer Science and Engineering (Artificial Intelligence and Machine Learning)")
    st.write("Location - Kolkata, West Bengal, India")
    st.page_link(github,label=":blue[GitHub]")
    st.page_link(linkedle,label=":blue[Linkedln]")

intro="""
Hello, I'm Shantanu Pramanik, BTech student in the field on Computer Science and Engineering with specialization in Artificial intelligence and Machine Learning.\n
I had completed my schooling from The Central Modern school, Barasat.
Currently I am studing in Dr. Sudhir Chandra Sur Institute in the field of Computer Science and Engineering(Artificial Intelligent and Machine learning).\n\n
I am passionate about Machine learning and Artificial Intelligence. I have a strong foundation in python and machine learning algorithms. I am egar to apply my skills in real world problems.

"""
st.markdown("### <u>INTRODUCTION</u>",unsafe_allow_html=True)
st.write(intro)
st.markdown("### <u>EDUCATION</u>",unsafe_allow_html=True)
st.markdown(
    """
    <style>
        .subparthead{
            float:left;
            font-weight: bold;
            width:19%;
            text-align: center;
            border: 2px solid white;
        }
        .subpartheadschool{
            float:left;
            font-weight: bold;
            width:40%;
            text-align: center;
            border: 2px solid white;
        }
        .values{
            float: left;
            width: 19%;
            text-align: center;
            border: 2px solid white;
            padding:20px 0px;
        }
        .values_school{
            float: left;
            width: 40%;
            text-align: center;
            border: 2px solid white;
            padding:20px 0px;
        }
    </style>
    <div class="education">
    <br>
        <div class="subparthead">Class</div>
        <div class="subparthead">Board</div>
        <div class="subpartheadschool">School</div>
        <div class="subparthead">Percentage</div>
        <div class="values">Secondary</div>
        <div class="values">ICSE</div>
        <div class="values_school">The Central Modern School</div>
        <div class="values">90%</div>
        <div class="values">Higher Secondary</div>
        <div class="values">ISC</div>
        <div class="values_school">The Central Modern School</div>
        <div class="values">87.66%</div>
    </div>
    """,
    unsafe_allow_html=True
)
st.markdown("##### Currently, i am pursuing my BTech degree from Dr. Sudhir Chandra Sur Institute of Technology. Right now i am in final year(4th year) and my CGPA till now is 8.578")

st.markdown("### <u>SKILLS AND EXPERTISE</u>",unsafe_allow_html=True)
skill=""":blue[Web Development] – HTML, CSS, Bootstrap, JavaScript, Reach JS, Node JS | Django | Streamlit\n
:blue[Data Base] – MySQL\n
:blue[Programming Languages] – C, Python, Java, JavaScript\n
:blue[Soft-wares] – VS Code, Jupyter Notebook, GitHub, Eclipse, Visual Studio\n
:blue[Version Control] – Git \n
:blue[Experience] – Machine learning, Deep Learning, Artificial Intelligence, Data Analytics, Data Mining. """

st.write(skill)

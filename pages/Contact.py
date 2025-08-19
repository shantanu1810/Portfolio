import streamlit as st
import smtplib
from email.message import EmailMessage
from PIL import Image

icon=Image.open("contact.png")
title="Contact"
st.set_page_config(page_title=title,page_icon=icon,initial_sidebar_state="collapsed",layout="wide")


def email_alert(subject,body,to):
    msg=EmailMessage()
    msg.set_content(body)
    msg['subject']=subject
    msg['to']=to
 
    user="exampleemailforalertsystem123@gmail.com"
    password="caxitxlsynsvldct"
    msg['from']=user
    server=smtplib.SMTP("smtp.gmail.com",587)
    server.starttls()
    server.login(user,password)
    server.send_message(msg)
    server.quit()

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


email="shantanupramanik62@gmail.com"
phone="9330097696"

col0,col1,col2,col3=st.columns(4)
with col0:
    st.page_link("index.py",label="Home")
with col1:
    st.page_link("pages/projects.py",label="Projects")
with col2:
    st.page_link("pages/Contact.py",label="Contact")
with col3:
    st.page_link("pages/Resume.py",label="Resume")

st.subheader("Contact Details")
st.write(f"Email Id - {email}")
st.write(f"Mobile Number - +91 {phone}")

st.subheader("Send a Message ")
with st.form("my_form"):
    name = st.text_input("Enter your name:", key="your_name")
    message = st.text_input("Enter your message:",key='your_message')
    submitted = st.form_submit_button("Send")

if submitted:
    try:
        if not name.strip():
            st.error("Please give your name!")
        elif not message.strip():
            st.error("Please write some meessage to send")
        else:
            st.success("Message Send Successfully.")
            email_alert(str("Message from "+name),message,"exampleemailforalertsystem123@gmail.com")
    except:
        st.error("Something went wrong")
import streamlit as st
import requests

st.title("Login System")

menu = st.sidebar.selectbox(
    "Select",
    ["Register","Login"]
)

username = st.text_input("Username")

password = st.text_input(
    "Password",
    type="password"
)

if menu=="Register":

    if st.button("Register"):

        response = requests.post(
            "http://127.0.0.1:8000/register",
            json={
                "username":username,
                "password":password
            }
        )

        st.write(response.json())

if menu=="Login":

    if st.button("Login"):

        response = requests.post(
            "http://127.0.0.1:8000/login",
            json={
                "username":username,
                "password":password
            }
        )

        st.write(response.json())

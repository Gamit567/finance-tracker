import streamlit as st


def login_function(username,password):
    pass


def signup_function():
    st.switch_page("pages/signup_page.py")

username = st.text_input(label="Username")
passowrd = st.text_input(label="passsword")
login_button = st.button(label="Login",on_click=login_function(),args=(username,passowrd))
signup_button = st.button(label = "sign up",on_click=signup_function)
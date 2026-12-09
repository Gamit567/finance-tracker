import streamlit as st

def return_function():
    st.switch_page("main.py")
return_button = st.button(label="return",on_click=return_function)
st.write("login page")
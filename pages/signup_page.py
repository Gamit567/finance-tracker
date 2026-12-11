import streamlit as st
from typing import Literal

from pydantic import BaseModel, Field, ValidationError

class Run(BaseModel):
    """A run record: the checks of validate_run, declared."""

    n

def return_function():
    st.switch_page("main.py")

def create_function(name,sur,age,use,pas):
    if name == "" or sur == "" or use == "" == pas is "":
        st.error("please make sure enter all the values")
    elif len(pas):
        st.error("please make sure the password has atleast 8 numbers")


st.write("sign up")

name_input = st.text_input(label="enter your name")
surname_input = st.text_input(label="enter your surname")
age_input = st.number_input(label="enter your age",min_value=18,step=1,max_value=100)
username_input = st.text_input(label="enter your username")
password_input = st.text_input(label="enter your password")
create_account = st.button(label="create account",on_click=create_function,args=[name_input,surname_input,age_input,username_input,password_input])
return_button = st.button(label="return",on_click=return_function)


try:
    pass
except:pass
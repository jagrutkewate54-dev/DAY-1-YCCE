import streamlit as st
import pandas as pd
import numpy as np

st.title("My First Streamlit App")
st.write("Hello Jagrut")
st.text("Lets Start")

name=st.text_input("Enter Name")

if st.button("Greet"):
    st.success(f"Hello,{name}!")

df=pd.DataFrame(np.random.randn(10,2), columns=['A','B'] )
st.line_chart(df)
st.bar_chart(df)

st.sidebar.title("Navigation")
st.image("https://media.istockphoto.com/id/814423752/photo/eye-of-model-with-colorful-art-make-up-close-up.jpg?s=612x612&w=0&k=20&c=l15OdMWjgCKycMMShP8UK94ELVlEGvt7GmB_esHWPYE=",caption="Sample Image")
st.video("https://www.youtube.com/watch?v=AU8qGExKKcE")

upload_file=st.file_uploader("Upload a CSV",type='csv')

if upload_file:
    df=pd.read_csv(upload_file)
    st.dataframe(df)
    
st.header("This is a header")
st.subheader("This is a subheader")

st.markdown("**Bold**,*Italic*,'Code',[Link](https://streamlit.io)")
st.code("for i in range(5):print(i)",language="python")

st.text_input("What's your name?")
st.text_area("Write something...")
st.number_input("Pick a number", min_value=0, max_value=100)
st.slider("Choose a range", 0, 100)
st.selectbox("Select a fruit", ["Apple", "Banana", "Mango"])
st.multiselect("Choose toppings", ["Cheese", "Tomato", "Olives" ])
st.radio("Pick one", ["Option A", "Option B"])
st.checkbox("I agree to the terms")

if st.checkbox("Show Details"):
    st.info("Here are more details...")

option=st.radio("Choose view",["Show Chart","show table"])

if option=="Show Chart":
    st.write("Chart would apper here")
else:
    st.write("Table would apper here")

with st.form("login_form"):
    username = st.text_input("Username")
    password = st.text_input("Password",type="password")
    submitted = st.form_submit_button("Login")

if submitted:
    st.success(f"Welcome,{username}!")

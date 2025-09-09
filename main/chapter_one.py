import streamlit as st

st.title("Hello recommender app")
st.subheader("Brewed with streamlit")
st.text("Welcome to your first interactive app")
st.write("Choose your favourite variety of code")

code = st.selectbox("Your favourite coding language: ",["C++","Rust","Go","JS","Java"])

st.write(f"Your choice is {code},Wonderful choice!")

st.success("Enjoy your coding journey!")

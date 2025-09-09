import streamlit as st

st.title("Chai Taste Poll")

col1 , col2 = st.columns(2)

with col1:
    st.header("Masala Chai")
    st.image("https://images.unsplash.com/photo-1630748662359-40a2105640c7?w=900&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxzZWFyY2h8NHx8Y2hhaXxlbnwwfHwwfHx8MA%3D%3D",width = 200)
    vote1 = st.button("Vote Masala Chai")

with col2:
    st.header("Green Chai")
    st.image("https://plus.unsplash.com/premium_photo-1677528573563-44ac31cd3b7e?w=900&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxzZWFyY2h8Nnx8Y2hhaXxlbnwwfHwwfHx8MA%3D%3D",width = 200)
    vote2 = st.button("Vote Green Chai")

if vote1:
    st.success("Thanks for voting Masala Chai")
elif vote2:
    st.success("Thanks for voting Green Chai")

name = st.sidebar.text_input("Enter your name")
tea = st.sidebar.selectbox("Choose your chai",["Masala","Green","Adrak","Kesar"])

st.write(f"Welcome {name} and your {tea} is getting ready")

with st.expander("Show Chai making instructions"):
    st.write("""
    1. Boil water with tea leaves
    2. Add milk and hearbs
    3. Serve hot
""")
    
st.markdown("#Welcome to Chai App")
st.markdown("> Blockquote")
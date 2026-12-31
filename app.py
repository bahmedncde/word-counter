import streamlit as st

st.title("Word Counter")

text = st.text_area("Enter your text")

if st.button("Count Words"):
    words = len(text.split())
    st.success(f"Total words: {words}")
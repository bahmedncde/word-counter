import streamlit as st

st.title("My Advanced Word Counter")

text = st.text_area("Enter your text")

if st.button("Count Words"):
    words = len(text.split())
    st.success(f"Total words: {words}")
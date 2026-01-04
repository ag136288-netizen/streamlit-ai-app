import streamlit as st

st.set_page_config(page_title="My AI App", page_icon="🤖")

st.title("🤖 Welcome to My AI")
st.write("Congratulations! Your AI app is live.")

name = st.text_input("Apna naam likho")

if name:
    st.success(f"Hello {name}, welcome to your own AI!")

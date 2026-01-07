import streamlit as st

st.set_page_config(page_title="My First AI App")

st.title("🤖 My First AI App")
st.write("Welcome! Ye meri pehli AI app hai 🚀")

user_input = st.text_input("Kuch bhi likho:")

if user_input:
    st.success(f"Tumne likha: {user_input}")

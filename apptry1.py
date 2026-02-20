import streamlit as st

st.title("🌱 My Self-Care AI")

st.write("Things to care for today:")

water = st.checkbox("Drink Water 💧")
exercise = st.checkbox("Exercise 🏃")
walk = st.checkbox("Walking 🚶")
reading = st.checkbox("Reading 📖")

journal = st.text_area("How was your day?")

if st.button("Save"):
    st.success("Good job taking care of yourself today 🤍")
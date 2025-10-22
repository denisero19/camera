import streamlit as st

foto = st.camera_input("Tirar uma foto..")

if foto:
    st.image(foto)
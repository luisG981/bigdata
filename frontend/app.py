import streamlit as st
import requests
import os

API_URL = os.getenv("API_URL", "http://backend:8000")

st.set_page_config(page_title="TechStore Dashboard", layout="wide")

st.title("TechStore Dashboard")
st.caption("Curso Big Data – Ventas y Productos")

col1, col2 = st.columns(2)

if col1.button("Probar /health"):
    try:
        st.write(requests.get(f"{API_URL}/health", timeout=10).json())
    except Exception as e:
        st.error(str(e))

if col2.button("Listar productos"):
    try:
        st.json(requests.get(f"{API_URL}/products", timeout=10).json())
    except Exception as e:
        st.error(str(e))

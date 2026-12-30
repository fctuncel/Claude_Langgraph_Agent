import streamlit as st
import requests 

API_URL = st.secrets["API_URL"] # "http://127.0.0.1:8000/analyze"

st.set_page_config(page_title="Multi Agent Customer Support", layout="wide")

st.title("Multi Agent Customer Support")

# Kullanıcı müşteri talebi için metin alanı
user_request = st.text_area("Müşteri Talebi", placeholder="Müşteri talebini yazın ...", height=150)

# Kullanıcı talebini gönder
analyze_button = st.button("Talebi analiz et") 

if analyze_button and user_request:  # Eğer butona basıldıysa ve user request varsa

    response = requests.post(API_URL, json={"user_request": user_request})

    # HTTP isteğinin başarılı olup olmadığını kontrol et
    response.raise_for_status()

    result = response.json()

    # Frontend'de göster
    st.json(result)

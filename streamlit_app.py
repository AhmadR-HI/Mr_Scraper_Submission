import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/scrape_ai"

st.title("SCRAPER")

url = st.text_input("Enter URL to scrape:")
prompt = st.text_area("Enter your question or command:")

if st.button("Send"):
    if not url:
        st.warning("Please enter a URL.")
    else:
        st.info("Sending request to API...")
        payload = {"url": url, "prompt": prompt}
        try:
            response = requests.post(API_URL, json=payload)
            if response.status_code == 200:
                data = response.json()
                st.json(data)
            else:
                st.error(f"API Error {response.status_code}: {response.text}")
        except Exception as e:
            st.error(f"Request failed: {e}")

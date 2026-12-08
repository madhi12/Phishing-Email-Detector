import streamlit as st
import pandas as pd
import os
from dotenv import load_dotenv
from groq import Groq

# Load API key
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="AI Phishing Email Detector",
    page_icon="🛡️",
    layout="wide"
)

# Application heading
st.title("🛡️ AI Phishing Email Detector")

st.write(
    "Upload an email dataset to identify phishing "
    "and legitimate emails using AI."
)

st.info("Welcome! Your phishing detection system is being developed.")

st.subheader("📂 Upload Your Email Dataset")

uploaded_file = st.file_uploader(
    "Choose your emails.csv file",
    type=["csv"]
)

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.success("CSV file uploaded successfully!")

    st.subheader("Dataset Preview")
    st.dataframe(df)
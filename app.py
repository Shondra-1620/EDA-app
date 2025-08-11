import streamlit as st
import pandas as pd
from modules.data_loader import load_csv
from modules.eda_numeric import numeric_eda
from modules.eda_categorical import categorical_eda

st.set_page_config(page_title="EDA App", layout="wide")

st.title("📊 Automated EDA App")
st.write("Upload a CSV file to explore its numeric and categorical features.")

uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"])

if uploaded_file:
    df = load_csv(uploaded_file)

    st.subheader("Data Preview")
    st.dataframe(df.head())

    st.markdown("---")
    numeric_eda(df)
    st.markdown("---")
    categorical_eda(df)

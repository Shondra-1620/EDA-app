import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

def numeric_eda(df):
    """Perform EDA on numeric columns."""
    num_cols = df.select_dtypes(include=['int64', 'float64']).columns.tolist()

    if not num_cols:
        st.warning("No numeric columns found.")
        return

    st.subheader("Numeric Column Analysis")
    st.write(f"Found {len(num_cols)} numeric columns: {num_cols}")

    st.write(df[num_cols].describe())

    col_choice = st.selectbox("Select numeric column to visualize", num_cols)

    fig, ax = plt.subplots()
    df[col_choice].hist(bins=20, ax=ax)
    ax.set_title(f"Histogram of {col_choice}")
    st.pyplot(fig)

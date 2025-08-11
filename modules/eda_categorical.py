import streamlit as st
import matplotlib.pyplot as plt

def categorical_eda(df):
    """Perform EDA on categorical columns."""
    cat_cols = df.select_dtypes(include=['object', 'category']).columns.tolist()

    if not cat_cols:
        st.warning("No categorical columns found.")
        return

    st.subheader("Categorical Column Analysis")
    st.write(f"Found {len(cat_cols)} categorical columns: {cat_cols}")

    col_choice = st.selectbox("Select categorical column to visualize", cat_cols)

    fig, ax = plt.subplots()
    df[col_choice].value_counts().plot(kind='bar', ax=ax)
    ax.set_title(f"Bar Plot of {col_choice}")
    st.pyplot(fig)

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os

# ----------------------------
# Load Dataset
# ----------------------------
file_path = "metadata.csv"

if not os.path.exists(file_path):
    st.error(f"File '{file_path}' not found. Please make sure it is in the same folder as this script.")
else:
    df = pd.read_csv(file_path)

    # ----------------------------
    # Preprocess Data
    # ----------------------------
    df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
    df['year'] = df['publish_time'].dt.year
    df = df.dropna(subset=['year'])  # remove rows with missing year

    # ----------------------------
    # Streamlit App Layout
    # ----------------------------
    st.title("📊 CORD-19 Data Explorer")
    st.write("Simple exploration of COVID-19 research papers (subset).")

    # Interactive year range slider
    min_year, max_year = int(df['year'].min()), int(df['year'].max())
    year_range = st.slider(
        "Select year range",
        min_year,
        max_year,
        (2020, 2021)
    )

    # Filter data
    df_filtered = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]

    # Show sample data
    st.subheader("🔎 Filtered Sample Data")
    st.write(df_filtered.head())

    # ----------------------------
    # Plot publications by year
    # ----------------------------
    st.subheader("📈 Publications by Year")
    year_counts = df_filtered['year'].value_counts().sort_index()

    fig, ax = plt.subplots()
    ax.bar(year_counts.index, year_counts.values, color="skyblue")
    ax.set_title("Publications by Year")
    ax.set_xlabel("Year")
    ax.set_ylabel("Number of Papers")

    st.pyplot(fig)

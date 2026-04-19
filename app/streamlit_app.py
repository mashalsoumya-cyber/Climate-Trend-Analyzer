import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="Climate Trend Analyzer", layout="wide")
st.title("Climate Trend Analyzer Dashboard")

cleaned_file = "data/processed/climate_data_cleaned.csv"
forecast_file = "outputs/tables/forecast.csv"
anomaly_file = "outputs/tables/anomalies.csv"

if os.path.exists(cleaned_file):
    df = pd.read_csv(cleaned_file)
    df["date"] = pd.to_datetime(df["date"])

    st.subheader("Dataset Preview")
    st.dataframe(df.head())

    st.subheader("Temperature Trend")
    st.line_chart(df.set_index("date")["temperature_c"])

    st.subheader("Rainfall Trend")
    st.line_chart(df.set_index("date")["rainfall_mm"])

    st.subheader("CO₂ Trend")
    st.line_chart(df.set_index("date")["co2_ppm"])

    if os.path.exists(anomaly_file):
        anomalies = pd.read_csv(anomaly_file)
        st.subheader("Detected Anomalies")
        st.dataframe(anomalies.head(20))

    if os.path.exists(forecast_file):
        forecast_df = pd.read_csv(forecast_file)
        forecast_df["date"] = pd.to_datetime(forecast_df["date"])
        st.subheader("Forecasted Temperature")
        st.line_chart(forecast_df.set_index("date")["forecast_temperature_c"])

else:
    st.warning("Run main.py first to generate cleaned data and outputs.")
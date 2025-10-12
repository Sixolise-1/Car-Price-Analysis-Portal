import os
import streamlit as st
from google.cloud import bigquery
import pandas as pd
import plotly.express as px

# 🔐 Edit this path to your JSON:
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "" # put the key account here

TABLE = "`datawarehouse1-468916.Car_Price_Prediction.CarPricePredictionTable`"

st.set_page_config(page_title="Mileage vs Price", page_icon="📉", layout="wide")
st.title("📉 Mileage vs Price — Does mileage bring the price down?")

# Optional filters
max_rows = st.sidebar.slider("Sample rows (for faster plotting)", 1000, 50000, 10000, step=1000)

query = f"""
-- Raw mileage & price for scatter
SELECT
  Mileage,
  Price,
  Make,
  Model,
  Year
FROM {TABLE}
WHERE Price IS NOT NULL AND Mileage IS NOT NULL
LIMIT {max_rows}
"""

@st.cache_data(ttl=600)
def run_query(sql: str) -> pd.DataFrame:
    client = bigquery.Client()
    return client.query(sql).to_dataframe()

df = run_query(query)

if df.empty:
    st.warning("No data returned.")
else:
    # Clean obvious outliers if desired
    df = df[(df["Mileage"] >= 0) & (df["Price"] > 0)]

    corr = df["Mileage"].corr(df["Price"])
    st.metric("Pearson correlation (Mileage vs Price)", f"{corr:.3f}")

    st.subheader("Scatter: Mileage vs Price")
    fig = px.scatter(
        df,
        x="Mileage",
        y="Price",
        color="Make",
        hover_data=["Model", "Year"],
        title="Mileage vs Price (colored by Brand)"
    )
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Data")
    st.dataframe(df.head(1000))

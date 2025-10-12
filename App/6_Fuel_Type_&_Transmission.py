import os
import streamlit as st
from google.cloud import bigquery
import pandas as pd
import plotly.express as px

os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "" # put the key account here
TABLE = "`datawarehouse1-468916.Car_Price_Prediction.CarPricePredictionTable`"

st.title("⚙️ Fuel Type & Transmission — Do these affect value?")

query_fuel = f"""
SELECT 
  `Fuel Type` AS Fuel_Type,
  ROUND(AVG(Price), 2) AS avg_price
FROM {TABLE}
GROUP BY `Fuel Type`
ORDER BY avg_price DESC
"""

query_trans = f"""
SELECT 
  Transmission, 
  ROUND(AVG(Price), 2) AS avg_price
FROM {TABLE}
GROUP BY Transmission
ORDER BY avg_price DESC
"""

@st.cache_data(ttl=600)
def run_query(sql):
    client = bigquery.Client()
    return client.query(sql).to_dataframe()

df_fuel = run_query(query_fuel)
df_trans = run_query(query_trans)

col1, col2 = st.columns(2)

with col1:
    st.subheader("Fuel Type vs Price")
    if not df_fuel.empty:
        # Simple bar chart with different colors for each fuel type
        fig1 = px.bar(df_fuel, x="Fuel_Type", y="avg_price", 
                     color="Fuel_Type",
                     title="Fuel Type Effect on Price")
        
        # Clean up the layout
        fig1.update_layout(
            yaxis=dict(
                title="Average Price",
                showgrid=True,
                gridcolor='lightgray',
                showline=False
            ),
            xaxis=dict(
                title="Fuel Type",
                showline=True,
                linecolor='lightgray'
            ),
            showlegend=False
        )
        
        # Add value labels on bars
        fig1.update_traces(texttemplate='%{y:,.0f}', textposition='outside')
        
        st.plotly_chart(fig1, use_container_width=True)
        st.dataframe(df_fuel)

with col2:
    st.subheader("Transmission vs Price")
    if not df_trans.empty:
        # Pie chart for transmission
        fig2 = px.pie(df_trans, values="avg_price", names="Transmission", 
                     title="Transmission Effect on Price")
        st.plotly_chart(fig2, use_container_width=True)
        st.dataframe(df_trans)
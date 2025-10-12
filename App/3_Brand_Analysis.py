import os
import streamlit as st
from google.cloud import bigquery
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "" # put the key account here
TABLE = "`datawarehouse1-468916.Car_Price_Prediction.CarPricePredictionTable`"

st.title("🏷️ Brand Analysis — Which brands are more expensive?")

query = f"""
SELECT 
  Make, 
  ROUND(AVG(Price), 2) AS avg_price
FROM {TABLE}
GROUP BY Make
ORDER BY avg_price DESC
"""

@st.cache_data(ttl=600)
def run_query(sql):
    client = bigquery.Client()
    return client.query(sql).to_dataframe()

df = run_query(query)

if not df.empty:
    # Calculate appropriate y-axis range with smaller intervals
    min_price = df['avg_price'].min()
    max_price = df['avg_price'].max()
    
    # Create a more sensitive y-axis scale
    y_range = [min_price * 0.9, max_price * 1.1]  # Add 10% padding
    
    # Create the bar chart with improved y-axis settings
    fig = px.bar(df.head(20), x="Make", y="avg_price", 
                 color="Make",
                 title="Brands by Average Price")
    
    # Customize the y-axis for better granularity
    fig.update_layout(
        yaxis=dict(
            range=y_range,
            tickmode='linear',
            dtick=(max_price - min_price) / 20,  # More ticks for better granularity
            tickformat=",.0f",  # Format numbers with commas
            title="Average Price"
        ),
        xaxis=dict(
            title="Brand",
            tickangle=45  # Rotate x-axis labels for better readability
        )
    )
    
    # Add value labels on top of each bar
    fig.update_traces(
        texttemplate='%{y:,.0f}',
        textposition='outside'
    )
    
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(df)
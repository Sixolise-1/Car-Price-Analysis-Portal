import os
import streamlit as st
from google.cloud import bigquery
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "" # put the key account here
TABLE = "`datawarehouse1-468916.Car_Price_Prediction.CarPricePredictionTable`"

st.title("🧩 Model Analysis — Which models are more expensive?")

query = f"""
SELECT 
  Model, 
  ROUND(AVG(Price), 2) AS avg_price
FROM {TABLE}
GROUP BY Model
ORDER BY avg_price DESC
LIMIT 15
"""

@st.cache_data(ttl=600)
def run_query(sql):
    client = bigquery.Client()
    return client.query(sql).to_dataframe()

df = run_query(query)

if not df.empty:
    # Create a 3D-like pie chart
    fig = go.Figure(data=[go.Pie(
        labels=df['Model'],
        values=df['avg_price'],
        hole=0.3,  # Creates a donut chart which often looks more 3D
        pull=[0.05] * len(df),  # Slightly separate all slices for 3D effect
        marker=dict(
            line=dict(color='#ffffff', width=2),  # White borders between slices
            colors=px.colors.qualitative.Bold  # Vibrant colors for 3D effect
        ),
        textinfo='percent+label',
        textposition='outside',
        insidetextorientation='radial'
    )])
    
    # Add 3D styling
    fig.update_traces(
        hoverinfo='label+percent+value',
        textfont_size=14,
        marker=dict(line=dict(color='#000000', width=1))
    )
    
    # Update layout for 3D appearance
    fig.update_layout(
        title_text="Top 5 Most Expensive Models by Average Price",
        title_font_size=20,
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        # Add shadow and depth effects
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        height=600,
        # Add annotations for 3D effect
        annotations=[dict(
            text='Average Price',
            x=0.5,
            y=0.5,
            font_size=15,
            showarrow=False,
            font_color='gray'
        )]
    )
    
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(df)
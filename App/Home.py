import streamlit as st
from PIL import Image
import os

# --- Page config ---
st.set_page_config(
    page_title="Auto Analytics Portal", 
    page_icon="🚥", 
    layout="wide"
)

# Load and display the image
try:
    image = Image.open("Car.jpg")
    st.image(image, use_column_width=True)
except:
    st.warning("Car image not found. Please ensure 'Car.jpg' is in the same directory.")

# --- Header Section ---
st.title("Auto Analytics Portal")
st.markdown("""
### Welcome to Our Car Market Intelligence Platform

Explore comprehensive insights and analytics on car pricing trends, brand comparisons, 
and market dynamics using our advanced data visualization tools.
""")

# Create metrics row
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Number Of Cars Analyzed", "8,500+", "60%")
with col2:
    st.metric("Average Price", "$25,128", "-2.3%")
with col3:
    st.metric("Data Coverage", "2000-2021", "Updated Monthly")

st.markdown("---")

# Main call-to-action
st.subheader("Ready to Explore the Data?")
st.markdown("""
Our analytics dashboard provides detailed insights into car pricing trends, brand comparisons, 
and market dynamics. Click below to access the full suite of analytical tools.
""")

if st.button("🚀 Launch Analytics Dashboard", type="primary", use_container_width=True):
    st.switch_page("pages/2_Explore.py")

st.markdown("---")

# Data Source Information
st.subheader("🔍 About Our Data")
st.markdown("""
Our platform analyzes comprehensive car market data with detailed information including:

- **Pricing Data**: Current market values and historical trends
- **Technical Specifications**: Engine details, fuel types, and transmission
- **Vehicle Attributes**: Mileage, age, condition, and more
- **Market Coverage**: Data from multiple regions and time periods

All analytics are updated daily to ensure you have access to the most current market insights.
""")

# Footer
st.markdown("---")
st.markdown(
    """
    <div style="text-align: center; padding: 20px;">
        <p>© 2025 Car Data Analytics | Built with Streamlit & BigQuery</p>
    </div>
    """, 
    unsafe_allow_html=True
)
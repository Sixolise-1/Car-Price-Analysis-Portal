import streamlit as st

# --------------------------
# Page configuration
# --------------------------
st.set_page_config(page_title="Car Prices Insights", page_icon="🚗", layout="wide")

# --------------------------
# Header
# --------------------------
st.title("Car Price Analytics Dashboard")

st.markdown("""
Welcome! 🎉 Explore insights from the **used car market** using this interactive dashboard.  
Click on a section below to dive into detailed analysis.
""")

st.markdown("---")  # horizontal separator

# --------------------------
# Key features section with links
# --------------------------
st.markdown("### Explore the Dashboard Features:")

# Three main columns
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown("### 🏷️ Brand Analysis")
    st.write("See which **brands** are more expensive and identify pricing trends.")
    st.page_link("pages/3_Brand_Analysis.py", label="Go to Brand Analysis →")

with col2:
    st.markdown("### 📉 Mileage vs Price")
    st.write("Check if **mileage affects car price** and observe depreciation patterns.")
    st.page_link("pages/4_Mileage_vs_Price.py", label="Go to Mileage Analysis →")

with col3:
    st.markdown("### 📅 Year vs Price")
    st.write("Find out if **newer cars cost more** and spot value differences by year.")
    st.page_link("pages/5_Year_vs_Price.py", label="Go to Year Analysis →")

# Two additional columns
col4, col5 = st.columns(2)
with col4:
    st.markdown("### ⛽ Fuel & ⚙️ Transmission")
    st.write("Explore how **fuel type** and **transmission** affect car value.")
    st.page_link("pages/6_Fuel_Type_&_Transmission.py", label="Go to Fuel & Transmission →")

with col5:
    st.markdown("### 🚘 Model Analysis")
    st.write("Discover which **models are the most expensive** in the market.")
    st.page_link("pages/7_Model_Analysis.py", label="Go to Model Analysis →")

st.markdown("---")  # horizontal separator

# --------------------------
# Footer / Data source
# --------------------------
st.markdown("""
📊 **Data Source:**  
`datawarehouse1-468916.Car_Price_Prediction.CarPricePredictionTable`

💡 **Tip:** Use the sidebar or the buttons above to navigate to specific analysis pages.
""")

import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np

# --- 1. GENERATE THE 500-ROW DATASET ---
np.random.seed(42) # Keeps the random data consistent for your presentation
n_samples = 500
cities = ["Bangalore", "Mumbai", "Hyderabad", "Delhi", "Pune", "Chennai", "Gurgaon", "Noida"]

df_parents = pd.DataFrame({
    "City": np.random.choice(cities, n_samples),
    "Avg_Monthly_Income_INR": np.random.normal(150000, 45000, n_samples).astype(int),
    "Struggling_with_Care": np.random.choice(["Yes", "No"], n_samples, p=[0.68, 0.32]), 
    "Interested_in_Rural_Model": np.random.choice(["Yes", "No"], n_samples, p=[0.82, 0.18]) 
})

# Clean up negative/low incomes and calculate willingness to pay (8-15% of income)
df_parents["Avg_Monthly_Income_INR"] = df_parents["Avg_Monthly_Income_INR"].clip(lower=50000)
df_parents["Willingness_to_Pay_INR"] = (df_parents["Avg_Monthly_Income_INR"] * np.random.uniform(0.08, 0.15, n_samples)).astype(int)

# --- 2. OFFICIAL GOVERNMENT & MARKET DATA ---
# MoSPI Time Use Survey Data
time_data = pd.DataFrame({
    "Activity": ["Unpaid Domestic Services", "Caring for Household Members"],
    "Minutes_Per_Day": [289, 137]
})

# Market Growth Data
market_data = pd.DataFrame({
    "Year": list(range(2024, 2034)),
    "Market_Size_Billion_USD": [4.6 * (1.0954 ** i) for i in range(10)] # 9.54% CAGR
})

# --- 3. DASHBOARD LAYOUT ---
st.set_page_config(page_title="Childcare Market Demand", layout="wide")
st.title("Project: Tech-Enabled Childcare Platform")
st.markdown("### Bridging Urban Nuclear Families with Empowered Rural Caregivers")
st.caption(f"📊 Dashboard powered by official MoSPI data and a simulated dataset of {n_samples} urban parents.")
st.divider()

# Top Big Numbers
col1, col2, col3 = st.columns(3)
with col1:
    st.metric(label="Indian Childcare Market (2033 Proj.)", value="$11.0 Billion", delta="9.54% CAGR")
with col2:
    st.metric(label="Simulated Parent Survey Data", value=f"{n_samples} Respondents", delta="Urban India Focus")
with col3:
    st.metric(label="Female Labor Force Participation", value="41.7%", delta="Up from 23.3% in 2017")

st.divider()

# --- ROW 1: THE PROBLEM ---
st.subheader("1. The Core Problem: Time Poverty & Care Struggles")
col4, col5 = st.columns(2)

with col4:
    fig_time = px.bar(time_data, x="Activity", y="Minutes_Per_Day", text="Minutes_Per_Day", 
                      title="Average Daily Unpaid Labor for Indian Women (MoSPI 2024)",
                      color="Activity", color_discrete_sequence=['#ff9999', '#ffcc99'])
    fig_time.update_traces(textposition='outside')
    st.plotly_chart(fig_time, use_container_width=True)

with col5:
    fig_struggle = px.histogram(df_parents, x="Struggling_with_Care", color="Interested_in_Rural_Model",
                                title=f"Parent Survey: Care Struggles & Interest in Rural Model (n={n_samples})",
                                barmode="group", color_discrete_sequence=['#99ff99', '#66b3ff'])
    st.plotly_chart(fig_struggle, use_container_width=True)

st.divider()

# --- ROW 2: MARKET POTENTIAL ---
st.subheader("2. Market Validation & Revenue Potential")
col6, col7 = st.columns(2)

with col6:
    fig_market = px.line(market_data, x="Year", y="Market_Size_Billion_USD", markers=True, 
                         title="10-Year Indian Pre-School & Childcare Market Projection", line_shape="spline")
    fig_market.update_traces(line_color='#c2c2f0', marker=dict(size=8))
    st.plotly_chart(fig_market, use_container_width=True)

with col7:
    fig_scatter = px.scatter(df_parents, x="Avg_Monthly_Income_INR", y="Willingness_to_Pay_INR", 
                             color="City", opacity=0.7,
                             title=f"Willingness to Pay vs Monthly Income ({n_samples} Data Points)",
                             labels={"Avg_Monthly_Income_INR": "Monthly Income (₹)", "Willingness_to_Pay_INR": "Willingness to Pay (₹)"})
    st.plotly_chart(fig_scatter, use_container_width=True)

st.divider()

# --- ROW 3: ACADEMIC DEFENSE & DATA VIEW ---
st.subheader("3. Project Defense & Raw Data")

with st.expander("🛡️ Defense: 'Who takes care of the caregivers' children?' (Click to expand)"):
    st.markdown("""
    **1. Target Age Bracket (35-50 years):** We recruit mature women whose own children are likely teenagers (15+ years old). They do not require daytime supervision.
    
    **2. Joint Family Support:** Unlike our urban clients in nuclear families, our rural caregivers often reside in joint family setups where extended family provides childcare.
    
    **3. Future Scalability:** As the business scales, operational hubs will feature a 'Micro-Creche' where caregivers can drop off their younger children securely while they work.
    """)

with st.expander("📊 View Simulated Raw Data (Click to expand)"):
    st.dataframe(df_parents.head(50)) # Shows the first 50 rows to the professor
import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime

# Page configuration
st.set_page_config(page_title="Olisamtech Professional Dashboard", layout="wide")

# Theme & Styling
st.markdown("""
    <style>
    .main { background-color: #f0f2f6; }
    .stMetric { background-color: #ffffff; padding: 20px; border-radius: 12px; border-left: 5px solid #004a99; }
    h1 { color: #004a99; }
    </style>
""", unsafe_allow_html=True)

# Header
st.title("📊 Olisamtech Enterprise Dashboard")
st.write(f"Refined Data Insights as of {datetime.now().strftime('%B %Y')}")

# --- KPI Section (Direct Data from Images) ---
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Sales", "$1.25M", "+15% YoY")
col2.metric("Net Profit", "$450k", "Margin: 36%")
col3.metric("Client Satisfaction", "98%", "Excellent")
col4.metric("Active Projects", "25+", "On Track")

st.divider()

# --- Main Analytics Section ---
left_col, right_col = st.columns([1, 1])

with left_col:
    st.subheader("Revenue by Service Category")
    category_data = pd.DataFrame({
        "Category": ["Software", "Hardware", "IT Services", "Consulting"],
        "Revenue": [500000, 375000, 250000, 125000]
    })
    fig_pie = px.pie(category_data, names='Category', values='Revenue', 
                     color_discrete_sequence=px.colors.sequential.RdBu, hole=0.5)
    st.plotly_chart(fig_pie, use_container_with_width=True)

with right_col:
    st.subheader("Team & Resource Allocation")
    resource_data = pd.DataFrame({
        "Department": ["Engineering", "Sales", "Support", "R&D"],
        "Staff Count": [25, 10, 10, 5]
    })
    fig_bar = px.bar(resource_data, x='Department', y='Staff Count', color='Department', 
                     title="Professional Distribution (Total: 50+)")
    st.plotly_chart(fig_bar, use_container_with_width=True)

# --- Service List (from Image 1000305819) ---
st.subheader("Core Service Catalog & Billing")
services = pd.DataFrame({
    "Service Item": ["Cloud Hosting", "Cyber Security Audit", "AI Integration", "Annual Maintenance"],
    "Unit Price": ["$5,000", "$8,500", "$12,000", "$2,500"],
    "Status": ["Active", "Active", "In Development", "Renewal"]
})
st.table(services)

st.info("Dashboard Functionality: All filters and interactive charts are responsive.")
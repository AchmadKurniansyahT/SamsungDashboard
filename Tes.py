# samsung_dashboard.py
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import random

# Konfigurasi halaman
st.set_page_config(
    page_title="Samsung Community Dashboard",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS Custom untuk warna salmon soft
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #FA8072;
        font-weight: bold;
        margin-bottom: 2rem;
    }
    .sub-header {
        font-size: 1.8rem;
        color: #FA8072;
        margin-bottom: 1rem;
    }
    .metric-card {
        background-color: #FFF5F5;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #FA8072;
        margin-bottom: 1rem;
    }
    .kpi-value {
        font-size: 2rem;
        font-weight: bold;
        color: #FA8072;
    }
    .kpi-label {
        font-size: 1rem;
        color: #666;
    }
    .section-divider {
        border-top: 2px solid #FA8072;
        margin: 2rem 0;
        opacity: 0.3;
    }
    .sidebar-button {
        background-color: #FFF5F5;
        border: 1px solid #FA8072;
        color: #FA8072;
        padding: 0.5rem;
        border-radius: 5px;
        margin: 0.2rem 0;
        width: 100%;
        text-align: left;
    }
    .sidebar-button:hover {
        background-color: #FA8072;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

# Data fiktif untuk dashboard
def generate_sample_data():
    # Data untuk Channel Distribution
    channels = ['Facebook', 'X', 'Instagram', 'Youtube', 'TikTok', 'LinkedIn']
    channel_dist = [25, 20, 30, 10, 10, 5]
    
    # Data untuk Queries vs Complaint
    query_complaint = {'Queries': 65, 'Complaints': 35}
    
    # Data untuk Potential Audience
    potential_data = {
        'Promo': {'count': 1245, 'percentage': 12.3},
        'Pricing': {'count': 876, 'percentage': 8.7},
        'Trade In': {'count': 543, 'percentage': 5.4}
    }
    
    # Data untuk Sensitive Audience
    sensitive_data = {
        'Complaint': {'count': 234, 'percentage': 2.3},
        'Service Request': {'count': 167, 'percentage': 1.7},
        'Product Feedback': {'count': 189, 'percentage': 1.9},
        'Need Follow Up': {'count': 145, 'percentage': 1.4}
    }
    
    # Data untuk Specific Product Audience
    product_data = {
        'IM Product': {'count': 1567, 'percentage': 15.7},
        'DA Product': {'count': 1345, 'percentage': 13.5},
        'CTV Product': {'count': 987, 'percentage': 9.9},
        'IT Product': {'count': 765, 'percentage': 7.7}
    }
    
    # Data untuk Community Builders
    community_data = {
        'Loyal Advocates': {'count': 456, 'percentage': 4.6},
        'Warm Leads': {'count': 789, 'percentage': 7.9},
        'Frequent Complainers': {'count': 123, 'percentage': 1.2},
        'Black Buzzers': {'count': 45, 'percentage': 0.5},
        'Prize Hunters': {'count': 234, 'percentage': 2.3}
    }
    
    return {
        'channels': channels,
        'channel_dist': channel_dist,
        'query_complaint': query_complaint,
        'potential_data': potential_data,
        'sensitive_data': sensitive_data,
        'product_data': product_data,
        'community_data': community_data
    }

# Function untuk membuat KPI card
def create_kpi_card(title, value, percentage=None):
    with st.container():
        st.markdown(f"""
        <div class="metric-card">
            <div class="kpi-label">{title}</div>
            <div class="kpi-value">{value:,}</div>
            {f'<div style="color: #FA8072; font-size: 0.9rem;">{percentage}% of total</div>' if percentage else ''}
        </div>
        """, unsafe_allow_html=True)

# Sidebar Navigation
with st.sidebar:
    st.markdown("<div class='main-header'>📊 Dashboard</div>", unsafe_allow_html=True)
    
    # Homepage Button
    if st.button("🏠 Homepage", use_container_width=True, key="home_btn"):
        st.session_state.current_page = "homepage"
        st.rerun()
    
    st.markdown("---")
    
    # The Audience Section
    st.markdown("**The Audience**")
    if st.button("👥 Audience Insight", use_container_width=True, key="audience_insight_btn"):
        st.session_state.current_page = "audience_insight"
        st.rerun()
    if st.button("🤝 Community Builders", use_container_width=True, key="community_builders_btn"):
        st.session_state.current_page = "community_builders"
        st.rerun()
    
    st.markdown("---")
    
    # The Message Section
    st.markdown("**The Message**")
    st.button("📨 Sub Menu 1", use_container_width=True, disabled=True)
    st.button("📬 Sub Menu 2", use_container_width=True, disabled=True)

# Initialize session state
if 'current_page' not in st.session_state:
    st.session_state.current_page = "homepage"

# Generate sample data
data = generate_sample_data()

# HOMEPAGE
if st.session_state.current_page == "homepage":
    st.markdown("<div class='main-header'>Samsung Community Dashboard</div>", unsafe_allow_html=True)
    
    tab1, tab2 = st.tabs(["🏠 The Audience", "💬 The Message"])
    
    with tab1:
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("<div class='sub-header'>Audience Overview</div>", unsafe_allow_html=True)
            
            # KPI Cards
            create_kpi_card("Unique Audience", 15678)
            create_kpi_card("Total Interaction", 45623)
            create_kpi_card("Existing Customer", 3245)
            
        with col2:
            # Channel Distribution Chart
            st.markdown("<div class='sub-header'>Channel Distribution</div>", unsafe_allow_html=True)
            fig_channel = px.pie(
                values=data['channel_dist'],
                names=data['channels'],
                color_discrete_sequence=['#FA8072', '#FFA07A', '#FFB6C1', '#FFDAB9', '#FFE4E1', '#FFF0F5']
            )
            fig_channel.update_traces(textposition='inside', textinfo='percent+label')
            st.plotly_chart(fig_channel, use_container_width=True)
    
    with tab2:
        st.info("The Message section is under development")
        st.write("Content for The Message will be added here in future updates.")

# AUDIENCE INSIGHT PAGE
elif st.session_state.current_page == "audience_insight":
    st.markdown("<div class='main-header'>Audience Insight</div>", unsafe_allow_html=True)
    
    # Filter Section
    col1, col2, col3 = st.columns(3)
    with col1:
        sentiment_filter = st.selectbox("User Sentiment", ["All", "Positive", "Negative", "Neutral"])
    with col2:
        category_filter = st.selectbox("Product Category", ["All", "IM", "DA", "CTV", "General", "IT"])
    with col3:
        date_filter = st.selectbox("Date Range", ["Last 7 Days", "Last Month", "Last 3 Months", "Custom"])
    
    st.markdown("<div class='section-divider'></div>", unsafe_allow_html=True)
    
    # Audience Overview Section
    st.markdown("<div class='sub-header'>Audience Overview</div>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        create_kpi_card("Unique Audience", 15678)
    with col2:
        create_kpi_card("Total Interaction", 45623)
    with col3:
        create_kpi_card("Existing Customer", 3245)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Channel Distribution
        st.markdown("**Channel Distribution**")
        fig_bar = px.bar(
            x=data['channels'],
            y=data['channel_dist'],
            color=data['channels'],
            color_discrete_sequence=['#FA8072', '#FFA07A', '#FFB6C1', '#FFDAB9', '#FFE4E1', '#FFF0F5']
        )
        fig_bar.update_layout(showlegend=False, xaxis_title="Channel", yaxis_title="Percentage")
        st.plotly_chart(fig_bar, use_container_width=True)
    
    with col2:
        # Queries vs Complaint
        st.markdown("**Queries vs Complaint**")
        fig_pie = px.pie(
            values=list(data['query_complaint'].values()),
            names=list(data['query_complaint'].keys()),
            color_discrete_sequence=['#FA8072', '#FFA07A']
        )
        st.plotly_chart(fig_pie, use_container_width=True)
    
    st.markdown("<div class='section-divider'></div>", unsafe_allow_html=True)
    
    # The Potential Audience Section
    st.markdown("<div class='sub-header'>The Potential Audience</div>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        create_kpi_card("Promo", data['potential_data']['Promo']['count'], data['potential_data']['Promo']['percentage'])
    with col2:
        create_kpi_card("Pricing", data['potential_data']['Pricing']['count'], data['potential_data']['Pricing']['percentage'])
    with col3:
        create_kpi_card("Trade In", data['potential_data']['Trade In']['count'], data['potential_data']['Trade In']['percentage'])
    
    st.markdown("<div class='section-divider'></div>", unsafe_allow_html=True)
    
    # Sensitive Audience Section
    st.markdown("<div class='sub-header'>Sensitive Audience</div>", unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        create_kpi_card("Complaint", data['sensitive_data']['Complaint']['count'], data['sensitive_data']['Complaint']['percentage'])
    with col2:
        create_kpi_card("Service Request", data['sensitive_data']['Service Request']['count'], data['sensitive_data']['Service Request']['percentage'])
    with col3:
        create_kpi_card("Product Feedback", data['sensitive_data']['Product Feedback']['count'], data['sensitive_data']['Product Feedback']['percentage'])
    with col4:
        create_kpi_card("Need Follow Up", data['sensitive_data']['Need Follow Up']['count'], data['sensitive_data']['Need Follow Up']['percentage'])
    
    st.markdown("<div class='section-divider'></div>", unsafe_allow_html=True)
    
    # Specific Product Audience Section
    st.markdown("<div class='sub-header'>Specific Product Audience</div>", unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        create_kpi_card("IM Product", data['product_data']['IM Product']['count'], data['product_data']['IM Product']['percentage'])
    with col2:
        create_kpi_card("DA Product", data['product_data']['DA Product']['count'], data['product_data']['DA Product']['percentage'])
    with col3:
        create_kpi_card("CTV Product", data['product_data']['CTV Product']['count'], data['product_data']['CTV Product']['percentage'])
    with col4:
        create_kpi_card("IT Product", data['product_data']['IT Product']['count'], data['product_data']['IT Product']['percentage'])

# COMMUNITY BUILDERS PAGE
elif st.session_state.current_page == "community_builders":
    st.markdown("<div class='main-header'>Community Builders</div>", unsafe_allow_html=True)
    
    # Potential Community Builders Section
    st.markdown("<div class='sub-header'>Potential Community Builders</div>", unsafe_allow_html=True)
    
    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        create_kpi_card("Loyal Advocates", data['community_data']['Loyal Advocates']['count'], data['community_data']['Loyal Advocates']['percentage'])
    with col2:
        create_kpi_card("Warm Leads", data['community_data']['Warm Leads']['count'], data['community_data']['Warm Leads']['percentage'])
    with col3:
        create_kpi_card("Frequent Complainers", data['community_data']['Frequent Complainers']['count'], data['community_data']['Frequent Complainers']['percentage'])
    with col4:
        create_kpi_card("Black Buzzers", data['community_data']['Black Buzzers']['count'], data['community_data']['Black Buzzers']['percentage'])
    with col5:
        create_kpi_card("Prize Hunters", data['community_data']['Prize Hunters']['count'], data['community_data']['Prize Hunters']['percentage'])
    
    st.markdown("<div class='section-divider'></div>", unsafe_allow_html=True)
    
    # Audience Segments Visualization
    st.markdown("<div class='sub-header'>Audience Segments Distribution</div>", unsafe_allow_html=True)
    
    # Bar chart untuk Audience Segments
    segments = list(data['community_data'].keys())
    counts = [data['community_data'][segment]['count'] for segment in segments]
    
    fig_segments = px.bar(
        x=segments,
        y=counts,
        color=segments,
        color_discrete_sequence=['#FA8072', '#FFA07A', '#FFB6C1', '#FFDAB9', '#FFE4E1']
    )
    fig_segments.update_layout(
        xaxis_title="Audience Segment",
        yaxis_title="Count",
        showlegend=False
    )
    st.plotly_chart(fig_segments, use_container_width=True)
    
    # Additional metrics
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**Segment Insights**")
        st.metric("Total Segmented Audience", "2,647")
        st.metric("Growth Rate", "+12%", "vs last month")
    
    with col2:
        st.markdown("**Engagement Metrics**")
        st.metric("Average Engagement Score", "7.8/10")
        st.metric("Conversion Potential", "23%")

# Footer
st.markdown("---")
st.markdown("<div style='text-align: center; color: #FA8072;'>Samsung Community Dashboard © 2024</div>", unsafe_allow_html=True)
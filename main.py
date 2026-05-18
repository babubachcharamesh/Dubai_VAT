import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from datetime import datetime, timedelta
import json

# Set page configuration
st.set_page_config(
    page_title="Dubai VAT Explorer 2026",
    page_icon="💎",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for stunning design
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700;800&display=swap');

    * { font-family: 'Inter', sans-serif; }

    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 20px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 20px 40px rgba(102, 126, 234, 0.3);
    }

    .main-header h1, .main-header p { color: white !important; }

    .card {
        background: linear-gradient(145deg, #ffffff 0%, #f8f9fa 100%);
        border-radius: 16px;
        padding: 1.5rem;
        box-shadow: 0 4px 15px rgba(0,0,0,0.08);
        border: 1px solid rgba(200,200,200,0.5);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        margin-bottom: 1rem;
        color: #1a1a2e !important;
    }

    .card:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 30px rgba(0,0,0,0.15);
    }

    .card *, .card p, .card li, .card span, .card td,
    .card h1, .card h2, .card h3, .card h4, .card h5, .card h6,
    .card strong, .card em, .card ol, .card ul {
        color: #1a1a2e !important;
    }

    /* Override for cards with dark gradient backgrounds — keep their text white */
    .card[style*="linear-gradient(145deg, #667eea"],
    .card[style*="linear-gradient(135deg, #667eea"],
    .card[style*="linear-gradient(135deg, #43e97b"] {
        color: white !important;
    }
    .card[style*="linear-gradient(145deg, #667eea"] *,
    .card[style*="linear-gradient(135deg, #667eea"] *,
    .card[style*="linear-gradient(135deg, #43e97b"] * {
        color: white !important;
    }

    .metric-card {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        color: white;
        border-radius: 16px;
        padding: 1.5rem;
        text-align: center;
        box-shadow: 0 8px 20px rgba(240, 147, 251, 0.3);
    }

    .metric-card.blue {
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        box-shadow: 0 8px 20px rgba(79, 172, 254, 0.3);
    }

    .metric-card.green {
        background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%);
        box-shadow: 0 8px 20px rgba(67, 233, 123, 0.3);
    }

    .metric-card.gold {
        background: linear-gradient(135deg, #fa709a 0%, #fee140 100%);
        box-shadow: 0 8px 20px rgba(250, 112, 154, 0.3);
    }

    .metric-card *, .metric-card p, .metric-card h3 {
        color: white !important;
    }

    .section-title {
        font-size: 2rem;
        font-weight: 800;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 1rem;
        padding-bottom: 0.5rem;
    }

    .timeline-item {
        border-left: 3px solid #667eea;
        padding-left: 1.5rem;
        margin-bottom: 1.5rem;
        position: relative;
        color: #1a1a2e !important;
    }

    .timeline-item *, .timeline-item span, .timeline-item p, .timeline-item strong {
        color: #1a1a2e !important;
    }

    .timeline-item::before {
        content: '';
        position: absolute;
        left: -8px;
        top: 0;
        width: 14px;
        height: 14px;
        border-radius: 50%;
        background: #667eea;
        border: 3px solid white;
        box-shadow: 0 0 0 3px #667eea;
    }

    .highlight-box {
        background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%);
        border-radius: 12px;
        padding: 1.5rem;
        border-left: 5px solid #f5576c;
        margin: 1rem 0;
        color: #1a1a2e !important;
    }

    .highlight-box *, .highlight-box p, .highlight-box li,
    .highlight-box h4, .highlight-box strong, .highlight-box h3 {
        color: #1a1a2e !important;
    }

    .info-box {
        background: linear-gradient(135deg, #e0c3fc 0%, #8ec5fc 100%);
        border-radius: 12px;
        padding: 1.5rem;
        border-left: 5px solid #667eea;
        margin: 1rem 0;
        color: #1a1a2e !important;
    }

    .info-box *, .info-box p, .info-box li,
    .info-box h4, .info-box strong, .info-box h3 {
        color: #1a1a2e !important;
    }

    .warning-box {
        background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%);
        border-radius: 12px;
        padding: 1.5rem;
        border-left: 5px solid #f5576c;
        margin: 1rem 0;
        color: #1a1a2e !important;
    }

    .warning-box *, .warning-box p, .warning-box li,
    .warning-box h4, .warning-box strong, .warning-box h3 {
        color: #1a1a2e !important;
    }

    .success-box {
        background: linear-gradient(135deg, #d4fc79 0%, #96e6a1 100%);
        border-radius: 12px;
        padding: 1.5rem;
        border-left: 5px solid #43e97b;
        margin: 1rem 0;
        color: #1a1a2e !important;
    }

    .success-box *, .success-box p, .success-box li,
    .success-box h4, .success-box strong, .success-box h3 {
        color: #1a1a2e !important;
    }

    .comparison-table {
        width: 100%;
        border-collapse: collapse;
        margin: 1rem 0;
    }

    .comparison-table th {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white !important;
        padding: 1rem;
        text-align: left;
        font-weight: 600;
    }

    .comparison-table td {
        padding: 1rem;
        border-bottom: 1px solid #e0e0e0;
        color: #1a1a2e !important;
    }

    .comparison-table tr:nth-child(even) {
        background: #f8f9fa;
    }

    .comparison-table tr:hover {
        background: linear-gradient(135deg, #e0c3fc 0%, #8ec5fc 100%);
        transition: background 0.3s ease;
    }

    .comparison-table tr:hover td {
        color: #1a1a2e !important;
    }

    .badge {
        display: inline-block;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
        margin: 0.25rem;
    }

    .badge-standard { background: #ff6b6b; color: white !important; }
    .badge-zero { background: #4ecdc4; color: white !important; }
    .badge-exempt { background: #95a5a6; color: white !important; }
    .badge-new { background: #f39c12; color: white !important; }

    .animated-counter {
        font-size: 3rem;
        font-weight: 800;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }

    .footer {
        text-align: center;
        padding: 2rem;
        margin-top: 3rem;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 20px;
    }

    .footer *, .footer p, .footer span, .footer h4 {
        color: white !important;
    }

    .step-card {
        background: white;
        border-radius: 16px;
        padding: 1.5rem;
        margin: 1rem 0;
        border: 2px solid #e0e0e0;
        position: relative;
        overflow: hidden;
        color: #1a1a2e !important;
    }

    .step-card *, .step-card p, .step-card li,
    .step-card h4, .step-card strong {
        color: #1a1a2e !important;
    }

    .step-card::before {
        content: attr(data-step);
        position: absolute;
        top: -10px;
        right: -10px;
        width: 60px;
        height: 60px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.5rem;
        font-weight: 800;
    }

    .stButton>button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 0.75rem 2rem;
        font-weight: 600;
        transition: all 0.3s ease;
    }

    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 20px rgba(102, 126, 234, 0.4);
    }

    .stTextInput>div>div>input, .stNumberInput>div>div>input {
        border-radius: 12px;
        border: 2px solid #e0e0e0;
        padding: 0.75rem;
    }

    .stSelectbox>div>div>div {
        border-radius: 12px;
        border: 2px solid #e0e0e0;
    }

    .floating-nav {
        position: fixed;
        bottom: 30px;
        right: 30px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 15px 20px;
        border-radius: 50px;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
        z-index: 9999;
        font-weight: 600;
        cursor: pointer;
        transition: transform 0.3s ease;
    }
    .floating-nav:hover {
        transform: scale(1.05);
    }
</style>
""", unsafe_allow_html=True)

# Header Section
st.markdown("""
<div class="main-header">
    <h1 style="font-size: 3.5rem; margin-bottom: 0.5rem; font-weight: 800;">💎 Dubai VAT Explorer 2026</h1>
    <p style="font-size: 1.3rem; opacity: 0.9;">Comprehensive Guide to UAE Value Added Tax System</p>
    <p style="font-size: 1rem; opacity: 0.8;">From Inception to Current State • Federal Decree-Law No. 8 of 2017</p>
</div>
""", unsafe_allow_html=True)

# Quick Stats Row
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""
    <div class="metric-card">
        <h3 style="font-size: 0.9rem; opacity: 0.9;">Standard VAT Rate</h3>
        <div class="animated-counter">5%</div>
        <p style="font-size: 0.85rem; opacity: 0.9;">Since January 2018</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="metric-card blue">
        <h3 style="font-size: 0.9rem; opacity: 0.9;">Mandatory Threshold</h3>
        <div class="animated-counter">375K</div>
        <p style="font-size: 0.85rem; opacity: 0.9;">AED Annual Turnover</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="metric-card green">
        <h3 style="font-size: 0.9rem; opacity: 0.9;">Voluntary Threshold</h3>
        <div class="animated-counter">187.5K</div>
        <p style="font-size: 0.85rem; opacity: 0.9;">AED Annual Turnover</p>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div class="metric-card gold">
        <h3 style="font-size: 0.9rem; opacity: 0.9;">Late Payment Penalty</h3>
        <div class="animated-counter">14%</div>
        <p style="font-size: 0.85rem; opacity: 0.9;">Per Annum (Uncapped)</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Main Navigation Tabs
tabs = st.tabs([
    "📜 History & Evolution", 
    "⚖️ Legal Framework", 
    "📊 VAT Categories", 
    "🧮 Calculator & Tools",
    "✈️ Tourist Refund",
    "📋 Compliance",
    "🔮 Future Outlook",
    "📚 Resources"
])

# ============================================
# TAB 1: HISTORY & EVOLUTION
# ============================================
with tabs[0]:
    st.markdown('<div class="section-title">📜 History & Evolution of VAT in Dubai</div>', unsafe_allow_html=True)

    col_left, col_right = st.columns([3, 2])

    with col_left:
        st.markdown("""
        <div class="card">
            <h3 style="color: #667eea; margin-bottom: 1rem;">🌍 The Pre-VAT Era (Before 2018)</h3>
            <p>Before 2018, the UAE—and Dubai specifically—operated as a virtually tax-free jurisdiction for broad-based consumption. The economy relied heavily on:</p>
            <ul>
                <li><strong>Hydrocarbon revenues</strong> (oil & gas exports)</li>
                <li><strong>Trade & logistics</strong> (Jebel Ali Port, Dubai Airport)</li>
                <li><strong>Real estate & tourism</strong> (Burj Khalifa, Palm Jumeirah)</li>
                <li><strong>Financial services</strong> (DIFC, Dubai International Financial Centre)</li>
            </ul>
            <p>The absence of VAT was a key competitive advantage in attracting multinational corporations, tourists, and foreign investment.</p>
        </div>

        <div class="card">
            <h3 style="color: #667eea; margin-bottom: 1rem;">🤝 GCC Coordination & IMF Influence</h3>
            <p>The decision to implement VAT emerged from coordinated Gulf Cooperation Council (GCC) discussions with the <strong>International Monetary Fund (IMF)</strong>. Key objectives included:</p>
            <ul>
                <li>Reducing oil dependency and building sustainable fiscal reserves</li>
                <li>Funding infrastructure development and public services</li>
                <li>Aligning with global tax standards and best practices</li>
                <li>Creating a unified GCC VAT framework for cross-border trade</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with col_right:
        st.markdown("""
        <div class="card" style="background: linear-gradient(145deg, #667eea 0%, #764ba2 100%); color: white;">
            <h3 style="color: white; text-align: center;">⏱️ Key Milestones</h3>
        </div>
        """, unsafe_allow_html=True)

        timeline_data = [
            ("August 2017", "Sheikh Hamdan Bin Rashid Al Maktoum announces 5% VAT implementation across GCC states, with UAE launching from January 2018"),
            ("January 1, 2018", "VAT officially introduced across UAE at 5% under Federal Decree-Law No. 8 of 2017. Ministry of Finance states goal: strengthen federal budget and reduce oil dependency"),
            ("Q4 2018", "Tourist VAT Refund Scheme launched, allowing non-resident tourists to reclaim 5% VAT on eligible purchases"),
            ("2019-2020", "FTA enhances audit capabilities. First wave of penalties issued for non-compliance. COVID-19 pandemic prompts temporary relief measures"),
            ("2021-2023", "Digital transformation acceleration. Enhanced e-services portal. Introduction of voluntary disclosure framework"),
            ("2024", "Cabinet Decision No. 100 introduces significant regulatory updates affecting compliance procedures"),
            ("January 1, 2025", "Federal Decree-Law No. 16 introduces major amendments including removal of self-invoicing for RCM imports"),
            ("January 1, 2026", "Five-year limitation for excess input VAT refunds takes effect. E-invoicing legal framework established"),
            ("July 2026", "E-invoicing pilot phase begins"),
            ("2027", "Full mandatory e-invoicing rollout across all VAT-registered businesses")
        ]

        for date, event in timeline_data:
            st.markdown(f"""
<div style="
background: #ffffff;
border-left: 3px solid #667eea;
border-radius: 0 12px 12px 0;
padding: 0.75rem 1rem;
margin-bottom: 0.75rem;
box-shadow: 0 2px 8px rgba(0,0,0,0.08);
">
<strong style="color: #667eea; font-size: 1rem;">{date}</strong><br>
<span style="font-size: 0.88rem; color: #333333; line-height: 1.5;">{event}</span>
</div>
""", unsafe_allow_html=True)

    # Economic Impact Section
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-title">📈 Economic Impact & Revenue Generation</div>', unsafe_allow_html=True)

    col_impact1, col_impact2 = st.columns(2)

    with col_impact1:
        years = ['2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025 (Est.)']
        revenue = [12.5, 26.8, 24.1, 28.3, 31.5, 34.2, 36.8, 39.5]

        fig = go.Figure()
        fig.add_trace(go.Bar(
            x=years,
            y=revenue,
            marker_color=['#667eea', '#764ba2', '#f093fb', '#f5576c', '#4facfe', '#43e97b', '#fa709a', '#fee140'],
            text=[f'{r}B' for r in revenue],
            textposition='auto',
            textfont=dict(size=14, color='white', family='Inter')
        ))
        fig.update_layout(
            title=dict(text='UAE VAT Revenue Collection (Billion AED)', font=dict(size=20, family='Inter')),
            xaxis_title='Year',
            yaxis_title='Revenue (Billion AED)',
            template='plotly_white',
            height=400,
            showlegend=False
        )
        st.plotly_chart(fig, use_container_width=True)

    with col_impact2:
        st.markdown("""
        <div class="card">
            <h3 style="color: #667eea;">💡 Key Economic Insights</h3>
            <ul style="line-height: 2;">
                <li><strong>First Year (2018):</strong> Generated ~AED 12.5 billion despite partial-year implementation</li>
                <li><strong>COVID-19 Impact (2020):</strong> Slight dip to AED 24.1B due to reduced consumption</li>
                <li><strong>Recovery (2021-2022):</strong> Strong rebound driven by Expo 2020 Dubai and tourism recovery</li>
                <li><strong>Current Trajectory:</strong> Projected to reach ~AED 40B by end of 2025</li>
                <li><strong>GDP Contribution:</strong> VAT now contributes approximately 1.8-2.1% of UAE GDP</li>
                <li><strong>Sector Distribution:</strong> Retail (32%), Real Estate (24%), Hospitality (18%), Others (26%)</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    # GCC Comparison
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-title">🌐 GCC VAT Implementation Comparison</div>', unsafe_allow_html=True)

    gcc_data = {
        'Country': ['UAE', 'Saudi Arabia', 'Bahrain', 'Oman', 'Kuwait', 'Qatar'],
        'Implementation Date': ['Jan 1, 2018', 'Jan 1, 2018', 'Jan 1, 2019', 'Apr 16, 2021', 'Not yet', 'Not yet'],
        'Standard Rate': ['5%', '15%', '10%', '5%', 'N/A', 'N/A'],
        'Current Status': ['Active', 'Active (increased to 15% in 2020)', 'Active', 'Active', 'Planned', 'Planned'],
        'Revenue (2024 Est.)': ['AED 36.8B', 'SAR 120B', 'BHD 220M', 'OMR 180M', 'N/A', 'N/A']
    }

    df_gcc = pd.DataFrame(gcc_data)
    st.table(df_gcc.style.set_properties(**{
        'background-color': '#f8f9fa',
        'color': '#333',
        'border-color': '#dee2e6',
        'font-size': '14px'
    }).set_table_styles([
        {'selector': 'th', 'props': [('background-color', '#667eea'), ('color', 'white'), ('font-weight', '600')]}
    ]))

# ============================================
# TAB 2: LEGAL FRAMEWORK
# ============================================
with tabs[1]:
    st.markdown('<div class="section-title">⚖️ Legal Framework & Legislative Architecture</div>', unsafe_allow_html=True)

    col_legal1, col_legal2 = st.columns([2, 1])

    with col_legal1:
        st.markdown("""
        <div class="card">
            <h3 style="color: #667eea;">📋 Primary Legislation</h3>
            <p>The UAE VAT system is governed by a hierarchical legal structure:</p>
            <ol>
                <li><strong>Federal Decree-Law No. 8 of 2017</strong> — The foundational VAT law establishing the framework, definitions, and core principles</li>
                <li><strong>Cabinet Decisions</strong> — Executive regulations detailing procedural requirements, rates, and exemptions</li>
                <li><strong>FTA Public Clarifications</strong> — Official interpretations and guidance on complex scenarios</li>
                <li><strong>FTA Guides & Manuals</strong> — Practical compliance guidance for taxpayers</li>
            </ol>
        </div>

        <div class="card">
            <h3 style="color: #667eea;">🏛️ Federal Tax Authority (FTA)</h3>
            <p>The FTA, established under Federal Law No. 13 of 2016, serves as the sole regulatory and enforcement body for:</p>
            <ul>
                <li>VAT registration and deregistration</li>
                <li>Return processing and refund approvals</li>
                <li>Audit and compliance enforcement</li>
                <li>Taxpayer education and guidance</li>
                <li>Dispute resolution and penalties</li>
            </ul>
            <p><strong>Key Contact:</strong> Website: www.tax.gov.ae | Email: info@tax.gov.ae | Phone: 600-599-994</p>
        </div>
        """, unsafe_allow_html=True)

    with col_legal2:
        st.markdown("""
        <div class="card" style="background: linear-gradient(145deg, #ffecd2 0%, #fcb69f 100%);">
            <h3 style="color: #d35400;">⚠️ Critical Legal Updates</h3>
            <div style="margin-top: 1rem;">
                <span class="badge badge-new">NEW 2026</span>
                <p style="margin-top: 0.5rem;"><strong>Self-Invoicing Removal:</strong> No longer required for RCM imports</p>
            </div>
            <div style="margin-top: 1rem;">
                <span class="badge badge-new">NEW 2026</span>
                <p style="margin-top: 0.5rem;"><strong>5-Year Limitation:</strong> Excess input VAT refunds now time-barred after 5 years</p>
            </div>
            <div style="margin-top: 1rem;">
                <span class="badge badge-new">2027</span>
                <p style="margin-top: 0.5rem;"><strong>E-Invoicing:</strong> Mandatory digital invoicing rollout</p>
            </div>
        </div>

        <div class="card">
            <h3 style="color: #667eea;">📅 Amendment Timeline</h3>
            <div style="max-height: 300px; overflow-y: auto;">
                <p><strong>2017:</strong> Federal Decree-Law No. 8 enacted</p>
                <p><strong>2018:</strong> Executive Regulations issued</p>
                <p><strong>2019:</strong> First amendments to clarify RCM</p>
                <p><strong>2020:</strong> COVID-19 relief measures</p>
                <p><strong>2021:</strong> Updated penalty framework</p>
                <p><strong>2022:</strong> Enhanced digital services</p>
                <p><strong>2023:</strong> Voluntary disclosure updates</p>
                <p><strong>2024:</strong> Cabinet Decision No. 100</p>
                <p><strong>2025:</strong> Federal Decree-Law No. 16</p>
                <p><strong>2026:</strong> E-invoicing framework</p>
            </div>
        </div>
        """, unsafe_allow_html=True)

    # Detailed Amendment Analysis
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-title">🔍 Detailed Analysis: Federal Decree-Law No. 16 of 2025</div>', unsafe_allow_html=True)

    amendment_cols = st.columns(2)

    with amendment_cols[0]:
        st.markdown("""
        <div class="card">
            <h3 style="color: #e74c3c;">🚫 Self-Invoicing Removal</h3>
            <div class="info-box">
                <p><strong>Previous Rule:</strong> Taxpayers importing concerned goods/services under Reverse Charge Mechanism (RCM) had to issue tax invoices to themselves.</p>
            </div>
            <div class="success-box">
                <p><strong>New Rule (Effective Jan 1, 2026):</strong> Self-invoicing obligation removed for RCM imports. Taxpayers no longer need to issue tax invoices to themselves for concerned goods/services imported for business purposes.</p>
            </div>
            <p><strong>Impact:</strong> Reduces administrative burden, eliminates duplicate documentation, streamlines import processes.</p>
        </div>
        """, unsafe_allow_html=True)

    with amendment_cols[1]:
        st.markdown("""
        <div class="card">
            <h3 style="color: #e74c3c;">⏰ Five-Year Limitation Period</h3>
            <div class="info-box">
                <p><strong>Previous Rule:</strong> No explicit time limit for claiming excess input VAT refunds or offsetting against future liabilities.</p>
            </div>
            <div class="success-box">
                <p><strong>New Rule (Effective Jan 1, 2026):</strong> Five-year time limitation introduced for excess input VAT refunds or offsetting. One-year transitional period until Jan 1, 2027 for balances where limitation had expired or would expire.</p>
            </div>
            <p><strong>Impact:</strong> Encourages timely refund claims, improves cash flow management, reduces FTA backlog.</p>
        </div>
        """, unsafe_allow_html=True)

    # E-Invoicing Section
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-title">📡 E-Invoicing Framework (2026-2027)</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="card">
        <p>The UAE formally established its e-invoicing legal framework in <strong>2025</strong>, positioning itself alongside global leaders like Saudi Arabia (ZATCA) and Italy. The phased implementation ensures smooth transition:</p>
    </div>
    """, unsafe_allow_html=True)

    e_inv_cols = st.columns(3)

    with e_inv_cols[0]:
        st.markdown("""
<div class="step-card" data-step="1">
<h4 style="color: #667eea;">📝 Phase 1: Legal Foundation</h4>
<p><strong>2025</strong></p>
<ul>
<li>Legal framework established</li>
<li>Technical specifications released</li>
<li>API standards published</li>
<li>Business readiness assessment</li>
</ul>
</div>
""", unsafe_allow_html=True)

    with e_inv_cols[1]:
        st.markdown("""
<div class="step-card" data-step="2">
<h4 style="color: #667eea;">🧪 Phase 2: Pilot Program</h4>
<p><strong>July 2026</strong></p>
<ul>
<li>Selected large taxpayers</li>
<li>Real-time reporting testing</li>
<li>System integration validation</li>
<li>Feedback & refinement</li>
</ul>
</div>
""", unsafe_allow_html=True)

    with e_inv_cols[2]:
        st.markdown("""
<div class="step-card" data-step="3">
<h4 style="color: #667eea;">🚀 Phase 3: Mandatory Rollout</h4>
<p><strong>2027</strong></p>
<ul>
<li>All VAT-registered businesses</li>
<li>Real-time FTA integration</li>
<li>XML/UBL format mandatory</li>
<li>Full compliance enforcement</li>
</ul>
</div>
""", unsafe_allow_html=True)

# ============================================
# TAB 3: VAT CATEGORIES
# ============================================
with tabs[2]:
    st.markdown('<div class="section-title">📊 VAT Treatment Categories & Classifications</div>', unsafe_allow_html=True)

    category = st.selectbox(
        "Select VAT Category to Explore:",
        ["Standard-Rated (5%)", "Zero-Rated (0%)", "Exempt", "Out of Scope"],
        key="vat_category_select"
    )

    if category == "Standard-Rated (5%)":
        st.markdown("""
        <div class="card" style="border-left: 5px solid #ff6b6b;">
            <h2 style="color: #ff6b6b;">🔴 Standard-Rated Supplies (5%)</h2>
            <p>Most commercial transactions in Dubai fall under this category. The 5% VAT is charged on the supply and import of goods and services, with full input tax recovery rights.</p>
        </div>
        """, unsafe_allow_html=True)

        col_std1, col_std2 = st.columns(2)

        with col_std1:
            st.markdown("""
            <div class="card">
                <h4 style="color: #ff6b6b;">🏢 Business Services</h4>
                <ul>
                    <li>Professional consulting & advisory</li>
                    <li>Legal & accounting services</li>
                    <li>Marketing & advertising</li>
                    <li>IT & technology services</li>
                    <li>Management consulting</li>
                    <li>Engineering & architectural</li>
                </ul>
            </div>

            <div class="card">
                <h4 style="color: #ff6b6b;">🛍️ Retail & Consumer Goods</h4>
                <ul>
                    <li>Electronics & appliances</li>
                    <li>Clothing & fashion</li>
                    <li>Furniture & home decor</li>
                    <li>Automotive (non-commercial)</li>
                    <li>Jewelry (non-investment)</li>
                    <li>Sporting goods</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)

        with col_std2:
            st.markdown("""
            <div class="card">
                <h4 style="color: #ff6b6b;">🏨 Hospitality & Entertainment</h4>
                <ul>
                    <li>Hotel accommodation</li>
                    <li>Restaurant & cafe services</li>
                    <li>Event management</li>
                    <li>Entertainment venues</li>
                    <li>Tour operator services</li>
                    <li>Spa & wellness (non-medical)</li>
                </ul>
            </div>

            <div class="card">
                <h4 style="color: #ff6b6b;">🏗️ Construction & Real Estate</h4>
                <ul>
                    <li>Commercial property sales</li>
                    <li>Construction services</li>
                    <li>Property management (commercial)</li>
                    <li>Interior design services</li>
                    <li>Maintenance & repair</li>
                    <li>Real estate brokerage</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("""
        <div class="highlight-box">
            <h4>💡 Calculation Example</h4>
            <p>A Dubai restaurant bills a customer <strong>AED 1,000</strong> for a business lunch:</p>
            <ul>
                <li>Net Amount: AED 1,000</li>
                <li>VAT @ 5%: AED 50</li>
                <li><strong>Total Payable: AED 1,050</strong></li>
            </ul>
            <p>The restaurant must remit AED 50 to the FTA (less any recoverable input VAT on ingredients, rent, etc.)</p>
        </div>
        """, unsafe_allow_html=True)

    elif category == "Zero-Rated (0%)":
        st.markdown("""
        <div class="card" style="border-left: 5px solid #4ecdc4;">
            <h2 style="color: #4ecdc4;">🟢 Zero-Rated Supplies (0%)</h2>
            <p>Taxable supplies charged at 0% VAT. While no VAT is collected from customers, businesses can claim <strong>full input VAT recovery</strong> on related expenses. This is crucial for export competitiveness.</p>
        </div>
        """, unsafe_allow_html=True)

        zero_categories = {
            "🚢 Exports of Goods & Services": {
                "description": "Goods and services exported outside GCC implementing states",
                "conditions": [
                    "Goods must physically leave UAE within 90 days of supply",
                    "Customs export declaration must be obtained",
                    "Evidence of transportation (Bill of Lading, Airway Bill)",
                    "For services: recipient must be outside GCC with place of supply outside UAE"
                ],
                "example": "A Dubai electronics manufacturer exports AED 5M worth of smartphones to Europe. VAT charged: AED 0. Input VAT on components (AED 200K) fully recoverable."
            },
            "✈️ International Transport": {
                "description": "Transport of goods and passengers starting or ending in UAE",
                "conditions": [
                    "Must be international journey (crossing UAE borders)",
                    "Includes related port/airport handling services",
                    "Covers sea, air, and land international transport"
                ],
                "example": "Emirates Airlines ticket from Dubai to London: Zero-rated. Ground handling services at DXB: Zero-rated."
            },
            "🏥 Healthcare Services": {
                "description": "Preventive and basic healthcare from licensed facilities",
                "conditions": [
                    "Provider must hold valid UAE healthcare license",
                    "Services must be preventive or curative (not cosmetic)",
                    "Medicines and medical equipment must be registered with MOHAP"
                ],
                "example": "Heart surgery at Dubai Hospital: Zero-rated. Cosmetic nose job at private clinic: Standard-rated (5%)."
            },
            "🎓 Education Services": {
                "description": "Educational services from recognized institutions",
                "conditions": [
                    "Institution must be recognized by UAE Ministry of Education or KHDA",
                    "Must follow approved curriculum",
                    "Related goods/services must be directly necessary for education"
                ],
                "example": "Tuition at Dubai American Academy: Zero-rated. After-school karate class: Standard-rated."
            },
            "🏠 First Supply of Residential Property": {
                "description": "First sale or lease of newly completed residential property within 3 years",
                "conditions": [
                    "Must be first supply after completion",
                    "Within 3 years of completion certificate issuance",
                    "Subsequent supplies become exempt"
                ],
                "example": "First sale of newly built apartment by developer: Zero-rated. Resale after 2 years: Exempt."
            },
            "💎 Investment Precious Metals": {
                "description": "Gold, silver, and platinum at 99%+ purity",
                "conditions": [
                    "Minimum purity: 99% for gold, silver, platinum",
                    "Must be investment-grade (bars, ingots, coins)",
                    "Jewelry and decorative items excluded"
                ],
                "example": "1kg gold bar (99.99% purity): Zero-rated. Gold necklace: Standard-rated."
            },
            "⛽ Crude Oil & Natural Gas": {
                "description": "Supplies of crude oil and natural gas",
                "conditions": [
                    "Direct supply of unprocessed crude oil",
                    "Natural gas in its natural state",
                    "Refined products are standard-rated"
                ],
                "example": "ADNOC sells crude oil to international refiner: Zero-rated. Petrol at ENOC station: Standard-rated."
            }
        }

        for cat_name, cat_info in zero_categories.items():
            with st.expander(f"{cat_name}"):
                conditions_html = ''.join([f'<li>{c}</li>' for c in cat_info['conditions']])
                st.markdown(f"""
                <div class="card">
                    <p><strong>Description:</strong> {cat_info['description']}</p>
                    <h4 style="color: #4ecdc4;">📋 Conditions:</h4>
                    <ul>
                        {conditions_html}
                    </ul>
                    <div class="info-box">
                        <h4>💡 Example:</h4>
                        <p>{cat_info['example']}</p>
                    </div>
                </div>
                """, unsafe_allow_html=True)

    elif category == "Exempt":
        st.markdown("""
        <div class="card" style="border-left: 5px solid #95a5a6;">
            <h2 style="color: #95a5a6;">⚪ Exempt Supplies</h2>
            <p>No VAT is charged on exempt supplies, and <strong>no input VAT recovery</strong> is allowed on related expenses. This creates a "VAT cost" for businesses making exempt supplies.</p>
        </div>
        """, unsafe_allow_html=True)

        exempt_data = {
            "🏠 Subsequent Residential Real Estate": {
                "description": "Second and subsequent sales or leases of residential property",
                "impact": "Property investors cannot recover VAT on maintenance, agency fees, or improvements",
                "example": "Renting out a residential apartment: Exempt. Cannot recover VAT on repair costs."
            },
            "🚌 Local Passenger Transport": {
                "description": "Transport of passengers within UAE (metro, bus, taxi)",
                "impact": "Transport operators bear VAT on fuel and vehicle maintenance",
                "example": "Dubai Metro ride: Exempt. RTA cannot recover VAT on electricity for metro."
            },
            "🏞️ Bare Land": {
                "description": "Supply of undeveloped land without any structures",
                "impact": "Land developers have irrecoverable VAT on acquisition and preparation costs",
                "example": "Sale of empty plot in Dubai Hills: Exempt."
            },
            "🏦 Certain Financial Services": {
                "description": "Specific financial services provided without explicit fee",
                "impact": "Banks have significant irrecoverable VAT on overhead costs",
                "example": "Interest on personal loan: Exempt. Loan arrangement fee: Standard-rated."
            },
            "📮 Postal Services": {
                "description": "Services provided by UAE postal authority",
                "impact": "Emirates Post bears VAT on operational costs",
                "example": "Standard letter postage: Exempt. Courier service by private company: Standard-rated."
            }
        }

        for cat_name, cat_info in exempt_data.items():
            with st.expander(f"{cat_name}"):
                st.markdown(f"""
                <div class="card">
                    <p><strong>Description:</strong> {cat_info['description']}</p>
                    <div class="warning-box">
                        <h4>⚠️ Business Impact:</h4>
                        <p>{cat_info['impact']}</p>
                    </div>
                    <div class="info-box">
                        <h4>💡 Example:</h4>
                        <p>{cat_info['example']}</p>
                    </div>
                </div>
                """, unsafe_allow_html=True)

    else:
        st.markdown("""
        <div class="card" style="border-left: 5px solid #9b59b6;">
            <h2 style="color: #9b59b6;">🟣 Out of Scope Supplies</h2>
            <p>Transactions that fall completely outside the UAE VAT legislation. No VAT is charged, and no input VAT recovery considerations apply.</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="card">
            <h4 style="color: #9b59b6;">Categories:</h4>
            <ul>
                <li><strong>Salaries & Wages:</strong> Employment contracts are not considered taxable supplies</li>
                <li><strong>Dividends:</strong> Distribution of profits to shareholders</li>
                <li><strong>Government Grants:</strong> Non-commercial subsidies and grants</li>
                <li><strong>Free Zone to Free Zone Goods:</strong> Certain transactions within Designated Free Zones</li>
                <li><strong>Personal Transactions:</strong> Non-business activities by individuals</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    # Interactive Comparison Chart
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-title">📊 VAT Category Comparison Matrix</div>', unsafe_allow_html=True)

    comparison_data = {
        'Aspect': ['VAT Rate', 'Output VAT Charged', 'Input VAT Recovery', 'Impact on Business Costs', 'Registration Threshold', 'Invoice Requirements'],
        'Standard-Rated': ['5%', 'Yes (5%)', 'Full recovery', 'Neutral (pass-through)', 'AED 375K', 'Full tax invoice'],
        'Zero-Rated': ['0%', 'Yes (0%)', 'Full recovery', 'Positive (refund position possible)', 'AED 375K', 'Full tax invoice'],
        'Exempt': ['N/A', 'No', 'No recovery', 'Negative (VAT cost)', 'N/A', 'No tax invoice'],
        'Out of Scope': ['N/A', 'No', 'N/A', 'N/A', 'N/A', 'No tax invoice']
    }

    df_comparison = pd.DataFrame(comparison_data)

    st.markdown("""
    <table class="comparison-table">
        <tr>
            <th>Aspect</th>
            <th>Standard-Rated (5%)</th>
            <th>Zero-Rated (0%)</th>
            <th>Exempt</th>
            <th>Out of Scope</th>
        </tr>
    """, unsafe_allow_html=True)

    for i, row in df_comparison.iterrows():
        st.markdown(f"""
        <tr>
            <td><strong>{row['Aspect']}</strong></td>
            <td>{row['Standard-Rated']}</td>
            <td>{row['Zero-Rated']}</td>
            <td>{row['Exempt']}</td>
            <td>{row['Out of Scope']}</td>
        </tr>
        """, unsafe_allow_html=True)

    st.markdown("</table>", unsafe_allow_html=True)

# ============================================
# TAB 4: CALCULATOR & TOOLS
# ============================================
with tabs[3]:
    st.markdown('<div class="section-title">🧮 Interactive VAT Calculator & Business Tools</div>', unsafe_allow_html=True)

    tool_tabs = st.tabs(["💰 VAT Calculator", "📊 Registration Checker", "📈 Revenue Projector", "🔄 RCM Calculator"])

    with tool_tabs[0]:
        st.markdown("""
        <div class="card">
            <h3 style="color: #667eea;">Calculate VAT for Any Transaction</h3>
            <p>Enter the amount and select whether it's inclusive or exclusive of VAT to see the breakdown.</p>
        </div>
        """, unsafe_allow_html=True)

        calc_col1, calc_col2 = st.columns(2)

        with calc_col1:
            amount = st.number_input("Enter Amount (AED):", min_value=0.0, value=1000.0, step=100.0)
            vat_type = st.radio("Amount Type:", ["VAT Exclusive", "VAT Inclusive"])

            if vat_type == "VAT Exclusive":
                vat_amount = amount * 0.05
                total_amount = amount + vat_amount
                base_amount = amount
            else:
                base_amount = amount / 1.05
                vat_amount = amount - base_amount
                total_amount = amount

            st.markdown(f"""
            <div class="card" style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; margin-top: 1rem;">
                <h4 style="color: white;">💡 Calculation Result</h4>
                <table style="width: 100%; color: white;">
                    <tr><td>Base Amount:</td><td style="text-align: right; font-weight: 600;">AED {base_amount:,.2f}</td></tr>
                    <tr><td>VAT @ 5%:</td><td style="text-align: right; font-weight: 600;">AED {vat_amount:,.2f}</td></tr>
                    <tr style="border-top: 2px solid white;"><td><strong>Total Amount:</strong></td><td style="text-align: right; font-weight: 800; font-size: 1.2rem;">AED {total_amount:,.2f}</strong></td></tr>
                </table>
            </div>
            """, unsafe_allow_html=True)

        with calc_col2:
            fig = go.Figure(data=[go.Pie(
                labels=['Base Amount', 'VAT (5%)'],
                values=[base_amount, vat_amount],
                hole=0.4,
                marker_colors=['#667eea', '#f5576c'],
                textinfo='label+percent',
                textfont_size=14
            )])
            fig.update_layout(
                title=dict(text='VAT Breakdown Visualization', font=dict(size=18)),
                showlegend=True,
                height=400
            )
            st.plotly_chart(fig, use_container_width=True)

    with tool_tabs[1]:
        st.markdown("""
        <div class="card">
            <h3 style="color: #667eea;">VAT Registration Requirement Checker</h3>
            <p>Determine if your business needs to register for VAT based on turnover thresholds.</p>
        </div>
        """, unsafe_allow_html=True)

        reg_col1, reg_col2 = st.columns(2)

        with reg_col1:
            annual_turnover = st.number_input("Annual Taxable Turnover (AED):", min_value=0, value=0, step=10000)
            annual_expenses = st.number_input("Annual Taxable Expenses (AED):", min_value=0, value=0, step=10000)
            is_non_resident = st.checkbox("Are you a non-resident business?")

            mandatory_threshold = 375000
            voluntary_threshold = 187500

            if is_non_resident and annual_turnover > 0:
                status = "🚨 MANDATORY REGISTRATION"
                color = "#e74c3c"
                message = "Non-resident businesses must register regardless of turnover threshold."
            elif annual_turnover >= mandatory_threshold:
                status = "🚨 MANDATORY REGISTRATION"
                color = "#e74c3c"
                message = f"Your turnover (AED {annual_turnover:,}) exceeds the mandatory threshold of AED {mandatory_threshold:,}."
            elif annual_turnover >= voluntary_threshold or annual_expenses >= voluntary_threshold:
                status = "✅ VOLUNTARY REGISTRATION ELIGIBLE"
                color = "#f39c12"
                message = f"You can voluntarily register. Turnover: AED {annual_turnover:,} | Expenses: AED {annual_expenses:,}"
            else:
                status = "❌ NOT REQUIRED"
                color = "#27ae60"
                message = f"Below thresholds. Mandatory: AED {mandatory_threshold:,} | Voluntary: AED {voluntary_threshold:,}"

            st.markdown(f"""
            <div class="card" style="border-left: 5px solid {color}; margin-top: 1rem;">
                <h3 style="color: {color};">{status}</h3>
                <p>{message}</p>
            </div>
            """, unsafe_allow_html=True)

        with reg_col2:
            fig = go.Figure()
            fig.add_trace(go.Bar(
                x=['Your Turnover', 'Mandatory Threshold', 'Voluntary Threshold'],
                y=[annual_turnover, mandatory_threshold, voluntary_threshold],
                marker_color=['#667eea', '#e74c3c', '#f39c12'],
                text=[f'AED {annual_turnover:,}', f'AED {mandatory_threshold:,}', f'AED {voluntary_threshold:,}'],
                textposition='auto'
            ))
            fig.update_layout(
                title='Threshold Comparison',
                yaxis_title='Amount (AED)',
                height=400,
                showlegend=False
            )
            st.plotly_chart(fig, use_container_width=True)

    with tool_tabs[2]:
        st.markdown("""
        <div class="card">
            <h3 style="color: #667eea;">VAT Revenue Projector</h3>
            <p>Project your VAT liability based on monthly sales and expense forecasts.</p>
        </div>
        """, unsafe_allow_html=True)

        proj_col1, proj_col2 = st.columns(2)

        with proj_col1:
            monthly_sales = st.number_input("Monthly Standard-Rated Sales (AED):", min_value=0, value=50000, step=5000)
            monthly_zero_sales = st.number_input("Monthly Zero-Rated Sales (AED):", min_value=0, value=20000, step=5000)
            monthly_expenses = st.number_input("Monthly VAT-Inclusive Expenses (AED):", min_value=0, value=30000, step=5000)

            output_vat = monthly_sales * 0.05
            input_vat = (monthly_expenses / 1.05) * 0.05
            net_vat = output_vat - input_vat
            annual_projection = net_vat * 12

            net_color = '#e74c3c' if net_vat > 0 else '#27ae60'

            st.markdown(f"""
            <div class="card" style="margin-top: 1rem;">
                <h4>📊 Monthly Projection</h4>
                <table style="width: 100%;">
                    <tr><td>Output VAT (on sales):</td><td style="text-align: right;">AED {output_vat:,.2f}</td></tr>
                    <tr><td>Input VAT (on expenses):</td><td style="text-align: right;">AED {input_vat:,.2f}</td></tr>
                    <tr style="border-top: 2px solid #667eea;"><td><strong>Net VAT Payable:</strong></td><td style="text-align: right; font-weight: 700; color: {net_color};">AED {net_vat:,.2f}</strong></td></tr>
                </table>
                <hr>
                <h4>📈 Annual Projection</h4>
                <p style="font-size: 1.2rem; font-weight: 700; color: #667eea;">AED {annual_projection:,.2f}</p>
            </div>
            """, unsafe_allow_html=True)

        with proj_col2:
            months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
            sales_trend = [monthly_sales * (1 + 0.02 * i) for i in range(12)]
            expenses_trend = [monthly_expenses * (1 + 0.015 * i) for i in range(12)]
            vat_trend = [(s * 0.05) - ((e / 1.05) * 0.05) for s, e in zip(sales_trend, expenses_trend)]

            fig = go.Figure()
            fig.add_trace(go.Scatter(x=months, y=vat_trend, mode='lines+markers', name='Net VAT', line=dict(color='#667eea', width=3)))
            fig.add_trace(go.Bar(x=months, y=[s * 0.05 for s in sales_trend], name='Output VAT', marker_color='#f5576c', opacity=0.7))
            fig.add_trace(go.Bar(x=months, y=[-((e / 1.05) * 0.05) for e in expenses_trend], name='Input VAT', marker_color='#43e97b', opacity=0.7))

            fig.update_layout(
                title='12-Month VAT Projection',
                xaxis_title='Month',
                yaxis_title='Amount (AED)',
                barmode='relative',
                height=400
            )
            st.plotly_chart(fig, use_container_width=True)

    with tool_tabs[3]:
        st.markdown("""
        <div class="card">
            <h3 style="color: #667eea;">Reverse Charge Mechanism (RCM) Calculator</h3>
            <p>Calculate VAT under RCM for imports and designated supplies where the buyer accounts for VAT.</p>
        </div>
        """, unsafe_allow_html=True)

        rcm_col1, rcm_col2 = st.columns(2)

        with rcm_col1:
            rcm_amount = st.number_input("Import/Service Value (AED):", min_value=0, value=100000, step=10000)
            rcm_type = st.selectbox("RCM Category:", [
                "Import of Goods (Concerned Goods)",
                "Import of Services from Non-Resident",
                "Oil & Gas Supplies",
                "Crude/Refined Oil between Registered Businesses",
                "Designated Zone to Mainland Transfer"
            ])

            rcm_vat = rcm_amount * 0.05

            st.markdown(f"""
            <div class="card" style="margin-top: 1rem;">
                <h4>🔄 RCM Calculation</h4>
                <table style="width: 100%;">
                    <tr><td>Supply Value:</td><td style="text-align: right;">AED {rcm_amount:,.2f}</td></tr>
                    <tr><td>RCM VAT @ 5%:</td><td style="text-align: right; font-weight: 600;">AED {rcm_vat:,.2f}</td></tr>
                </table>
                <div class="info-box" style="margin-top: 1rem;">
                    <p><strong>Accounting Treatment:</strong></p>
                    <p>1. Record Output VAT: AED {rcm_vat:,.2f} (Box 1 on VAT Return)</p>
                    <p>2. Record Input VAT: AED {rcm_vat:,.2f} (Box 9 on VAT Return)</p>
                    <p>3. <strong>Net Impact: AED 0.00</strong> (if fully recoverable)</p>
                </div>
            </div>
            """, unsafe_allow_html=True)

        with rcm_col2:
            st.markdown("""
            <div class="card">
                <h4 style="color: #667eea;">📋 RCM Applicability Rules</h4>
                <ul>
                    <li><strong>Concerned Goods:</strong> Goods imported into UAE where customs duties apply</li>
                    <li><strong>Concerned Services:</strong> Services from non-residents with place of supply in UAE</li>
                    <li><strong>Oil & Gas:</strong> Supplies between VAT-registered businesses in UAE</li>
                    <li><strong>Designated Zones:</strong> Certain transfers from Designated Zones to mainland</li>
                </ul>
                <div class="warning-box">
                    <p><strong>Important:</strong> As of January 2026, self-invoicing is no longer required for RCM imports. However, proper documentation must still be maintained for 5+ years.</p>
                </div>
            </div>
            """, unsafe_allow_html=True)

# ============================================
# TAB 5: TOURIST REFUND
# ============================================
with tabs[4]:
    st.markdown('<div class="section-title">✈️ Tourist VAT Refund Scheme</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="card">
        <h3 style="color: #667eea;">🌍 Overview</h3>
        <p>Launched in <strong>Q4 2018</strong>, the Tourist VAT Refund Scheme allows non-resident tourists to reclaim <strong>5% VAT</strong> on eligible purchases exported from the UAE. The scheme is <strong>100% digital</strong> and operated exclusively by <strong>Planet Tax Free</strong> on behalf of the FTA.</p>
    </div>
    """, unsafe_allow_html=True)

    col_tour1, col_tour2 = st.columns(2)

    with col_tour1:
        st.markdown("""
        <div class="card">
            <h3 style="color: #27ae60;">✅ Eligibility Criteria</h3>
            <ul>
                <li>Minimum <strong>18 years old</strong></li>
                <li>Non-resident of any <strong>GCC implementing state</strong></li>
                <li>Minimum spend of <strong>AED 250 per transaction</strong></li>
                <li>Goods must be exported within <strong>90 days</strong> of purchase</li>
                <li>Goods must be <strong>unused, unconsumed, and carried personally</strong></li>
                <li>Purchase from <strong>participating retailers</strong></li>
            </ul>
        </div>

        <div class="card">
            <h3 style="color: #e74c3c;">❌ Excluded Items</h3>
            <ul>
                <li>Services (hotels, restaurants, tours, transport)</li>
                <li>Consumed/used goods (food, opened cosmetics)</li>
                <li>Motor vehicles, boats, aircraft</li>
                <li>Goods shipped separately (must leave with traveller)</li>
                <li>Weapons, ammunition, and prohibited items</li>
                <li>Purchases from non-participating retailers</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with col_tour2:
        st.markdown("""
<div class="card">
<h3 style="color: #667eea;">🔄 Refund Process</h3>
<div class="step-card" data-step="1">
<h4>🛒 At Purchase</h4>
<ul>
<li>Request "tax-free" shopping</li>
<li>Present passport to retailer</li>
<li>Retailer attaches digital tax-free tag to receipt</li>
<li>Minimum transaction: AED 250</li>
</ul>
</div>
<div class="step-card" data-step="2">
<h4>✈️ At Departure</h4>
<ul>
<li>Validate at Planet kiosks/counters</li>
<li>Locations: Airports, seaports, land borders</li>
<li>Required: Passport, boarding pass, receipts, goods</li>
<li>Goods may be inspected by customs</li>
</ul>
</div>
<div class="step-card" data-step="3">
<h4>💰 Collection</h4>
<ul>
<li>Receive <strong>85% of VAT paid</strong></li>
<li>15% processing fee (incl. AED 4.80 per tag)</li>
<li>Cash in AED (capped at AED 35,000/24hrs)</li>
<li>Credit/debit card (7-10 business days)</li>
</ul>
</div>
</div>
""", unsafe_allow_html=True)

    # Refund Calculator
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-title">🧮 Tourist Refund Calculator</div>', unsafe_allow_html=True)

    calc_tour_col1, calc_tour_col2 = st.columns(2)

    with calc_tour_col1:
        purchase_amount = st.number_input("Purchase Amount (AED):", min_value=250, value=5000, step=100)

        vat_paid = purchase_amount * 0.05
        refund_amount = vat_paid * 0.85
        processing_fee = vat_paid * 0.15
        tag_fee = 4.80
        total_deduction = processing_fee + tag_fee
        net_refund = vat_paid - total_deduction
        effective_rate = (net_refund/vat_paid)*100 if vat_paid > 0 else 0

        st.markdown(f"""
        <div class="card" style="background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%); color: white;">
            <h4 style="color: white;">💰 Refund Breakdown</h4>
            <table style="width: 100%; color: white;">
                <tr><td>Purchase Amount:</td><td style="text-align: right;">AED {purchase_amount:,.2f}</td></tr>
                <tr><td>VAT Paid (5%):</td><td style="text-align: right;">AED {vat_paid:,.2f}</td></tr>
                <tr><td>Processing Fee (15%):</td><td style="text-align: right;">- AED {processing_fee:,.2f}</td></tr>
                <tr><td>Tag Fee:</td><td style="text-align: right;">- AED {tag_fee:,.2f}</td></tr>
                <tr style="border-top: 2px solid white;"><td><strong>Net Refund:</strong></td><td style="text-align: right; font-weight: 800; font-size: 1.3rem;">AED {net_refund:,.2f}</strong></td></tr>
                <tr><td><strong>Effective Refund Rate:</strong></td><td style="text-align: right; font-weight: 600;">{effective_rate:.1f}% of VAT</td></tr>
            </table>
        </div>
        """, unsafe_allow_html=True)

    with calc_tour_col2:
        labels = ['Net Refund to Tourist', 'Processing Fee', 'Tag Fee']
        values = [net_refund, processing_fee, tag_fee]
        colors = ['#43e97b', '#f5576c', '#f39c12']

        fig = go.Figure(data=[go.Pie(
            labels=labels,
            values=values,
            hole=0.5,
            marker_colors=colors,
            textinfo='label+percent',
            textfont_size=12
        )])
        fig.update_layout(
            title='VAT Refund Distribution',
            annotations=[dict(text=f'AED<br>{vat_paid:,.0f}', x=0.5, y=0.5, font_size=16, showarrow=False)],
            height=400
        )
        st.plotly_chart(fig, use_container_width=True)

    # E-Commerce Extension
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-title">🛒 E-Commerce Tourist Refund</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="card">
        <p>Tourists can claim refunds on <strong>online purchases</strong> if the e-commerce platform is registered under the Planet Tax Free scheme. The process follows the same validation rules upon departure:</p>
        <ul>
            <li>Platform must display "Tax Free" eligibility during checkout</li>
            <li>Digital tax-free tag generated and emailed</li>
            <li>Physical goods must be carried personally at departure</li>
            <li>Same AED 250 minimum spend and 90-day export rules apply</li>
        </ul>
        <div class="info-box">
            <p><strong>Popular Participating E-Commerce Platforms:</strong> Amazon.ae, Noon.com, Namshi, and major luxury brand websites</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

# ============================================
# TAB 6: COMPLIANCE
# ============================================
with tabs[5]:
    st.markdown('<div class="section-title">📋 Compliance, Filing & Penalties</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="card">
        <h3 style="color: #667eea;">🗓️ Filing Frequency & Deadlines</h3>
        <table class="comparison-table">
            <tr>
                <th>Filing Type</th>
                <th>Threshold</th>
                <th>Deadline</th>
                <th>Penalty for Late Filing</th>
            </tr>
            <tr>
                <td><strong>Quarterly</strong></td>
                <td>Standard (below AED 150M annual turnover)</td>
                <td>28th of month following quarter-end</td>
                <td>AED 1,000 first time, AED 2,000 repeat</td>
            </tr>
            <tr>
                <td><strong>Monthly</strong></td>
                <td>Mandatory (above AED 150M annual turnover)</td>
                <td>28th of following month</td>
                <td>AED 1,000 first time, AED 2,000 repeat</td>
            </tr>
            <tr>
                <td><strong>Voluntary Disclosure</strong></td>
                <td>When errors discovered</td>
                <td>Within 20 business days of discovery</td>
                <td>Varies based on timing and amount</td>
            </tr>
        </table>
    </div>
    """, unsafe_allow_html=True)

    # Penalty Structure
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-title">⚠️ Penalty Structure (Effective 2026)</div>', unsafe_allow_html=True)

    penalty_data = {
        'Violation': [
            'Late Registration',
            'Late Payment of VAT',
            'Late Filing of Return',
            'Incorrect Return (Voluntary Disclosure)',
            'Administrative Errors',
            'Failure to Display Prices Inclusive of VAT',
            'Failure to Issue Tax Invoice',
            'Failure to Maintain Records',
            'Tax Evasion / Fraud'
        ],
        'Penalty Amount': [
            'AED 10,000',
            '14% per annum (uncapped) from due date',
            'AED 1,000 (first), AED 2,000 (repeat)',
            'AED 3,000 (first), AED 5,000 (repeat) + 50% of undeclared tax',
            'AED 500 - AED 2,500 depending on severity',
            'AED 5,000',
            'AED 2,500 per missing invoice',
            'AED 10,000 first time',
            'Up to 300% of evaded tax + potential criminal prosecution'
        ],
        'Severity': [
            'High', 'Critical', 'Medium', 'High', 'Low', 'Medium', 'Medium', 'High', 'Critical'
        ]
    }

    df_penalty = pd.DataFrame(penalty_data)

    # Color coding for severity
    def color_severity(val):
        if val == 'Critical':
            return 'background-color: #e74c3c; color: white; font-weight: 600;'
        elif val == 'High':
            return 'background-color: #f39c12; color: white; font-weight: 600;'
        elif val == 'Medium':
            return 'background-color: #f1c40f; color: black; font-weight: 600;'
        else:
            return 'background-color: #27ae60; color: white; font-weight: 600;'

    st.dataframe(
        df_penalty.style.map(color_severity, subset=['Severity']),
        use_container_width=True,
        hide_index=True
    )

    # Compliance Checklist
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-title">✅ VAT Compliance Checklist</div>', unsafe_allow_html=True)

    checklist_items = {
        "Registration": [
            "☐ Register within 30 days of exceeding AED 375,000 threshold",
            "☐ Obtain Tax Registration Number (TRN) from FTA",
            "☐ Display TRN on all invoices, websites, and official documents",
            "☐ Update FTA within 20 days of any business changes"
        ],
        "Invoicing": [
            "☐ Issue tax invoices within 14 days of supply",
            "☐ Include mandatory fields: TRN, date, description, VAT amount, total",
            "☐ Maintain sequential invoice numbering",
            "☐ Prepare for e-invoicing (2027 mandatory)"
        ],
        "Filing": [
            "☐ Submit returns by 28th of following month",
            "☐ Pay VAT liability by same deadline",
            "☐ Reconcile output VAT with sales records",
            "☐ Claim input VAT only with valid tax invoices"
        ],
        "Record Keeping": [
            "☐ Maintain records for minimum 5 years (7+ for real estate)",
            "☐ Store invoices, customs documents, bank statements",
            "☐ Document zero-rated and exempt supply evidence",
            "☐ Keep RCM documentation and self-assessment records"
        ],
        "Audit Preparation": [
            "☐ Conduct internal VAT health checks quarterly",
            "☐ Review VAT treatment of new products/services",
            "☐ Validate export documentation (90-day rule)",
            "☐ Ensure proper apportionment for mixed supplies"
        ]
    }

    checklist_cols = st.columns(2)

    for idx, (category, items) in enumerate(checklist_items.items()):
        with checklist_cols[idx % 2]:
            items_html = ''.join([f'<li style="margin-bottom: 0.5rem;">{item}</li>' for item in items])
            st.markdown(f"""
            <div class="card">
                <h4 style="color: #667eea;">{category}</h4>
                <ul style="list-style: none; padding-left: 0;">
                    {items_html}
                </ul>
            </div>
            """, unsafe_allow_html=True)

    # Common Pitfalls
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-title">🚫 Common Compliance Pitfalls</div>', unsafe_allow_html=True)

    pitfalls = [
        {
            "title": "Misclassifying Zero-Rated vs. Exempt",
            "description": "Businesses often confuse zero-rated and exempt supplies, losing significant input VAT recovery rights. For example, calling education services 'exempt' instead of 'zero-rated' means losing recovery on building rent, utilities, and equipment.",
            "solution": "Review FTA Public Clarifications. Obtain legal opinion for borderline cases. Maintain detailed supply classification matrix."
        },
        {
            "title": "Missing 90-Day Export Deadline",
            "description": "Goods must leave UAE within 90 days to qualify as zero-rated exports. Missing this deadline converts the supply to standard-rated (5%), creating unexpected VAT liability.",
            "solution": "Implement automated tracking system. Set 75-day alerts. Maintain shipping documentation calendar."
        },
        {
            "title": "Inadequate Input VAT Documentation",
            "description": "Claiming input VAT without proper tax invoices, or claiming on blocked expenses (entertainment, employee costs, personal use).",
            "solution": "Implement invoice validation checklist. Segregate business vs. personal expenses. Review FTA blocked expenses list quarterly."
        },
        {
            "title": "RCM Self-Assessment Errors",
            "description": "Incorrectly applying or failing to apply RCM on imports and non-resident services. As of 2026, self-invoicing is removed but documentation requirements remain strict.",
            "solution": "Maintain RCM decision tree. Review all non-resident supplier payments. Document place of supply determinations."
        },
        {
            "title": "E-Invoicing Unpreparedness",
            "description": "Many businesses are unaware of the 2027 e-invoicing mandate and haven't begun system upgrades.",
            "solution": "Assess current ERP capabilities. Budget for e-invoicing software. Join FTA pilot program (July 2026)."
        }
    ]

    for pitfall in pitfalls:
        with st.expander(f"⚠️ {pitfall['title']}"):
            st.markdown(f"""
            <div class="card">
                <div class="warning-box">
                    <h4>Problem:</h4>
                    <p>{pitfall['description']}</p>
                </div>
                <div class="success-box">
                    <h4>✅ Solution:</h4>
                    <p>{pitfall['solution']}</p>
                </div>
            </div>
            """, unsafe_allow_html=True)

# ============================================
# TAB 7: FUTURE OUTLOOK
# ============================================
with tabs[6]:
    st.markdown('<div class="section-title">🔮 Future Outlook & Digital Transformation</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="card">
        <h3 style="color: #667eea;">📡 Digital Transformation Roadmap</h3>
        <p>As of 2026, Dubai's VAT system remains at <strong>5% standard rate</strong> with no announced increases. The strategic focus has shifted entirely toward digital transformation and compliance efficiency:</p>
    </div>
    """, unsafe_allow_html=True)

    # Roadmap Timeline
    roadmap_data = [
        ("2025", "E-Invoicing Legal Framework", "Legal foundation established. Technical specifications and API standards published by FTA.", "✅ Complete"),
        ("July 2026", "E-Invoicing Pilot Phase", "Selected large taxpayers begin real-time reporting. System integration validation and feedback collection.", "🧪 In Progress"),
        ("2027 Q1", "E-Invoicing Phase 1", "Mandatory for businesses with AED 150M+ turnover. Real-time FTA integration required.", "📅 Planned"),
        ("2027 Q3", "E-Invoicing Phase 2", "Mandatory for businesses with AED 50M+ turnover. Expanded rollout with refined processes.", "📅 Planned"),
        ("2028", "Full E-Invoicing Mandate", "All VAT-registered businesses must use e-invoicing. XML/UBL format mandatory. Paper invoices phased out.", "📅 Planned"),
        ("2026-2028", "AI-Powered Audits", "FTA implementing machine learning for risk-based audit selection and automated anomaly detection.", "🤖 Emerging"),
        ("2027+", "Blockchain Verification", "Pilot programs for blockchain-based invoice verification and supply chain transparency.", "🔗 Research"),
    ]

    for year, title, desc, status in roadmap_data:
        status_color = "#27ae60" if "Complete" in status else "#f39c12" if "Progress" in status else "#667eea"
        st.markdown(f"""
<div style="
background: #ffffff;
border-left: 3px solid #667eea;
border-radius: 0 12px 12px 0;
padding: 0.75rem 1rem;
margin-bottom: 0.75rem;
box-shadow: 0 2px 8px rgba(0,0,0,0.08);
color: #1a1a2e;
">
<strong style="color: #667eea; font-size: 1rem;">{year}</strong>
<span class="badge" style="background: {status_color}; color: white !important;">{status}</span>
<h4 style="margin: 0.5rem 0; color: #1a1a2e; font-weight: 600;">{title}</h4>
<p style="font-size: 0.88rem; color: #333333; line-height: 1.5; margin: 0;">{desc}</p>
</div>
""", unsafe_allow_html=True)

    # Potential Rate Changes Analysis
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-title">📊 VAT Rate Analysis & Global Comparison</div>', unsafe_allow_html=True)

    col_rate1, col_rate2 = st.columns(2)

    with col_rate1:
        # Global VAT/GST rates comparison
        countries = ['UAE', 'Saudi Arabia', 'Bahrain', 'Oman', 'Kuwait', 'Qatar', 'UK', 'Germany', 'Singapore', 'Malaysia']
        rates = [5, 15, 10, 5, 0, 0, 20, 19, 9, 8]
        colors = ['#667eea', '#e74c3c', '#f39c12', '#4ecdc4', '#95a5a6', '#95a5a6', '#f5576c', '#f5576c', '#43e97b', '#43e97b']

        fig = go.Figure()
        fig.add_trace(go.Bar(
            x=countries,
            y=rates,
            marker_color=colors,
            text=[f'{r}%' for r in rates],
            textposition='auto',
            textfont=dict(size=12, color='white', family='Inter')
        ))
        fig.update_layout(
            title=dict(text='Global VAT/GST Rates Comparison (2026)', font=dict(size=18)),
            xaxis_title='Country',
            yaxis_title='VAT Rate (%)',
            template='plotly_white',
            height=400,
            showlegend=False
        )
        st.plotly_chart(fig, use_container_width=True)

    with col_rate2:
        st.markdown("""
        <div class="card">
            <h3 style="color: #667eea;">🎯 UAE Positioning</h3>
            <p>At <strong>5%</strong>, the UAE maintains one of the lowest VAT rates globally, preserving its competitive advantage:</p>
            <ul>
                <li><strong>Regional Competitiveness:</strong> Lower than Saudi Arabia (15%) and Bahrain (10%)</li>
                <li><strong>Global Attractiveness:</strong> Significantly below European averages (19-21%)</li>
                <li><strong>Business Friendly:</strong> Minimal impact on consumer prices and cost of living</li>
                <li><strong>Tourism Advantage:</strong> Low rate + refund scheme = competitive destination</li>
            </ul>
            <div class="info-box">
                <p><strong>Expert Consensus:</strong> No rate increase expected before 2028-2030. Focus remains on compliance efficiency and digital transformation rather than revenue expansion through rate hikes.</p>
            </div>
        </div>
        """, unsafe_allow_html=True)

    # Free Zone Evolution
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-title">🏢 Free Zone VAT Evolution</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="card">
        <p>Designated Free Zones (DFZs) in Dubai maintain special VAT treatment, but 2026-2027 reforms are tightening compliance:</p>
    </div>
    """, unsafe_allow_html=True)

    fz_cols = st.columns(3)

    with fz_cols[0]:
        st.markdown("""
        <div class="card">
            <h4 style="color: #667eea;">📦 Goods in Free Zones</h4>
            <ul>
                <li>Transfers between DFZ companies: <strong>Out of Scope</strong></li>
                <li>Import into DFZ: <strong>No VAT</strong> (suspended)</li>
                <li>Transfer to mainland: <strong>RCM or Standard-rated</strong></li>
                <li>Export from DFZ: <strong>Zero-rated</strong></li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with fz_cols[1]:
        st.markdown("""
        <div class="card">
            <h4 style="color: #667eea;">💼 Services in Free Zones</h4>
            <ul>
                <li>Services within DFZ: <strong>Standard-rated (5%)</strong></li>
                <li>No special VAT exemption for services</li>
                <li>Place of supply rules apply normally</li>
                <li>Input VAT recovery available for taxable supplies</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with fz_cols[2]:
        st.markdown("""
        <div class="card">
            <h4 style="color: #667eea;">🔮 2027+ Changes</h4>
            <ul>
                <li>Enhanced DFZ monitoring systems</li>
                <li>Real-time inventory tracking requirements</li>
                <li>Tighter controls on mainland transfers</li>
                <li>Potential harmonization with global standards</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

# ============================================
# TAB 8: RESOURCES
# ============================================
with tabs[7]:
    st.markdown('<div class="section-title">📚 Official Resources & References</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="card">
        <h3 style="color: #667eea;">🏛️ Federal Tax Authority (FTA)</h3>
        <table class="comparison-table">
            <tr><th>Resource</th><th>Link/Contact</th></tr>
            <tr><td>Official Website</td><td><a href="https://www.tax.gov.ae" target="_blank">www.tax.gov.ae</a></td></tr>
            <tr><td>EmaraTax Portal</td><td><a href="https://tax.gov.ae" target="_blank">tax.gov.ae</a></td></tr>
            <tr><td>Email</td><td>info@tax.gov.ae</td></tr>
            <tr><td>Phone</td><td>600-599-994</td></tr>
            <tr><td>Address</td><td>Al Qusais, Dubai, UAE</td></tr>
        </table>
    </div>
    """, unsafe_allow_html=True)

    resource_cols = st.columns(2)

    with resource_cols[0]:
        st.markdown("""
        <div class="card">
            <h4 style="color: #667eea;">📖 Key Legislation</h4>
            <ul>
                <li><strong>Federal Decree-Law No. 8 of 2017</strong> — Value Added Tax</li>
                <li><strong>Federal Decree-Law No. 16 of 2025</strong> — VAT Amendments</li>
                <li><strong>Cabinet Decision No. 100 of 2024</strong> — Executive Regulations</li>
                <li><strong>Federal Law No. 7 of 2017</strong> — Tax Procedures</li>
                <li><strong>Federal Law No. 13 of 2016</strong> — Establishment of FTA</li>
            </ul>
        </div>

        <div class="card">
            <h4 style="color: #667eea;">📋 FTA Guides & Publications</h4>
            <ul>
                <li>VAT Registration User Guide</li>
                <li>VAT Return Filing Manual</li>
                <li>Tax Invoice Requirements Guide</li>
                <li>Input VAT Recovery Guide</li>
                <li>Designated Zones Guide</li>
                <li>Real Estate VAT Guide</li>
                <li>Tourist Refund Scheme Guide</li>
                <li>E-Invoicing Technical Specifications</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with resource_cols[1]:
        st.markdown("""
        <div class="card">
            <h4 style="color: #667eea;">🌐 Useful Links</h4>
            <ul>
                <li><a href="https://www.tax.gov.ae" target="_blank">FTA Official Portal</a></li>
                <li><a href="https://www.planetpayment.com" target="_blank">Planet Tax Free (Tourist Refunds)</a></li>
                <li><a href="https://www.mof.gov.ae" target="_blank">UAE Ministry of Finance</a></li>
                <li><a href="https://www.dubaided.gov.ae" target="_blank">Dubai Department of Economy</a></li>
                <li><a href="https://www.difc.ae" target="_blank">Dubai International Financial Centre</a></li>
                <li><a href="https://www.dmcc.ae" target="_blank">Dubai Multi Commodities Centre</a></li>
            </ul>
        </div>

        <div class="card">
            <h4 style="color: #667eea;">📞 Professional Support</h4>
            <ul>
                <li><strong>FTA-Registered Tax Agents:</strong> Required for complex cases</li>
                <li><strong>FTA-Registered Tax Consultants:</strong> Advisory services</li>
                <li><strong>Legal Firms:</strong> Dispute resolution and appeals</li>
                <li><strong>Accounting Firms:</strong> Compliance and filing support</li>
            </ul>
            <div class="info-box">
                <p><strong>Tip:</strong> Always verify FTA registration status of any tax agent before engagement.</p>
            </div>
        </div>
        """, unsafe_allow_html=True)

    # Glossary
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-title">📖 VAT Glossary</div>', unsafe_allow_html=True)

    glossary = {
        "Taxable Person": "Any person conducting an economic activity in the UAE for VAT purposes",
        "Taxable Supply": "A supply of goods or services made in the UAE by a taxable person in the course of business",
        "Output VAT": "VAT charged by a business on its taxable supplies",
        "Input VAT": "VAT incurred by a business on its purchases and expenses",
        "Reverse Charge Mechanism (RCM)": "Buyer accounts for VAT instead of the supplier",
        "Designated Free Zone (DFZ)": "Specific free zones designated by the Cabinet for special VAT treatment",
        "Tax Registration Number (TRN)": "Unique 15-digit number assigned by FTA to registered taxpayers",
        "Voluntary Disclosure": "Mechanism to notify FTA of errors in previously filed returns",
        "Tax Invoice": "Document required to be issued for taxable supplies above AED 10,000",
        "Simplified Tax Invoice": "Allowed for supplies below AED 10,000 with reduced requirements",
        "Place of Supply": "Jurisdiction where a supply is considered to take place for VAT purposes",
        "Concerned Goods": "Goods subject to customs duties when imported into UAE",
        "Concerned Services": "Services from non-residents with place of supply in UAE",
        "E-Invoicing": "Electronic generation, transmission, and storage of tax invoices",
        "XML/UBL": "Standard formats for structured e-invoice data exchange"
    }

    for term, definition in glossary.items():
        with st.expander(f"📘 {term}"):
            st.markdown(f"""
            <div class="card">
                <p>{definition}</p>
            </div>
            """, unsafe_allow_html=True)

# ============================================
# FOOTER
# ============================================
st.markdown("""
<div class="footer">
    <h3>💎 Dubai VAT Explorer 2026</h3>
    <p>Comprehensive guide to UAE Value Added Tax system</p>
    <p style="font-size: 0.9rem; opacity: 0.8;">
        Data sourced from Federal Tax Authority (FTA), Federal Decree-Law No. 8 of 2017, 
        Federal Decree-Law No. 16 of 2025, and Cabinet Decision No. 100 of 2024
    </p>
    <p style="font-size: 0.85rem; opacity: 0.7; margin-top: 1rem;">
        <strong>Disclaimer:</strong> This application is for educational purposes only. 
        Always consult FTA official publications and registered tax professionals for specific advice.
        Last updated: May 2026
    </p>
</div>
""", unsafe_allow_html=True)

# Add a floating action button for quick navigation
st.markdown("""
<style>
    .floating-nav {
        position: fixed;
        bottom: 30px;
        right: 30px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 15px 20px;
        border-radius: 50px;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
        z-index: 9999;
        font-weight: 600;
        cursor: pointer;
        transition: transform 0.3s ease;
    }
    .floating-nav:hover {
        transform: scale(1.05);
    }
</style>
<div class="floating-nav" onclick="window.scrollTo({top: 0, behavior: 'smooth'})">
    ⬆️ Back to Top
</div>
""", unsafe_allow_html=True)
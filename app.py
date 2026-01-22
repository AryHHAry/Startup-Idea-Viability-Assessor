import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime

# Page config
st.set_page_config(
    page_title="Startup Idea Viability Assessor",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Language settings
LANGUAGES = {
    'en': {
        'title': '🚀 Startup Idea Viability Assessor',
        'vision_title': '🎯 Vision',
        'vision_text': 'This tool aims to increase awareness and decision-making for startup ideas, helping entrepreneurs optimize concepts for sustainable success.',
        'warning': '⚠️ This is a rough estimate, not a substitute for real business analysis.',
        'input_section': '📝 Input Your Startup Idea',
        'idea_desc': 'Idea Description',
        'category': 'Category',
        'market_size': 'Target Market Size (potential users)',
        'initial_cost': 'Initial Cost ($)',
        'revenue_model': 'Revenue Model',
        'competition': 'Competition Level',
        'team_size': 'Team Size',
        'breakeven_months': 'Expected Break-even (months)',
        'calculate': 'Calculate Viability',
        'results_title': '📊 Assessment Results',
        'profitability': 'Profitability Estimate',
        'risk': 'Failure Risk',
        'scalability': 'Scalability Score',
        'funding_needed': 'Estimated Funding Needed',
        'explanation': 'Explanation',
        'comparison': 'Comparison',
        'visualization': '📈 Visualization',
        'scenario': '🎮 Scenario Simulation (What-If)',
        'optimization': '💡 Optimization Suggestions',
        'benchmark': '🎯 Benchmark Comparison',
        'footer': 'Created by Ary HH (aryhharyanto@proton.me) – For startup idea viability assessment'
    },
    'id': {
        'title': '🚀 Penilai Viabilitas Ide Startup',
        'vision_title': '🎯 Visi',
        'vision_text': 'Tool ini bertujuan meningkatkan awareness dan decision making untuk ide startup, membantu entrepreneur optimasi konsep untuk kesuksesan berkelanjutan.',
        'warning': '⚠️ Ini adalah estimasi kasar, bukan pengganti analisis bisnis real.',
        'input_section': '📝 Masukkan Ide Startup Anda',
        'idea_desc': 'Deskripsi Ide',
        'category': 'Kategori',
        'market_size': 'Ukuran Target Market (pengguna potensial)',
        'initial_cost': 'Biaya Awal ($)',
        'revenue_model': 'Model Revenue',
        'competition': 'Tingkat Kompetisi',
        'team_size': 'Ukuran Tim',
        'breakeven_months': 'Perkiraan Break-even (bulan)',
        'calculate': 'Hitung Viabilitas',
        'results_title': '📊 Hasil Penilaian',
        'profitability': 'Estimasi Profitabilitas',
        'risk': 'Risiko Kegagalan',
        'scalability': 'Skor Skalabilitas',
        'funding_needed': 'Estimasi Funding Dibutuhkan',
        'explanation': 'Penjelasan',
        'comparison': 'Perbandingan',
        'visualization': '📈 Visualisasi',
        'scenario': '🎮 Simulasi Skenario (What-If)',
        'optimization': '💡 Saran Optimasi',
        'benchmark': '🎯 Perbandingan Benchmark',
        'footer': 'Dibuat oleh Ary HH (aryhharyanto@proton.me) – Untuk asesmen viabilitas ide startup'
    }
}

# Initialize session state
if 'lang' not in st.session_state:
    st.session_state.lang = 'en'

# Sidebar
with st.sidebar:
    st.title("⚙️ Settings")
    lang = st.selectbox("Language / Bahasa", ['en', 'id'], index=0 if st.session_state.lang == 'en' else 1)
    st.session_state.lang = lang
    
    st.markdown("---")
    st.markdown("### 📚 About")
    st.markdown("Version 1.0.0")
    st.markdown("Non-commercial prototype")

t = LANGUAGES[st.session_state.lang]

# Header
st.title(t['title'])

# Vision section
with st.expander(t['vision_title'], expanded=True):
    st.info(t['vision_text'])

st.warning(t['warning'])

# Input section
st.header(t['input_section'])

col1, col2 = st.columns(2)

with col1:
    idea = st.text_area(t['idea_desc'], placeholder="e.g., AI-powered task management app", height=100, 
                        help="Describe your startup idea briefly")
    
    category = st.selectbox(t['category'], 
                           ['Tech/SaaS', 'E-commerce', 'Fintech', 'Healthcare', 'Education', 'Other'],
                           help="Select the primary category")
    
    market_size = st.number_input(t['market_size'], min_value=1000, max_value=1000000000, 
                                 value=100000, step=10000,
                                 help="Total potential users in your target market")
    
    initial_cost = st.number_input(t['initial_cost'], min_value=1000, max_value=10000000, 
                                   value=50000, step=5000,
                                   help="Initial investment needed to start")

with col2:
    revenue_model = st.selectbox(t['revenue_model'], 
                                ['Subscription', 'Ads', 'Transaction Fee', 'Freemium', 'One-time Purchase'],
                                help="How will you generate revenue?")
    
    competition = st.select_slider(t['competition'], 
                                   options=['Low', 'Medium', 'High', 'Very High'],
                                   value='Medium',
                                   help="Level of competition in your market")
    
    team_size = st.slider(t['team_size'], 1, 50, 3,
                         help="Number of team members")
    
    breakeven_months = st.slider(t['breakeven_months'], 6, 60, 18,
                                help="Expected time to break-even")

# Calculate button
if st.button(t['calculate'], type="primary", use_container_width=True):
    
    # Calculations
    inflation_rate = 0.03
    market_share = 0.01 if competition == 'Very High' else 0.02 if competition == 'High' else 0.03 if competition == 'Medium' else 0.05
    
    # Revenue estimate (annual)
    revenue_multiplier = 1.5 if revenue_model == 'Subscription' else 1.0 if revenue_model == 'Ads' else 1.3 if revenue_model == 'Transaction Fee' else 1.2 if revenue_model == 'Freemium' else 0.8
    annual_revenue = market_size * market_share * 50 * revenue_multiplier  # $50 ARPU average
    
    # Profitability
    annual_costs = initial_cost * 0.6 + (team_size * 60000)  # 60k per team member
    adjusted_costs = annual_costs * (1 + inflation_rate)
    profit = annual_revenue - adjusted_costs
    
    # Risk calculation
    base_risk = 0.65  # 65% base failure rate
    competition_risk = 0.15 if competition == 'Very High' else 0.10 if competition == 'High' else 0.05 if competition == 'Medium' else 0.02
    team_risk = 0.10 if team_size < 2 else 0.05 if team_size < 5 else 0.02
    timing_risk = 0.08 if breakeven_months > 36 else 0.05 if breakeven_months > 24 else 0.03
    
    total_risk = min(0.95, base_risk + competition_risk + team_risk + timing_risk)
    
    # Scalability score
    scalability = 0
    if revenue_model in ['Subscription', 'Freemium']:
        scalability += 4
    elif revenue_model == 'Transaction Fee':
        scalability += 3
    else:
        scalability += 2
    
    if category in ['Tech/SaaS', 'Fintech']:
        scalability += 3
    elif category in ['E-commerce', 'Education']:
        scalability += 2
    else:
        scalability += 1
    
    if market_size > 1000000:
        scalability += 2
    elif market_size > 100000:
        scalability += 1
    
    scalability = min(10, scalability)
    
    # Funding needed
    funding_multiplier = 1.5 if competition in ['High', 'Very High'] else 1.2 if competition == 'Medium' else 1.0
    funding_needed = initial_cost * funding_multiplier * (breakeven_months / 12)
    
    # Results
    st.header(t['results_title'])
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(t['profitability'], f"${profit:,.0f}", 
                 f"{((profit/adjusted_costs)*100):.1f}% ROI" if profit > 0 else "Negative")
    
    with col2:
        risk_color = "🔴" if total_risk > 0.7 else "🟡" if total_risk > 0.5 else "🟢"
        st.metric(t['risk'], f"{total_risk*100:.1f}%", risk_color)
        if total_risk > 0.7:
            st.warning("⚠️ High risk threshold exceeded!")
    
    with col3:
        rocket_icon = "🚀" if scalability >= 8 else "📈" if scalability >= 6 else "📊"
        st.metric(t['scalability'], f"{scalability}/10", rocket_icon)
    
    with col4:
        st.metric(t['funding_needed'], f"${funding_needed:,.0f}")
    
    # Explanation
    with st.expander(t['explanation'], expanded=True):
        st.markdown(f"""
        **Profitability Analysis:**
        - Estimated annual revenue: ${annual_revenue:,.0f}
        - Adjusted annual costs: ${adjusted_costs:,.0f}
        - Net profit: ${profit:,.0f}
        - Market share assumption: {market_share*100:.1f}%
        
        **Risk Factors:**
        - Base startup failure rate: {base_risk*100:.0f}%
        - Competition risk: +{competition_risk*100:.0f}%
        - Team size risk: +{team_risk*100:.0f}%
        - Timing risk: +{timing_risk*100:.0f}%
        
        **Scalability Drivers:**
        - Revenue model score: {4 if revenue_model in ['Subscription', 'Freemium'] else 3 if revenue_model == 'Transaction Fee' else 2}/4
        - Category potential: {3 if category in ['Tech/SaaS', 'Fintech'] else 2 if category in ['E-commerce', 'Education'] else 1}/3
        - Market size bonus: {2 if market_size > 1000000 else 1 if market_size > 100000 else 0}/2
        """)
    
    # Comparison
    with st.expander(t['comparison']):
        if profit > 1000000:
            st.success("💰 Your projected profit is comparable to successful Series A startups!")
        elif profit > 100000:
            st.info("📊 Your projected profit is in the healthy seed-stage range.")
        else:
            st.warning("⚠️ Profit margins are tight. Consider cost optimization.")
        
        st.markdown(f"""
        - Your risk level ({total_risk*100:.0f}%) {'matches' if 0.6 <= total_risk <= 0.75 else 'is higher than' if total_risk > 0.75 else 'is lower than'} the industry average of 65-70% for early-stage startups (CB Insights, 2024).
        - Scalability score of {scalability}/10 {'suggests high growth potential (like early Airbnb/Uber)' if scalability >= 8 else 'indicates moderate growth potential' if scalability >= 6 else 'may face scaling challenges'}.
        """)
    
    # Visualization
    st.subheader(t['visualization'])
    
    viz_col1, viz_col2 = st.columns(2)
    
    with viz_col1:
        # Bar chart: Revenue vs Costs
        fig1, ax1 = plt.subplots(figsize=(8, 5))
        categories = ['Revenue', 'Costs', 'Net Profit']
        values = [annual_revenue, adjusted_costs, max(0, profit)]
        colors = ['#2ecc71', '#e74c3c', '#3498db']
        ax1.bar(categories, values, color=colors, alpha=0.8)
        ax1.set_ylabel('Amount ($)', fontsize=10)
        ax1.set_title('Revenue vs Costs Breakdown', fontsize=12, fontweight='bold')
        ax1.ticklabel_format(style='plain', axis='y')
        for i, v in enumerate(values):
            ax1.text(i, v + max(values)*0.02, f'${v:,.0f}', ha='center', fontsize=9)
        plt.tight_layout()
        st.pyplot(fig1)
    
    with viz_col2:
        # Pie chart: Risk factors
        fig2, ax2 = plt.subplots(figsize=(8, 5))
        risk_labels = ['Base Risk', 'Competition', 'Team', 'Timing']
        risk_values = [base_risk, competition_risk, team_risk, timing_risk]
        colors2 = ['#e74c3c', '#e67e22', '#f39c12', '#f1c40f']
        ax2.pie(risk_values, labels=risk_labels, autopct='%1.1f%%', colors=colors2, startangle=90)
        ax2.set_title('Risk Factor Distribution', fontsize=12, fontweight='bold')
        plt.tight_layout()
        st.pyplot(fig2)
    
    # Scenario simulation
    st.subheader(t['scenario'])
    
    sim_col1, sim_col2 = st.columns(2)
    
    with sim_col1:
        market_delta = st.slider("Market Size Multiplier", 0.5, 3.0, 1.0, 0.1,
                                help="What if market size changes?")
        cost_delta = st.slider("Cost Multiplier", 0.5, 2.0, 1.0, 0.1,
                              help="What if costs change?")
    
    with sim_col2:
        sim_revenue = annual_revenue * market_delta
        sim_costs = adjusted_costs * cost_delta
        sim_profit = sim_revenue - sim_costs
        sim_roi = ((sim_profit / sim_costs) * 100) if sim_costs > 0 else 0
        
        delta_profit = sim_profit - profit
        delta_color = "normal" if abs(delta_profit) < profit * 0.1 else "inverse"
        
        st.metric("Simulated Profit", f"${sim_profit:,.0f}", 
                 f"${delta_profit:+,.0f}", delta_color=delta_color)
        st.metric("Simulated ROI", f"{sim_roi:.1f}%")
        
        if sim_profit < 0:
            st.error("⚠️ Scenario results in negative profit!")
    
    # Optimization suggestions
    st.subheader(t['optimization'])
    
    suggestions = []
    
    if total_risk > 0.7:
        suggestions.append("🔴 **High Risk Detected**: Consider reducing competition exposure by targeting niche markets.")
    
    if team_size < 3:
        suggestions.append("👥 **Team Expansion**: Growing your team to 3-5 members could reduce risk by 5-8%.")
    
    if breakeven_months > 24:
        suggestions.append("⏱️ **Accelerate Timeline**: Reducing break-even to under 24 months improves viability significantly.")
    
    if scalability < 6:
        suggestions.append("📈 **Improve Scalability**: Consider switching to subscription or freemium models for better scaling.")
    
    if profit < initial_cost:
        suggestions.append("💰 **Cost Optimization**: Your costs are high relative to revenue. Focus on lean operations.")
    
    if revenue_model not in ['Subscription', 'Freemium']:
        suggestions.append("💡 **Revenue Model**: Subscription models typically have 50% higher scalability scores.")
    
    if market_size < 100000:
        suggestions.append("🎯 **Market Expansion**: Consider expanding target market for better unit economics.")
    
    if suggestions:
        for suggestion in suggestions:
            st.markdown(suggestion)
    else:
        st.success("✅ Your startup configuration is well-optimized! No major issues detected.")
    
    # Benchmark comparison
    st.subheader(t['benchmark'])
    
    benchmarks = {
        'Airbnb (Early Stage)': {'risk': 0.75, 'scalability': 9, 'market': 500000},
        'Dropbox (Early Stage)': {'risk': 0.68, 'scalability': 8, 'market': 200000},
        'Average Seed Startup': {'risk': 0.70, 'scalability': 6, 'market': 50000}
    }
    
    bench_df = pd.DataFrame({
        'Benchmark': list(benchmarks.keys()) + ['Your Idea'],
        'Risk (%)': [v['risk']*100 for v in benchmarks.values()] + [total_risk*100],
        'Scalability': [v['scalability'] for v in benchmarks.values()] + [scalability],
        'Market Size': [v['market'] for v in benchmarks.values()] + [market_size]
    })
    
    st.dataframe(bench_df.set_index('Benchmark'), use_container_width=True)
    
    closest = min(benchmarks.keys(), 
                 key=lambda x: abs(benchmarks[x]['risk'] - total_risk) + 
                              abs(benchmarks[x]['scalability'] - scalability))
    
    st.info(f"📊 Your idea is most similar to: **{closest}**")

# Footer
st.markdown("---")
st.markdown(f"<p style='text-align: center; color: gray; font-size: 14px;'>{t['footer']}</p>", 
           unsafe_allow_html=True)

# API endpoint simulation (for future integration)
# Hook for external API calls - currently inactive
def api_calculate_viability(idea_data):
    """
    Future API endpoint for external integration
    Input: idea_data dict with all parameters
    Output: JSON with calculations
    """
    # Placeholder for future API integration
    pass

# Logging hook (anonymized)
def log_usage(anonymized_data):
    """
    Future logging for aggregate insights
    Stores anonymized usage data for trend analysis
    """
    # Placeholder for future logging
    pass
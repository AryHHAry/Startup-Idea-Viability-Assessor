# Configuration file for Startup Idea Viability Assessor

# Contains all constants, formulas, and configurable parameters

import numpy as np

# Application metadata
APP_VERSION = "1.0.0"
APP_NAME = "Startup Idea Viability Assessor"
AUTHOR = "Ary HH"
CONTACT_EMAIL = "aryhharyanto@proton.me"
LAST_UPDATED = "January 2026"

# Economic parameters (updated based on 2023-2026 data)
INFLATION_RATE = 0.03  # 3% annual inflation
DEFAULT_ARPU = 50  # Average Revenue Per User (USD)
BASE_FAILURE_RATE = 0.65  # 65% startup failure rate (CB Insights 2024)

# Market share assumptions by competition level
MARKET_SHARE = {
    'Low': 0.05,  # 5% market share
    'Medium': 0.03,  # 3% market share
    'High': 0.02,  # 2% market share
    'Very High': 0.01  # 1% market share
}

# Revenue model multipliers (scalability factor)
REVENUE_MULTIPLIERS = {
    'Subscription': 1.5,
    'Freemium': 1.4,
    'Transaction Fee': 1.3,
    'Ads': 1.0,
    'One-time Purchase': 0.8,
    'Licensing': 1.2,
    'Marketplace': 1.6
}

# Category growth potential (based on industry trends 2024-2026)
CATEGORY_MULTIPLIERS = {
    'Tech/SaaS': 1.4,
    'Fintech': 1.3,
    'E-commerce': 1.1,
    'Healthcare': 1.2,
    'Education': 1.15,
    'AI/ML': 1.5,
    'Blockchain/Web3': 1.3,
    'Gaming': 1.2,
    'Other': 1.0
}

# Risk weights
RISK_WEIGHTS = {
    'competition': {
        'Low': 0.02,
        'Medium': 0.05,
        'High': 0.10,
        'Very High': 0.15
    },
    'team_size': {
        'small': 0.10,  # < 2 members
        'medium': 0.05,  # 2-5 members
        'large': 0.02  # > 5 members
    },
    'timing': {
        'fast': 0.03,  # < 18 months
        'medium': 0.05,  # 18-36 months
        'slow': 0.08  # > 36 months
    },
    'funding': {
        'bootstrapped': 0.08,
        'angel': 0.05,
        'vc': 0.03
    }
}

# Scalability scoring matrix
SCALABILITY_SCORES = {
    'revenue_model': {
        'Subscription': 4,
        'Freemium': 4,
        'Transaction Fee': 3,
        'Marketplace': 4,
        'Ads': 2,
        'One-time Purchase': 1,
        'Licensing': 3
    },
    'category': {
        'Tech/SaaS': 3,
        'Fintech': 3,
        'AI/ML': 3,
        'E-commerce': 2,
        'Education': 2,
        'Healthcare': 2,
        'Gaming': 2,
        'Other': 1
    },
    'market_size': {
        'large': 3,  # > 1M users
        'medium': 2,  # 100K - 1M users
        'small': 1  # < 100K users
    }
}

# Funding multipliers
FUNDING_MULTIPLIERS = {
    'competition': {
        'Low': 1.0,
        'Medium': 1.2,
        'High': 1.5,
        'Very High': 1.8
    },
    'category': {
        'Tech/SaaS': 1.2,
        'Fintech': 1.5,
        'Healthcare': 1.4,
        'AI/ML': 1.6,
        'E-commerce': 1.1,
        'Other': 1.0
    }
}

# Benchmark data (real startup examples)
BENCHMARKS = {
    'Airbnb (2010)': {
        'risk': 0.75,
        'scalability': 9,
        'market_size': 500000,
        'initial_funding': 600000,
        'breakeven_months': 36,
        'description': 'Hospitality marketplace disruption'
    },
    'Dropbox (2008)': {
        'risk': 0.68,
        'scalability': 8,
        'market_size': 200000,
        'initial_funding': 1200000,
        'breakeven_months': 24,
        'description': 'Cloud storage pioneer'
    },
    'Stripe (2011)': {
        'risk': 0.70,
        'scalability': 9,
        'market_size': 300000,
        'initial_funding': 2000000,
        'breakeven_months': 30,
        'description': 'Payment infrastructure'
    },
    'Notion (2016)': {
        'risk': 0.65,
        'scalability': 8,
        'market_size': 150000,
        'initial_funding': 800000,
        'breakeven_months': 48,
        'description': 'Productivity workspace'
    },
    'Average Seed Startup': {
        'risk': 0.70,
        'scalability': 6,
        'market_size': 50000,
        'initial_funding': 500000,
        'breakeven_months': 24,
        'description': 'Typical early-stage startup'
    }
}

# CAC (Customer Acquisition Cost) estimates by channel
CAC_BY_CHANNEL = {
    'Organic/SEO': 30,
    'Social Media': 50,
    'Paid Ads': 100,
    'Content Marketing': 40,
    'Referral': 20,
    'Sales Team': 200
}

# LTV (Lifetime Value) multipliers by revenue model
LTV_MULTIPLIERS = {
    'Subscription': 36,  # months
    'Freemium': 24,
    'Transaction Fee': 18,
    'Ads': 12,
    'One-time Purchase': 1
}

# Churn rate assumptions by category
CHURN_RATES = {
    'Tech/SaaS': 0.05,  # 5% monthly churn
    'E-commerce': 0.08,
    'Fintech': 0.04,
    'Healthcare': 0.03,
    'Education': 0.06,
    'Other': 0.07
}

# Growth rate assumptions (monthly)
GROWTH_RATES = {
    'slow': 0.05,  # 5% MoM
    'medium': 0.10,  # 10% MoM
    'fast': 0.20,  # 20% MoM
    'hyper': 0.40  # 40% MoM (rare)
}

# Validation thresholds
THRESHOLDS = {
    'high_risk': 0.70,  # 70% failure risk threshold
    'minimum_profit_margin': 0.20,  # 20% margin
    'minimum_scalability': 6,  # 6/10 score
    'maximum_breakeven_months': 36,  # 3 years
    'minimum_market_size': 10000,  # 10K users
    'minimum_team_size': 2
}

# API endpoints (for future integration)
API_ENDPOINTS = {
    'market_data': 'https://api.example.com/v1/market',
    'competitor_analysis': 'https://api.example.com/v1/competitors',
    'funding_data': 'https://api.example.com/v1/funding',
    'industry_trends': 'https://api.example.com/v1/trends'
}

# Feature flags (for gradual rollout)
FEATURES = {
    'enable_api_integration': False,
    'enable_user_accounts': False,
    'enable_data_export': True,
    'enable_advanced_analytics': True,
    'enable_ml_predictions': False,
    'enable_collaboration': False,
    'enable_logging': False
}

# Styling constants
COLORS = {
    'success': '#2ecc71',
    'warning': '#f39c12',
    'danger': '#e74c3c',
    'info': '#3498db',
    'primary': '#9b59b6',
    'secondary': '#95a5a6'
}

# Chart configurations
CHART_CONFIG = {
    'figure_size': (10, 6),
    'dpi': 100,
    'style': 'seaborn-v0_8-darkgrid',
    'font_size': 10,
    'title_size': 14
}
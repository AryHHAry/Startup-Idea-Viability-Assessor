# Startup Idea Viability Assessor

A web application for assessing the viability of startup ideas through profitability estimation, risk analysis, and scalability scoring.

## Overview

This tool helps entrepreneurs evaluate their startup concepts by calculating:
- Profitability estimates based on market size and revenue models
- Risk of failure considering competition and team factors
- Scalability scores for growth potential
- Funding requirements
- Scenario simulations and optimization suggestions

## Vision

This tool aims to increase awareness and decision-making for startup ideas, helping entrepreneurs optimize concepts for sustainable success.

## Features

- **Multi-language Support**: English and Indonesian
- **Interactive Calculations**: Real-time viability assessment
- **Visual Analytics**: Charts and graphs for data visualization
- **Scenario Simulation**: What-if analysis with adjustable parameters
- **Benchmark Comparison**: Compare against successful startups
- **Optimization Suggestions**: Actionable recommendations
- **Responsive Design**: Mobile-friendly interface

## How to Run Locally

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Installation

1. Install required packages:
```bash
pip install streamlit pandas numpy matplotlib
```

2. Run the application:
```bash
streamlit run app.py
```

3. Open your browser and navigate to:
```
http://localhost:8501
```

## Input Parameters

- **Idea Description**: Brief description of your startup
- **Category**: Tech/SaaS, E-commerce, Fintech, Healthcare, Education, Other
- **Market Size**: Total potential users
- **Initial Cost**: Starting investment amount
- **Revenue Model**: Subscription, Ads, Transaction Fee, Freemium, One-time Purchase
- **Competition Level**: Low, Medium, High, Very High
- **Team Size**: Number of team members
- **Break-even Timeline**: Expected months to profitability

## Calculations

The tool uses realistic formulas based on 2023-2026 startup data:

- **Profitability**: (Market size × market share 1-5%) - costs × (1 + inflation)
- **Risk**: 50-90% based on competition, team, and timing factors
- **Scalability**: 1-10 score based on revenue model and category
- **Funding**: Adjusted for competition and break-even timeline

## Important Notice

This is a rough estimate tool, not a substitute for comprehensive business analysis. Always conduct thorough market research and consult with business professionals before making investment decisions.

## License

This is a non-open-source prototype. All rights reserved.

**Not for:**
- Open-source distribution
- Collaborative development
- Commercial redistribution without permission

##  Author

**Ary HH**  
Email: aryhharyanto@proton.me

Created for startup idea viability assessment.

## Future Development

The tool is designed for future enhancements:
- External API integration for real-time market data
- Advanced machine learning models for predictions
- Database integration for historical analysis
- Multi-user collaboration features
- Export functionality for reports

## Contact

For questions, feedback, or business inquiries:
aryhharyanto@proton.me

---

Version 1.0.0 | Last Updated: January 2026
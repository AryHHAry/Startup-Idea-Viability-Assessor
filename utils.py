# Utility functions for data processing, formatting, and exports

import json
import pandas as pd
from datetime import datetime
import numpy as np

def format_currency(amount):
    """Format number as currency"""
    if amount >= 1000000:
        return f"${amount/1000000:.2f}M"
    elif amount >= 1000:
        return f"${amount/1000:.1f}K"
    else:
        return f"${amount:.0f}"

def format_percentage(value):
    """Format number as percentage"""
    return f"{value:.1f}%"

def format_number(number):
    """Format large numbers with K, M, B suffixes"""
    if number >= 1000000000:
        return f"{number/1000000000:.2f}B"
    elif number >= 1000000:
        return f"{number/1000000:.2f}M"
    elif number >= 1000:
        return f"{number/1000:.1f}K"
    else:
        return f"{number:.0f}"

def export_to_json(data, filename=None):
    """
    Export assessment data to JSON
    
    Args:
        data (dict): Assessment results
        filename (str): Output filename
        
    Returns:
        str: JSON string
    """
    if filename is None:
        filename = f"assessment_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    
    export_data = {
        'timestamp': datetime.now().isoformat(),
        'version': '1.0.0',
        'data': convert_numpy_types(data)
    }
    
    json_str = json.dumps(export_data, indent=2)
    
    return json_str, filename

def export_to_csv(results, filename=None):
    """
    Export assessment results to CSV
    
    Args:
        results (dict): Assessment results
        filename (str): Output filename
        
    Returns:
        pd.DataFrame: Results as DataFrame
    """
    if filename is None:
        filename = f"assessment_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    
    # Flatten nested dictionary
    flat_data = flatten_dict(results)
    
    df = pd.DataFrame([flat_data])
    
    return df, filename

def flatten_dict(d, parent_key='', sep='_'):
    """Flatten nested dictionary"""
    items = []
    for k, v in d.items():
        new_key = f"{parent_key}{sep}{k}" if parent_key else k
        if isinstance(v, dict):
            items.extend(flatten_dict(v, new_key, sep=sep).items())
        else:
            items.append((new_key, v))
    return dict(items)

def convert_numpy_types(obj):
    """Convert numpy types to Python native types for JSON serialization"""
    if isinstance(obj, np.integer):
        return int(obj)
    elif isinstance(obj, np.floating):
        return float(obj)
    elif isinstance(obj, np.ndarray):
        return obj.tolist()
    elif isinstance(obj, dict):
        return {key: convert_numpy_types(value) for key, value in obj.items()}
    elif isinstance(obj, list):
        return [convert_numpy_types(item) for item in obj]
    else:
        return obj

def generate_summary_report(results, idea_data):
    """
    Generate text summary report
    
    Args:
        results (dict): Assessment results
        idea_data (dict): Input data
        
    Returns:
        str: Formatted summary report
    """
    report = f"""
STARTUP IDEA VIABILITY ASSESSMENT REPORT
=========================================
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

IDEA OVERVIEW
-------------
Description: {idea_data['idea'][:100]}...
Category: {idea_data['category']}
Revenue Model: {idea_data['revenue_model']}
Target Market: {format_number(idea_data['market_size'])} users

KEY METRICS
-----------
Overall Viability Score: {results['overall_viability']['score']:.1f}/100 (Grade: {results['overall_viability']['grade']})
Profitability: {format_currency(results['profitability']['net_profit'])}
Risk Level: {results['risk']['risk_level']} ({format_percentage(results['risk']['total_risk']*100)})
Scalability: {results['scalability']['scalability_level']} ({results['scalability']['total_score']}/10)

FINANCIAL PROJECTIONS
---------------------
Annual Revenue: {format_currency(results['profitability']['annual_revenue'])}
Annual Costs: {format_currency(results['profitability']['adjusted_costs'])}
Profit Margin: {format_percentage(results['profitability']['profit_margin'])}
ROI: {format_percentage(results['profitability']['roi'])}

FUNDING REQUIREMENTS
--------------------
Total Funding Needed: {format_currency(results['funding']['total_funding_needed'])}
Monthly Burn Rate: {format_currency(results['funding']['monthly_burn_rate'])}
Runway: {results['funding']['runway_months']:.0f} months

UNIT ECONOMICS
--------------
Customer Acquisition Cost (CAC): {format_currency(results['unit_economics']['cac'])}
Lifetime Value (LTV): {format_currency(results['unit_economics']['ltv'])}
LTV/CAC Ratio: {results['unit_economics']['ltv_cac_ratio']:.2f}
Health Status: {results['unit_economics']['unit_economics_health']}

GROWTH PROJECTIONS (36 months)
-------------------------------
Monthly Growth Rate: {format_percentage(results['growth_projection']['growth_rate_monthly'])}
Users @ Month 12: {format_number(results['growth_projection']['users_at_month_12'])}
Users @ Month 36: {format_number(results['growth_projection']['users_at_month_36'])}
Revenue @ Month 12: {format_currency(results['growth_projection']['revenue_at_month_12'])}
Revenue @ Month 36: {format_currency(results['growth_projection']['revenue_at_month_36'])}

RECOMMENDATION
--------------
{results['overall_viability']['recommendation']}

DISCLAIMER
----------
This assessment is based on estimates and assumptions. It should not be 
considered as financial or investment advice. Always conduct thorough 
market research and consult professionals before making business decisions.

---
Report generated by Startup Idea Viability Assessor v1.0.0
Created by Ary HH (aryhharyanto@proton.me)
"""
    return report

def calculate_scenario_delta(baseline_results, scenario_results):
    """
    Calculate differences between baseline and scenario
    
    Args:
        baseline_results (dict): Original results
        scenario_results (dict): Scenario results
        
    Returns:
        dict: Delta calculations
    """
    deltas = {
        'profit_delta': scenario_results['profitability']['net_profit'] - baseline_results['profitability']['net_profit'],
        'profit_delta_pct': ((scenario_results['profitability']['net_profit'] / baseline_results['profitability']['net_profit']) - 1) * 100 if baseline_results['profitability']['net_profit'] != 0 else 0,
        'risk_delta': scenario_results['risk']['total_risk'] - baseline_results['risk']['total_risk'],
        'scalability_delta': scenario_results['scalability']['total_score'] - baseline_results['scalability']['total_score'],
        'viability_delta': scenario_results['overall_viability']['score'] - baseline_results['overall_viability']['score']
    }
    
    return deltas

def get_optimization_suggestions(results, idea_data):
    """
    Generate detailed optimization suggestions
    
    Args:
        results (dict): Assessment results
        idea_data (dict): Input data
        
    Returns:
        list: List of optimization suggestions with priorities
    """
    suggestions = []
    
    # High priority suggestions
    if results['risk']['total_risk'] > 0.75:
        suggestions.append({
            'priority': 'HIGH',
            'category': 'Risk Reduction',
            'suggestion': 'Reduce market entry risk by targeting niche segments first',
            'impact': 'Could reduce risk by 10-15%'
        })
    
    if results['profitability']['profit_margin'] < 20:
        suggestions.append({
            'priority': 'HIGH',
            'category': 'Profitability',
            'suggestion': 'Optimize cost structure - current margins are below healthy threshold (20%)',
            'impact': 'Each 10% cost reduction increases profit margin by ~8%'
        })
    
    if results['unit_economics']['ltv_cac_ratio'] < 3.0:
        suggestions.append({
            'priority': 'HIGH',
            'category': 'Unit Economics',
            'suggestion': 'Improve LTV/CAC ratio through better retention or lower acquisition costs',
            'impact': 'Target 3:1 ratio for sustainable growth'
        })
    
    # Medium priority suggestions
    if idea_data['team_size'] < 3:
        suggestions.append({
            'priority': 'MEDIUM',
            'category': 'Team',
            'suggestion': 'Consider expanding team to 3-5 members for better execution',
            'impact': 'Could reduce risk by 5-8%'
        })
    
    if results['scalability']['total_score'] < 7:
        suggestions.append({
            'priority': 'MEDIUM',
            'category': 'Scalability',
            'suggestion': 'Explore subscription or freemium models for better scalability',
            'impact': 'Could increase scalability score by 2-3 points'
        })
    
    if idea_data['breakeven_months'] > 24:
        suggestions.append({
            'priority': 'MEDIUM',
            'category': 'Timeline',
            'suggestion': 'Accelerate path to profitability - target under 24 months',
            'impact': 'Reduces timing risk and funding requirements'
        })
    
    # Low priority suggestions
    if idea_data['market_size'] < 100000:
        suggestions.append({
            'priority': 'LOW',
            'category': 'Market',
            'suggestion': 'Consider adjacent markets to expand TAM',
            'impact': 'Larger markets improve scalability potential'
        })
    
    if results['funding']['funding_adequacy'] == 'Insufficient':
        suggestions.append({
            'priority': 'HIGH',
            'category': 'Funding',
            'suggestion': f"Increase initial funding to at least {format_currency(results['funding']['total_funding_needed'] * 0.7)}",
            'impact': 'Ensures adequate runway for product-market fit'
        })
    
    # Sort by priority
    priority_order = {'HIGH': 0, 'MEDIUM': 1, 'LOW': 2}
    suggestions.sort(key=lambda x: priority_order[x['priority']])
    
    return suggestions

def compare_with_benchmark(results, benchmark_name, benchmarks):
    """
    Compare results with specific benchmark
    
    Args:
        results (dict): Assessment results
        benchmark_name (str): Name of benchmark
        benchmarks (dict): Benchmark data
        
    Returns:
        dict: Comparison analysis
    """
    if benchmark_name not in benchmarks:
        return None
    
    benchmark = benchmarks[benchmark_name]
    
    comparison = {
        'benchmark_name': benchmark_name,
        'risk_comparison': results['risk']['total_risk'] - benchmark['risk'],
        'scalability_comparison': results['scalability']['total_score'] - benchmark['scalability'],
        'market_size_ratio': results['profitability']['market_share'] / (benchmark['market_size'] / 1000000) if benchmark['market_size'] > 0 else 0,
        'similarity_score': calculate_similarity_score(results, benchmark)
    }
    
    return comparison

def calculate_similarity_score(results, benchmark):
    """Calculate similarity score between results and benchmark"""
    risk_diff = abs(results['risk']['total_risk'] - benchmark['risk'])
    scalability_diff = abs(results['scalability']['total_score'] - benchmark['scalability']) / 10
    
    similarity = 100 - ((risk_diff + scalability_diff) * 50)
    return max(0, min(100, similarity))

def generate_visualization_data(results):
    """
    Prepare data for visualizations
    
    Args:
        results (dict): Assessment results
        
    Returns:
        dict: Data formatted for charts
    """
    viz_data = {
        'revenue_vs_costs': {
            'categories': ['Revenue', 'Costs', 'Net Profit'],
            'values': [
                results['profitability']['annual_revenue'],
                results['profitability']['adjusted_costs'],
                max(0, results['profitability']['net_profit'])
            ],
            'colors': ['#2ecc71', '#e74c3c', '#3498db']
        },
        'risk_breakdown': {
            'labels': ['Base Risk', 'Competition', 'Team', 'Timing', 'Funding'],
            'values': [
                results['risk']['base_risk'],
                results['risk']['competition_risk'],
                results['risk']['team_risk'],
                results['risk']['timing_risk'],
                results['risk']['funding_risk']
            ],
            'colors': ['#e74c3c', '#e67e22', '#f39c12', '#f1c40f', '#52c41a']
        },
        'scalability_components': {
            'categories': ['Revenue Model', 'Category', 'Market Size', 'Bonus'],
            'scores': [
                results['scalability']['revenue_score'],
                results['scalability']['category_score'],
                results['scalability']['market_score'],
                results['scalability']['bonus_points']
            ]
        },
        'growth_projection': {
            'months': list(range(0, 37)),
            'users': results['growth_projection']['projected_users'][:37],
            'revenue': results['growth_projection']['projected_revenue'][:37]
        }
    }
    
    return viz_data

def sanitize_filename(filename):
    """Remove invalid characters from filename"""
    import re
    return re.sub(r'[<>:"/\\|?*]', '_', filename)

def calculate_percentile_rank(value, benchmark_values):
    """Calculate percentile rank of value against benchmarks"""
    if not benchmark_values:
        return 50
    
    sorted_values = sorted(benchmark_values)
    rank = sum(1 for v in sorted_values if v < value)
    percentile = (rank / len(sorted_values)) * 100
    
    return percentile
# Core calculation engine for startup viability assessment

# Contains all formulas and business logic

import numpy as np
from config import *

class ViabilityCalculator:
    """Main calculator class for startup viability metrics"""
    
    def __init__(self, idea_data):
        """
        Initialize calculator with idea data
        
        Args:
            idea_data (dict): Dictionary containing all input parameters
        """
        self.idea_data = idea_data
        self.results = {}
    
    def calculate_profitability(self):
        """
        Calculate profitability metrics
        
        Returns:
            dict: Profitability analysis including revenue, costs, profit, ROI
        """
        market_size = self.idea_data['market_size']
        initial_cost = self.idea_data['initial_cost']
        revenue_model = self.idea_data['revenue_model']
        competition = self.idea_data['competition']
        team_size = self.idea_data['team_size']
        category = self.idea_data['category']
        
        # Calculate market share
        market_share = MARKET_SHARE[competition]
        
        # Calculate annual revenue
        revenue_multiplier = REVENUE_MULTIPLIERS.get(revenue_model, 1.0)
        category_multiplier = CATEGORY_MULTIPLIERS.get(category, 1.0)
        
        base_revenue = market_size * market_share * DEFAULT_ARPU
        annual_revenue = base_revenue * revenue_multiplier * category_multiplier
        
        # Calculate costs
        operating_cost_per_employee = 60000  # Annual salary + overhead
        annual_operating_costs = team_size * operating_cost_per_employee
        total_first_year_costs = initial_cost + annual_operating_costs
        adjusted_costs = total_first_year_costs * (1 + INFLATION_RATE)
        
        # Calculate profit
        net_profit = annual_revenue - adjusted_costs
        profit_margin = (net_profit / annual_revenue * 100) if annual_revenue > 0 else 0
        roi = (net_profit / total_first_year_costs * 100) if total_first_year_costs > 0 else 0
        
        # Calculate break-even point
        monthly_revenue = annual_revenue / 12
        monthly_costs = adjusted_costs / 12
        breakeven_months = (initial_cost / monthly_revenue) if monthly_revenue > monthly_costs else 999
        
        return {
            'annual_revenue': annual_revenue,
            'adjusted_costs': adjusted_costs,
            'net_profit': net_profit,
            'profit_margin': profit_margin,
            'roi': roi,
            'market_share': market_share * 100,
            'breakeven_months': min(breakeven_months, 999)
        }
    
    def calculate_risk(self):
        """
        Calculate failure risk based on multiple factors
        
        Returns:
            dict: Risk analysis with breakdown by factor
        """
        competition = self.idea_data['competition']
        team_size = self.idea_data['team_size']
        breakeven_months = self.idea_data['breakeven_months']
        initial_cost = self.idea_data['initial_cost']
        
        # Base risk
        base_risk = BASE_FAILURE_RATE
        
        # Competition risk
        competition_risk = RISK_WEIGHTS['competition'][competition]
        
        # Team size risk
        if team_size < 2:
            team_risk = RISK_WEIGHTS['team_size']['small']
        elif team_size <= 5:
            team_risk = RISK_WEIGHTS['team_size']['medium']
        else:
            team_risk = RISK_WEIGHTS['team_size']['large']
        
        # Timing risk
        if breakeven_months < 18:
            timing_risk = RISK_WEIGHTS['timing']['fast']
        elif breakeven_months <= 36:
            timing_risk = RISK_WEIGHTS['timing']['medium']
        else:
            timing_risk = RISK_WEIGHTS['timing']['slow']
        
        # Funding adequacy risk
        funding_per_month = initial_cost / breakeven_months if breakeven_months > 0 else 0
        if funding_per_month < 5000:
            funding_risk = 0.10
        elif funding_per_month < 10000:
            funding_risk = 0.05
        else:
            funding_risk = 0.02
        
        # Total risk (capped at 95%)
        total_risk = min(0.95, base_risk + competition_risk + team_risk + 
                        timing_risk + funding_risk)
        
        # Success probability
        success_probability = 1 - total_risk
        
        return {
            'total_risk': total_risk,
            'success_probability': success_probability,
            'base_risk': base_risk,
            'competition_risk': competition_risk,
            'team_risk': team_risk,
            'timing_risk': timing_risk,
            'funding_risk': funding_risk,
            'risk_level': self._get_risk_level(total_risk)
        }
    
    def calculate_scalability(self):
        """
        Calculate scalability score (1-10)
        
        Returns:
            dict: Scalability analysis with score breakdown
        """
        revenue_model = self.idea_data['revenue_model']
        category = self.idea_data['category']
        market_size = self.idea_data['market_size']
        
        # Revenue model score
        revenue_score = SCALABILITY_SCORES['revenue_model'].get(revenue_model, 2)
        
        # Category score
        category_score = SCALABILITY_SCORES['category'].get(category, 1)
        
        # Market size score
        if market_size > 1000000:
            market_score = SCALABILITY_SCORES['market_size']['large']
        elif market_size > 100000:
            market_score = SCALABILITY_SCORES['market_size']['medium']
        else:
            market_score = SCALABILITY_SCORES['market_size']['small']
        
        # Additional factors
        network_effect_bonus = 1 if revenue_model in ['Marketplace', 'Social'] else 0
        tech_leverage_bonus = 1 if category in ['Tech/SaaS', 'AI/ML', 'Fintech'] else 0
        
        # Total scalability score (max 10)
        total_score = min(10, revenue_score + category_score + market_score + 
                         network_effect_bonus + tech_leverage_bonus)
        
        return {
            'total_score': total_score,
            'revenue_score': revenue_score,
            'category_score': category_score,
            'market_score': market_score,
            'bonus_points': network_effect_bonus + tech_leverage_bonus,
            'scalability_level': self._get_scalability_level(total_score)
        }
    
    def calculate_funding_needed(self):
        """
        Calculate estimated funding requirements
        
        Returns:
            dict: Funding analysis with breakdown
        """
        initial_cost = self.idea_data['initial_cost']
        competition = self.idea_data['competition']
        category = self.idea_data['category']
        breakeven_months = self.idea_data['breakeven_months']
        team_size = self.idea_data['team_size']
        
        # Base funding
        base_funding = initial_cost
        
        # Competition multiplier
        competition_mult = FUNDING_MULTIPLIERS['competition'][competition]
        
        # Category multiplier
        category_mult = FUNDING_MULTIPLIERS['category'].get(category, 1.0)
        
        # Runway multiplier (based on break-even timeline)
        runway_mult = breakeven_months / 12
        
        # Team size factor
        team_mult = 1 + (team_size * 0.1)  # 10% per team member
        
        # Total funding needed
        total_funding = (base_funding * competition_mult * category_mult * 
                        runway_mult * team_mult)
        
        # Breakdown by stage
        seed_funding = total_funding * 0.30
        series_a_projection = total_funding * 2.5 if total_funding > 100000 else 0
        
        # Monthly burn rate
        monthly_burn = total_funding / breakeven_months if breakeven_months > 0 else 0
        
        return {
            'total_funding_needed': total_funding,
            'seed_stage': seed_funding,
            'series_a_projection': series_a_projection,
            'monthly_burn_rate': monthly_burn,
            'runway_months': breakeven_months,
            'funding_adequacy': self._assess_funding_adequacy(total_funding, initial_cost)
        }
    
    def calculate_unit_economics(self):
        """
        Calculate unit economics (CAC, LTV, LTV/CAC ratio)
        
        Returns:
            dict: Unit economics metrics
        """
        revenue_model = self.idea_data['revenue_model']
        category = self.idea_data['category']
        market_size = self.idea_data['market_size']
        
        # Estimate CAC (assume mixed channel strategy)
        avg_cac = np.mean(list(CAC_BY_CHANNEL.values()))
        
        # Calculate LTV
        arpu_monthly = DEFAULT_ARPU / 12
        customer_lifetime_months = LTV_MULTIPLIERS.get(revenue_model, 12)
        churn_rate = CHURN_RATES.get(category, 0.07)
        
        # Adjusted lifetime based on churn
        adjusted_lifetime = min(customer_lifetime_months, 1 / churn_rate)
        ltv = arpu_monthly * adjusted_lifetime * (1 - churn_rate)
        
        # LTV/CAC ratio (3:1 is healthy)
        ltv_cac_ratio = ltv / avg_cac if avg_cac > 0 else 0
        
        # Payback period (months)
        payback_period = avg_cac / arpu_monthly if arpu_monthly > 0 else 999
        
        return {
            'cac': avg_cac,
            'ltv': ltv,
            'ltv_cac_ratio': ltv_cac_ratio,
            'payback_period': payback_period,
            'churn_rate': churn_rate * 100,
            'unit_economics_health': self._assess_unit_economics(ltv_cac_ratio)
        }
    
    def calculate_growth_projection(self, months=36):
        """
        Project growth over specified months
        
        Args:
            months (int): Number of months to project
            
        Returns:
            dict: Growth metrics and projections
        """
        scalability = self.calculate_scalability()
        risk = self.calculate_risk()
        
        # Determine growth rate based on scalability and risk
        if scalability['total_score'] >= 8 and risk['total_risk'] < 0.6:
            growth_rate = GROWTH_RATES['fast']
        elif scalability['total_score'] >= 6 and risk['total_risk'] < 0.7:
            growth_rate = GROWTH_RATES['medium']
        else:
            growth_rate = GROWTH_RATES['slow']
        
        # Project user growth
        initial_users = self.idea_data['market_size'] * MARKET_SHARE[self.idea_data['competition']]
        projected_users = []
        
        for month in range(months + 1):
            users = initial_users * ((1 + growth_rate) ** month)
            projected_users.append(users)
        
        # Project revenue growth
        profitability = self.calculate_profitability()
        monthly_revenue_start = profitability['annual_revenue'] / 12
        projected_revenue = []
        
        for month in range(months + 1):
            revenue = monthly_revenue_start * ((1 + growth_rate) ** month)
            projected_revenue.append(revenue)
        
        return {
            'growth_rate_monthly': growth_rate * 100,
            'projected_users': projected_users,
            'projected_revenue': projected_revenue,
            'users_at_month_12': projected_users[12] if len(projected_users) > 12 else 0,
            'users_at_month_36': projected_users[36] if len(projected_users) > 36 else 0,
            'revenue_at_month_12': projected_revenue[12] if len(projected_revenue) > 12 else 0,
            'revenue_at_month_36': projected_revenue[36] if len(projected_revenue) > 36 else 0
        }
    
    def get_full_assessment(self):
        """
        Calculate all metrics and return comprehensive assessment
        
        Returns:
            dict: Complete viability assessment
        """
        self.results['profitability'] = self.calculate_profitability()
        self.results['risk'] = self.calculate_risk()
        self.results['scalability'] = self.calculate_scalability()
        self.results['funding'] = self.calculate_funding_needed()
        self.results['unit_economics'] = self.calculate_unit_economics()
        self.results['growth_projection'] = self.calculate_growth_projection()
        self.results['overall_viability'] = self._calculate_overall_viability()
        
        return self.results
    
    def _calculate_overall_viability(self):
        """Calculate overall viability score (0-100)"""
        profit_score = min(100, (self.results['profitability']['roi'] + 100) / 2)
        risk_score = (1 - self.results['risk']['total_risk']) * 100
        scalability_score = self.results['scalability']['total_score'] * 10
        unit_econ_score = min(100, self.results['unit_economics']['ltv_cac_ratio'] * 33.33)
        
        overall = (profit_score * 0.3 + risk_score * 0.3 + 
                  scalability_score * 0.25 + unit_econ_score * 0.15)
        
        return {
            'score': overall,
            'grade': self._get_grade(overall),
            'recommendation': self._get_recommendation(overall)
        }
    
    def _get_risk_level(self, risk):
        """Convert risk percentage to level"""
        if risk < 0.5:
            return "Low"
        elif risk < 0.65:
            return "Moderate"
        elif risk < 0.75:
            return "High"
        else:
            return "Very High"
    
    def _get_scalability_level(self, score):
        """Convert scalability score to level"""
        if score >= 8:
            return "Excellent"
        elif score >= 6:
            return "Good"
        elif score >= 4:
            return "Moderate"
        else:
            return "Limited"
    
    def _assess_funding_adequacy(self, needed, available):
        """Assess if funding is adequate"""
        ratio = available / needed if needed > 0 else 0
        if ratio >= 1.0:
            return "Adequate"
        elif ratio >= 0.7:
            return "Moderate"
        else:
            return "Insufficient"
    
    def _assess_unit_economics(self, ratio):
        """Assess unit economics health"""
        if ratio >= 3.0:
            return "Excellent"
        elif ratio >= 2.0:
            return "Good"
        elif ratio >= 1.0:
            return "Breakeven"
        else:
            return "Unprofitable"
    
    def _get_grade(self, score):
        """Convert overall score to letter grade"""
        if score >= 85:
            return "A"
        elif score >= 70:
            return "B"
        elif score >= 55:
            return "C"
        elif score >= 40:
            return "D"
        else:
            return "F"
    
    def _get_recommendation(self, score):
        """Provide recommendation based on score"""
        if score >= 75:
            return "Strong potential - proceed with development"
        elif score >= 60:
            return "Promising - address key risk factors before launch"
        elif score >= 45:
            return "Moderate potential - significant optimization needed"
        else:
            return "High risk - consider pivot or major changes"
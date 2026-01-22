import pytest
from calculator import ViabilityCalculator
from config import *

class TestViabilityCalculator:
    
    @pytest.fixture
    def sample_idea_data(self):
        return {
            'idea': 'AI-powered task manager',
            'category': 'Tech/SaaS',
            'market_size': 100000,
            'initial_cost': 50000,
            'revenue_model': 'Subscription',
            'competition': 'Medium',
            'team_size': 3,
            'breakeven_months': 18
        }
    
    def test_calculate_profitability(self, sample_idea_data):
        calc = ViabilityCalculator(sample_idea_data)
        result = calc.calculate_profitability()
        
        assert 'annual_revenue' in result
        assert 'net_profit' in result
        assert result['annual_revenue'] > 0
        assert isinstance(result['roi'], (int, float))
    
    def test_calculate_risk(self, sample_idea_data):
        calc = ViabilityCalculator(sample_idea_data)
        result = calc.calculate_risk()
        
        assert 'total_risk' in result
        assert 0 <= result['total_risk'] <= 1
        assert result['risk_level'] in ['Low', 'Moderate', 'High', 'Very High']
    
    def test_calculate_scalability(self, sample_idea_data):
        calc = ViabilityCalculator(sample_idea_data)
        result = calc.calculate_scalability()
        
        assert 'total_score' in result
        assert 1 <= result['total_score'] <= 10
        assert result['scalability_level'] in ['Limited', 'Moderate', 'Good', 'Excellent']
    
    def test_calculate_funding_needed(self, sample_idea_data):
        calc = ViabilityCalculator(sample_idea_data)
        result = calc.calculate_funding_needed()
        
        assert result['total_funding_needed'] > 0
        assert result['monthly_burn_rate'] > 0
    
    def test_unit_economics(self, sample_idea_data):
        calc = ViabilityCalculator(sample_idea_data)
        result = calc.calculate_unit_economics()
        
        assert result['cac'] > 0
        assert result['ltv'] > 0
        assert result['ltv_cac_ratio'] >= 0
    
    def test_edge_case_zero_market(self):
        data = {
            'idea': 'Test',
            'category': 'Tech/SaaS',
            'market_size': 0,
            'initial_cost': 10000,
            'revenue_model': 'Subscription',
            'competition': 'Low',
            'team_size': 1,
            'breakeven_months': 12
        }
        calc = ViabilityCalculator(data)
        result = calc.calculate_profitability()
        
        assert result['annual_revenue'] == 0
    
    def test_high_competition_impact(self, sample_idea_data):
        sample_idea_data['competition'] = 'Very High'
        calc = ViabilityCalculator(sample_idea_data)
        risk_result = calc.calculate_risk()
        
        assert risk_result['total_risk'] > 0.65
    
    def test_full_assessment(self, sample_idea_data):
        calc = ViabilityCalculator(sample_idea_data)
        results = calc.get_full_assessment()
        
        assert 'profitability' in results
        assert 'risk' in results
        assert 'scalability' in results
        assert 'funding' in results
        assert 'overall_viability' in results
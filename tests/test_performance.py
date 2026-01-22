import pytest
import time
from calculator import ViabilityCalculator

class TestPerformance:
    
    @pytest.fixture
    def sample_data(self):
        return {
            'idea': 'Test idea',
            'category': 'Tech/SaaS',
            'market_size': 100000,
            'initial_cost': 50000,
            'revenue_model': 'Subscription',
            'competition': 'Medium',
            'team_size': 3,
            'breakeven_months': 18
        }
    
    def test_calculation_performance(self, sample_data):
        start = time.time()
        
        calc = ViabilityCalculator(sample_data)
        results = calc.get_full_assessment()
        
        end = time.time()
        execution_time = end - start
        
        # Should complete in under 1 second
        assert execution_time < 1.0
    
    def test_bulk_calculations(self, sample_data):
        start = time.time()
        
        for i in range(100):
            calc = ViabilityCalculator(sample_data)
            calc.get_full_assessment()
        
        end = time.time()
        avg_time = (end - start) / 100
        
        # Average should be under 100ms
        assert avg_time < 0.1
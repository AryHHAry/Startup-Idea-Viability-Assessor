import pytest
from calculator import ViabilityCalculator
from validators import InputValidator
from utils import export_to_json, generate_summary_report

class TestIntegration:
    
    @pytest.fixture
    def complete_workflow_data(self):
        return {
            'idea': 'AI-powered productivity tool for remote teams',
            'category': 'Tech/SaaS',
            'market_size': 250000,
            'initial_cost': 75000,
            'revenue_model': 'Subscription',
            'competition': 'High',
            'team_size': 5,
            'breakeven_months': 24
        }
    
    def test_complete_assessment_workflow(self, complete_workflow_data):
        # Step 1: Validate inputs
        valid, messages = InputValidator.validate_all_inputs(complete_workflow_data)
        assert valid == True
        
        # Step 2: Calculate viability
        calc = ViabilityCalculator(complete_workflow_data)
        results = calc.get_full_assessment()
        
        # Step 3: Verify all components
        assert 'profitability' in results
        assert 'risk' in results
        assert 'scalability' in results
        assert 'funding' in results
        assert 'unit_economics' in results
        assert 'growth_projection' in results
        assert 'overall_viability' in results
        
        # Step 4: Export results
        json_str, filename = export_to_json(results)
        assert len(json_str) > 0
        
        # Step 5: Generate report
        report = generate_summary_report(results, complete_workflow_data)
        assert 'STARTUP IDEA VIABILITY ASSESSMENT REPORT' in report
    
    def test_scenario_comparison(self, complete_workflow_data):
        # Baseline calculation
        calc1 = ViabilityCalculator(complete_workflow_data)
        baseline = calc1.get_full_assessment()
        
        # Modified scenario
        scenario_data = complete_workflow_data.copy()
        scenario_data['market_size'] = 500000  # Double market size
        calc2 = ViabilityCalculator(scenario_data)
        scenario = calc2.get_full_assessment()
        
        # Verify scenario has higher revenue
        assert scenario['profitability']['annual_revenue'] > baseline['profitability']['annual_revenue']
    
    def test_optimization_suggestions_generation(self, complete_workflow_data):
        calc = ViabilityCalculator(complete_workflow_data)
        results = calc.get_full_assessment()
        
        suggestions = get_optimization_suggestions(results, complete_workflow_data)
        assert isinstance(suggestions, list)
        assert len(suggestions) > 0
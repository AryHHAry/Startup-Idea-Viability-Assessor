import pytest
from validators import InputValidator, DataQualityChecker

class TestInputValidator:
    
    def test_validate_idea_description_valid(self):
        valid, msg = InputValidator.validate_idea_description("This is a valid startup idea")
        assert valid == True
    
    def test_validate_idea_description_too_short(self):
        valid, msg = InputValidator.validate_idea_description("Short")
        assert valid == False
        assert "at least 10 characters" in msg
    
    def test_validate_idea_description_too_long(self):
        long_text = "x" * 1001
        valid, msg = InputValidator.validate_idea_description(long_text)
        assert valid == False
    
    def test_validate_email_valid(self):
        valid, msg = InputValidator.validate_email("test@example.com")
        assert valid == True
    
    def test_validate_email_invalid(self):
        valid, msg = InputValidator.validate_email("invalid-email")
        assert valid == False
    
    def test_validate_market_size_valid(self):
        valid, msg = InputValidator.validate_market_size(50000)
        assert valid == True
    
    def test_validate_market_size_too_small(self):
        valid, msg = InputValidator.validate_market_size(5000)
        assert valid == False
    
    def test_validate_initial_cost_valid(self):
        valid, msg = InputValidator.validate_initial_cost(25000)
        assert valid == True
    
    def test_validate_initial_cost_too_low(self):
        valid, msg = InputValidator.validate_initial_cost(500)
        assert valid == False
    
    def test_validate_team_size_warning(self):
        valid, msg = InputValidator.validate_team_size(1)
        assert valid == True
        assert "Warning" in msg
    
    def test_validate_all_inputs(self):
        data = {
            'idea': 'Valid startup idea description',
            'market_size': 100000,
            'initial_cost': 50000,
            'team_size': 3,
            'breakeven_months': 18
        }
        valid, messages = InputValidator.validate_all_inputs(data)
        assert valid == True

class TestDataQualityChecker:
    
    def test_check_data_consistency(self):
        idea_data = {
            'team_size': 3,
            'market_size': 100000
        }
        results = {
            'profitability': {'net_profit': -150000, 'market_share': 3},
            'funding': {'monthly_burn_rate': 20000, 'total_funding_needed': 100000}
        }
        flags = DataQualityChecker.check_data_consistency(idea_data, results)
        assert len(flags) > 0
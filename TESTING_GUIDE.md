# Testing Guide - Startup Idea Viability Assessor

## Overview

This guide covers testing strategies, test cases, and quality assurance procedures for the Startup Idea Viability Assessor.

## Testing Strategy

### 1. Unit Testing
Test individual functions and methods in isolation.

### 2. Integration Testing
Test interaction between different modules.

### 3. End-to-End Testing
Test complete user workflows.

### 4. Performance Testing
Test application under load.

## Setting Up Testing Environment

### Install Testing Dependencies
```bash
pip install pytest pytest-cov pytest-mock
pip install selenium  # For E2E testing
pip install locust  # For load testing
```

### Project Structure
```
tests/
├── __init__.py
├── test_calculator.py
├── test_validators.py
├── test_utils.py
├── test_integration.py
└── test_e2e.py
```

## Unit Tests

### Test Calculator Module
```python
# tests/test_calculator.py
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
```

### Test Validators Module
```python
# tests/test_validators.py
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
```

### Test Utils Module
```python
# tests/test_utils.py
import pytest
from utils import *

class TestUtilityFunctions:
    
    def test_format_currency_millions(self):
        assert format_currency(1500000) == "$1.50M"
    
    def test_format_currency_thousands(self):
        assert format_currency(5500) == "$5.5K"
    
    def test_format_currency_small(self):
        assert format_currency(500) == "$500"
    
    def test_format_percentage(self):
        assert format_percentage(45.67) == "45.7%"
    
    def test_format_number_billions(self):
        assert format_number(1500000000) == "1.50B"
    
    def test_flatten_dict(self):
        nested = {
            'a': 1,
            'b': {
                'c': 2,
                'd': {
                    'e': 3
                }
            }
        }
        flat = flatten_dict(nested)
        assert 'a' in flat
        assert 'b_c' in flat
        assert 'b_d_e' in flat
    
    def test_export_to_json(self):
        data = {'test': 'value'}
        json_str, filename = export_to_json(data)
        assert 'timestamp' in json_str
        assert 'version' in json_str
    
    def test_sanitize_filename(self):
        dirty = "file<name>:with/invalid*chars"
        clean = sanitize_filename(dirty)
        assert '<' not in clean
        assert '>' not in clean
        assert ':' not in clean
```

## Integration Tests
```python
# tests/test_integration.py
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
```

## End-to-End Tests
```python
# tests/test_e2e.py
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

@pytest.fixture
def browser():
    driver = webdriver.Chrome()
    driver.get("http://localhost:8501")
    yield driver
    driver.quit()

class TestE2EUserFlow:
    
    def test_complete_user_journey(self, browser):
        # Wait for app to load
        time.sleep(3)
        
        # Fill out form (Note: Streamlit testing is limited)
        # This is a simplified example
        
        # Verify page loaded
        assert "Startup Idea Viability Assessor" in browser.page_source
    
    def test_language_switch(self, browser):
        time.sleep(2)
        # Test language switching functionality
        assert browser.page_source is not None
```

## Performance Tests
```python
# tests/test_performance.py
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
```

## Load Testing with Locust
```python
# locustfile.py
from locust import HttpUser, task, between

class ViabilityAssessorUser(HttpUser):
    wait_time = between(1, 3)
    
    @task
    def assess_idea(self):
        # Simulate user assessment
        self.client.get("/")
```

## Running Tests

### Run All Tests
```bash
pytest tests/
```

### Run with Coverage
```bash
pytest --cov=. --cov-report=html tests/
```

### Run Specific Test File
```bash
pytest tests/test_calculator.py
```

### Run with Verbose Output
```bash
pytest -v tests/
```

### Run Performance Tests Only
```bash
pytest tests/test_performance.py -v
```

### Run Load Tests
```bash
locust -f locustfile.py --host=http://localhost:8501
```

## Test Coverage Goals

- **Unit Tests**: >80% code coverage
- **Integration Tests**: All major workflows
- **E2E Tests**: Critical user paths
- **Performance Tests**: All calculation functions

## Continuous Testing

### Pre-commit Hook
Create `.git/hooks/pre-commit`:
```bash
#!/bin/bash
pytest tests/
if [ $? -ne 0 ]; then
    echo "Tests failed. Commit aborted."
    exit 1
fi
```

### CI/CD Integration
```yaml
# .github/workflows/test.yml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: 3.9
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
          pip install pytest pytest-cov
      - name: Run tests
        run: pytest --cov=. tests/
```

## Manual Testing Checklist

### Functionality Testing
- [ ] All inputs accept valid values
- [ ] Calculations produce reasonable results
- [ ] Visualizations render correctly
- [ ] Export functions work
- [ ] Language switching works
- [ ] Scenario simulation updates in real-time

### UI/UX Testing
- [ ] Responsive on mobile devices
- [ ] Responsive on tablets
- [ ] Responsive on desktop
- [ ] All buttons clickable
- [ ] Forms validate properly
- [ ] Error messages display correctly

### Browser Compatibility
- [ ] Chrome (latest)
- [ ] Firefox (latest)
- [ ] Safari (latest)
- [ ] Edge (latest)

### Accessibility Testing
- [ ] Screen reader compatible
- [ ] Keyboard navigation works
- [ ] Color contrast sufficient
- [ ] ARIA labels present

## Bug Reporting Template
```markdown
## Bug Report

**Description**: Brief description of the bug

**Steps to Reproduce**:
1. Step 1
2. Step 2
3. Step 3

**Expected Behavior**: What should happen

**Actual Behavior**: What actually happens

**Environment**:
- Browser: 
- OS: 
- Version: 

**Screenshots**: (if applicable)

**Additional Context**: Any other relevant information
```

## Test Data

### Valid Test Cases
```python
VALID_TEST_CASES = [
    {
        'name': 'Small SaaS Startup',
        'data': {
            'idea': 'Project management for freelancers',
            'category': 'Tech/SaaS',
            'market_size': 50000,
            'initial_cost': 25000,
            'revenue_model': 'Subscription',
            'competition': 'Medium',
            'team_size': 2,
            'breakeven_months': 12
        }
    },
    {
        'name': 'Large E-commerce',
        'data': {
            'idea': 'Sustainable fashion marketplace',
            'category': 'E-commerce',
            'market_size': 1000000,
            'initial_cost': 150000,
            'revenue_model': 'Transaction Fee',
            'competition': 'High',
            'team_size': 10,
            'breakeven_months': 24
        }
    }
]
```

### Edge Cases
```python
EDGE_TEST_CASES = [
    {'name': 'Minimum Values', 'market_size': 10000, 'initial_cost': 1000},
    {'name': 'Maximum Values', 'market_size': 10000000, 'initial_cost': 10000000},
    {'name': 'Zero Profit Scenario', 'market_size': 10000, 'initial_cost': 500000}
]
```

---
Last Updated: January 2026
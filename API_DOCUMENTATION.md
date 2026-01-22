# API Documentation - Startup Idea Viability Assessor

## Overview

This document describes the internal API structure and future external API endpoints for the Startup Idea Viability Assessor.

**Current Status**: Internal APIs only (v1.0.0)  
**Future**: External REST API (v1.2.0+)

## Internal API Reference

### ViabilityCalculator Class

Main calculation engine for startup viability assessment.

#### Constructor
```python
from calculator import ViabilityCalculator

calculator = ViabilityCalculator(idea_data)
```

**Parameters**:
- `idea_data` (dict): Dictionary containing startup parameters

**Required Fields**:
```python
{
    'idea': str,  # Idea description (min 10 chars)
    'category': str,  # Category (Tech/SaaS, E-commerce, etc.)
    'market_size': int,  # Target market size (users)
    'initial_cost': float,  # Initial investment ($)
    'revenue_model': str,  # Revenue model
    'competition': str,  # Competition level (Low/Medium/High/Very High)
    'team_size': int,  # Number of team members
    'breakeven_months': int  # Expected break-even timeline
}
```

#### Methods

##### calculate_profitability()

Calculate profitability metrics.
```python
result = calculator.calculate_profitability()
```

**Returns**:
```python
{
    'annual_revenue': float,
    'adjusted_costs': float,
    'net_profit': float,
    'profit_margin': float,  # Percentage
    'roi': float,  # Percentage
    'market_share': float,  # Percentage
    'breakeven_months': float
}
```

##### calculate_risk()

Calculate failure risk based on multiple factors.
```python
result = calculator.calculate_risk()
```

**Returns**:
```python
{
    'total_risk': float,  # 0-1 (0% - 100%)
    'success_probability': float,  # 0-1
    'base_risk': float,
    'competition_risk': float,
    'team_risk': float,
    'timing_risk': float,
    'funding_risk': float,
    'risk_level': str  # Low/Moderate/High/Very High
}
```

##### calculate_scalability()

Calculate scalability score (1-10).
```python
result = calculator.calculate_scalability()
```

**Returns**:
```python
{
    'total_score': int,  # 1-10
    'revenue_score': int,
    'category_score': int,
    'market_score': int,
    'bonus_points': int,
    'scalability_level': str  # Limited/Moderate/Good/Excellent
}
```

##### calculate_funding_needed()

Calculate estimated funding requirements.
```python
result = calculator.calculate_funding_needed()
```

**Returns**:
```python
{
    'total_funding_needed': float,
    'seed_stage': float,
    'series_a_projection': float,
    'monthly_burn_rate': float,
    'runway_months': float,
    'funding_adequacy': str  # Insufficient/Moderate/Adequate
}
```

##### calculate_unit_economics()

Calculate unit economics metrics.
```python
result = calculator.calculate_unit_economics()
```

**Returns**:
```python
{
    'cac': float,  # Customer Acquisition Cost
    'ltv': float,  # Lifetime Value
    'ltv_cac_ratio': float,
    'payback_period': float,  # Months
    'churn_rate': float,  # Percentage
    'unit_economics_health': str  # Unprofitable/Breakeven/Good/Excellent
}
```

##### calculate_growth_projection(months=36)

Project growth over specified timeline.
```python
result = calculator.calculate_growth_projection(months=36)
```

**Parameters**:
- `months` (int): Number of months to project (default: 36)

**Returns**:
```python
{
    'growth_rate_monthly': float,  # Percentage
    'projected_users': list,  # List of user counts by month
    'projected_revenue': list,  # List of revenue by month
    'users_at_month_12': float,
    'users_at_month_36': float,
    'revenue_at_month_12': float,
    'revenue_at_month_36': float
}
```

##### get_full_assessment()

Calculate all metrics and return comprehensive assessment.
```python
results = calculator.get_full_assessment()
```

**Returns**:
```python
{
    'profitability': dict,  # From calculate_profitability()
    'risk': dict,  # From calculate_risk()
    'scalability': dict,  # From calculate_scalability()
    'funding': dict,  # From calculate_funding_needed()
    'unit_economics': dict,  # From calculate_unit_economics()
    'growth_projection': dict,  # From calculate_growth_projection()
    'overall_viability': {
        'score': float,  # 0-100
        'grade': str,  # A/B/C/D/F
        'recommendation': str
    }
}
```

### InputValidator Class

Validate user inputs.
```python
from validators import InputValidator

# Validate single field
valid, message = InputValidator.validate_market_size(100000)

# Validate all inputs
valid, messages = InputValidator.validate_all_inputs(idea_data)
```

#### Methods

- `validate_idea_description(idea)` → (bool, str)
- `validate_email(email)` → (bool, str)
- `validate_market_size(market_size)` → (bool, str)
- `validate_initial_cost(cost)` → (bool, str)
- `validate_team_size(team_size)` → (bool, str)
- `validate_breakeven_months(months)` → (bool, str)
- `validate_all_inputs(idea_data)` → (bool, list)

### Utility Functions
```python
from utils import *

# Formatting
formatted = format_currency(1500000)  # "$1.50M"
formatted = format_percentage(45.67)  # "45.7%"
formatted = format_number(1500000)  # "1.50M"

# Export
json_str, filename = export_to_json(data)
df, filename = export_to_csv(results)
report = generate_summary_report(results, idea_data)

# Analysis
suggestions = get_optimization_suggestions(results, idea_data)
comparison = compare_with_benchmark(results, 'Airbnb (Early Stage)', benchmarks)
```

## Future External REST API (v1.2.0+)

### Base URL
```
https://api.viabilityassessor.com/v1
```

### Authentication
```http
Authorization: Bearer YOUR_API_KEY
```

### Endpoints

#### POST /assess

Calculate viability assessment.

**Request**:
```http
POST /v1/assess
Content-Type: application/json
Authorization: Bearer YOUR_API_KEY

{
  "idea": "AI-powered task management",
  "category": "Tech/SaaS",
  "market_size": 100000,
  "initial_cost": 50000,
  "revenue_model": "Subscription",
  "competition": "Medium",
  "team_size": 3,
  "breakeven_months": 18
}
```

**Response** (200 OK):
```json
{
  "success": true,
  "data": {
    "viability_score": 72.5,
    "viability_grade": "B",
    "profitability": -25000,
    "risk_percentage": 68.5,
    "scalability_score": 8,
    "recommendation": "Promising - address key risk factors before launch"
  },
  "timestamp": "2026-01-22T10:30:00Z",
  "request_id": "req_abc123"
}
```

#### POST /assess/full

Get comprehensive assessment with all metrics.

**Request**:
```http
POST /v1/assess/full
Content-Type: application/json
Authorization: Bearer YOUR_API_KEY

{
  "idea": "AI-powered task management",
  "category": "Tech/SaaS",
  "market_size": 100000,
  "initial_cost": 50000,
  "revenue_model": "Subscription",
  "competition": "Medium",
  "team_size": 3,
  "breakeven_months": 18
}
```

**Response** (200 OK):
```json
{
  "success": true,
  "data": {
    "overall_viability": {
      "score": 72.5,
      "grade": "B",
      "recommendation": "Promising - address key risk factors"
    },
    "profitability": {
      "annual_revenue": 225000,
      "adjusted_costs": 250000,
      "net_profit": -25000,
      "profit_margin": -11.1,
      "roi": -10.0,
      "market_share": 3.0,
      "breakeven_months": 18.5
    },
    "risk": {
      "total_risk": 0.685,
      "success_probability": 0.315,
      "risk_level": "Moderate",
      "breakdown": {
        "base_risk": 0.65,
        "competition_risk": 0.05,
        "team_risk": 0.05,
        "timing_risk": 0.05,
        "funding_risk": 0.05
      }
    },
    "scalability": {
      "total_score": 8,
      "scalability_level": "Excellent",
      "breakdown": {
        "revenue_score": 4,
        "category_score": 3,
        "market_score": 1,
        "bonus_points": 0
      }
    },
    "funding": {
      "total_funding_needed": 90000,
      "seed_stage": 27000,
      "series_a_projection": 225000,
      "monthly_burn_rate": 5000,
      "runway_months": 18,
      "funding_adequacy": "Moderate"
    },
    "unit_economics": {
      "cac": 75,
      "ltv": 1800,
      "ltv_cac_ratio": 24.0,
      "payback_period": 18,
      "churn_rate": 5.0,
      "unit_economics_health": "Excellent"
    },
    "growth_projection": {
      "growth_rate_monthly": 10.0,
      "users_at_month_12": 9471,
      "users_at_month_36": 88558,
      "revenue_at_month_12": 23677,
      "revenue_at_month_36": 221395
    }
  },
  "metadata": {
    "timestamp": "2026-01-22T10:30:00Z",
    "request_id": "req_abc123",
    "version": "1.2.0",
    "processing_time_ms": 145
  }
}
```

#### POST /scenario

Run scenario simulation.

**Request**:
```http
POST /v1/scenario
Content-Type: application/json
Authorization: Bearer YOUR_API_KEY

{
  "baseline": {
    "idea": "AI-powered task management",
    "category": "Tech/SaaS",
    "market_size": 100000,
    "initial_cost": 50000,
    "revenue_model": "Subscription",
    "competition": "Medium",
    "team_size": 3,
    "breakeven_months": 18
  },
  "scenarios": [
    {
      "name": "Optimistic",
      "changes": {
        "market_size": 200000,
        "competition": "Low"
      }
    },
    {
      "name": "Pessimistic",
      "changes": {
        "market_size": 50000,
        "competition": "Very High"
      }
    }
  ]
}
```

**Response** (200 OK):
```json
{
  "success": true,
  "data": {
    "baseline": {
      "viability_score": 72.5,
      "net_profit": -25000,
      "total_risk": 0.685
    },
    "scenarios": [
      {
        "name": "Optimistic",
        "viability_score": 85.2,
        "net_profit": 125000,
        "total_risk": 0.55,
        "delta": {
          "viability_score": 12.7,
          "net_profit": 150000,
          "total_risk": -0.135
        }
      },
      {
        "name": "Pessimistic",
        "viability_score": 45.8,
        "net_profit": -125000,
        "total_risk": 0.82,
        "delta": {
          "viability_score": -26.7,
          "net_profit": -100000,
          "total_risk": 0.135
        }
      }
    ]
  },
  "timestamp": "2026-01-22T10:30:00Z"
}
```

#### GET /benchmarks

Get benchmark data for comparison.

**Request**:
```http
GET /v1/benchmarks?category=Tech/SaaS
Authorization: Bearer YOUR_API_KEY
```

**Response** (200 OK):
```json
{
  "success": true,
  "data": {
    "benchmarks": [
      {
        "name": "Airbnb (2010)",
        "risk": 0.75,
        "scalability": 9,
        "market_size": 500000,
        "initial_funding": 600000,
        "breakeven_months": 36,
        "description": "Hospitality marketplace disruption"
      },
      {
        "name": "Dropbox (2008)",
        "risk": 0.68,
        "scalability": 8,
        "market_size": 200000,
        "initial_funding": 1200000,
        "breakeven_months": 24,
        "description": "Cloud storage pioneer"
      }
    ],
    "count": 2
  }
}
```

#### POST /optimize

Get optimization suggestions.

**Request**:
```http
POST /v1/optimize
Content-Type: application/json
Authorization: Bearer YOUR_API_KEY

{
  "idea": "AI-powered task management",
  "category": "Tech/SaaS",
  "market_size": 100000,
  "initial_cost": 50000,
  "revenue_model": "Subscription",
  "competition": "Medium",
  "team_size": 3,
  "breakeven_months": 18,
  "optimization_goal": "maximize_viability"
}
```

**Response** (200 OK):
```json
{
  "success": true,
  "data": {
    "current_score": 72.5,
    "optimized_score": 85.3,
    "suggestions": [
      {
        "priority": "HIGH",
        "category": "Unit Economics",
        "suggestion": "Improve LTV/CAC ratio through better retention",
        "impact": "Target 3:1 ratio for sustainable growth",
        "estimated_improvement": 8.5
      },
      {
        "priority": "MEDIUM",
        "category": "Team",
        "suggestion": "Expand team to 5 members for better execution",
        "impact": "Could reduce risk by 5-8%",
        "estimated_improvement": 4.3
      }
    ],
    "optimal_configuration": {
      "market_size": 150000,
      "team_size": 5,
      "breakeven_months": 20,
      "expected_viability_score": 85.3
    }
  }
}
```

#### POST /export

Export assessment report.

**Request**:
```http
POST /v1/export
Content-Type: application/json
Authorization: Bearer YOUR_API_KEY

{
  "assessment_id": "assess_abc123",
  "format": "pdf",
  "include_charts": true
}
```

**Response** (200 OK):
```json
{
  "success": true,
  "data": {
    "download_url": "https://api.viabilityassessor.com/downloads/report_abc123.pdf",
    "expires_at": "2026-01-23T10:30:00Z",
    "file_size_bytes": 524288,
    "format": "pdf"
  }
}
```

#### GET /usage

Get API usage statistics.

**Request**:
```http
GET /v1/usage
Authorization: Bearer YOUR_API_KEY
```

**Response** (200 OK):
```json
{
  "success": true,
  "data": {
    "period": "2026-01",
    "total_requests": 1250,
    "requests_remaining": 8750,
    "quota_limit": 10000,
    "quota_reset_at": "2026-02-01T00:00:00Z",
    "breakdown": {
      "assess": 800,
      "assess_full": 300,
      "scenario": 100,
      "optimize": 50
    }
  }
}
```

### Error Responses

#### 400 Bad Request
```json
{
  "success": false,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Invalid input parameters",
    "details": [
      {
        "field": "market_size",
        "issue": "Must be at least 10000"
      }
    ]
  },
  "timestamp": "2026-01-22T10:30:00Z"
}
```

#### 401 Unauthorized
```json
{
  "success": false,
  "error": {
    "code": "UNAUTHORIZED",
    "message": "Invalid or missing API key"
  }
}
```

#### 429 Too Many Requests
```json
{
  "success": false,
  "error": {
    "code": "RATE_LIMIT_EXCEEDED",
    "message": "API rate limit exceeded",
    "retry_after": 3600
  }
}
```

#### 500 Internal Server Error
```json
{
  "success": false,
  "error": {
    "code": "INTERNAL_ERROR",
    "message": "An unexpected error occurred",
    "request_id": "req_abc123"
  }
}
```

### Rate Limits

| Plan | Requests/Hour | Requests/Day | Requests/Month |
|------|---------------|--------------|----------------|
| Free | 10 | 100 | 1,000 |
| Basic | 100 | 1,000 | 10,000 |
| Pro | 1,000 | 10,000 | 100,000 |
| Enterprise | Custom | Custom | Custom |

### SDKs (Planned)

#### Python SDK
```python
from viability_assessor import Client

client = Client(api_key="your_api_key")

# Simple assessment
result = client.assess({
    "idea": "AI task manager",
    "category": "Tech/SaaS",
    "market_size": 100000,
    # ... other parameters
})

print(f"Viability Score: {result.viability_score}")
print(f"Grade: {result.grade}")

# Full assessment
full_result = client.assess_full(idea_data)

# Scenario simulation
scenarios = client.run_scenarios(
    baseline=idea_data,
    scenarios=[
        {"name": "Optimistic", "changes": {"market_size": 200000}},
        {"name": "Pessimistic", "changes": {"market_size": 50000}}
    ]
)

# Export report
report_url = client.export_report(
    assessment_id=result.id,
    format="pdf"
)
```

#### JavaScript/Node.js SDK
```javascript
const ViabilityAssessor = require('viability-assessor');

const client = new ViabilityAssessor({
  apiKey: 'your_api_key'
});

// Simple assessment
const result = await client.assess({
  idea: "AI task manager",
  category: "Tech/SaaS",
  marketSize: 100000,
  // ... other parameters
});

console.log(`Viability Score: ${result.viabilityScore}`);
console.log(`Grade: ${result.grade}`);

// Full assessment
const fullResult = await client.assessFull(ideaData);

// Scenario simulation
const scenarios = await client.runScenarios({
  baseline: ideaData,
  scenarios: [
    { name: "Optimistic", changes: { marketSize: 200000 } },
    { name: "Pessimistic", changes: { marketSize: 50000 } }
  ]
});
```

### Webhooks (Future)

Register webhooks to receive notifications.
```http
POST /v1/webhooks
Content-Type: application/json
Authorization: Bearer YOUR_API_KEY

{
  "url": "https://your-app.com/webhooks/viability",
  "events": ["assessment.completed", "report.generated"],
  "secret": "webhook_secret_key"
}
```

**Webhook Payload**:
```json
{
  "event": "assessment.completed",
  "timestamp": "2026-01-22T10:30:00Z",
  "data": {
    "assessment_id": "assess_abc123",
    "viability_score": 72.5,
    "grade": "B"
  },
  "signature": "sha256_signature_here"
}
```

### API Changelog

#### v1.2.0 (Planned Q2 2026)
- Initial public API release
- Basic assessment endpoints
- Scenario simulation
- Benchmark data access

#### v1.3.0 (Planned Q3 2026)
- Optimization endpoints
- Export functionality
- Webhook support
- Batch processing

#### v2.0.0 (Planned Q4 2026)
- AI-powered suggestions
- Market data integration
- Real-time updates
- Advanced analytics

### Support

**API Documentation**: https://docs.viabilityassessor.com  
**Status Page**: https://status.viabilityassessor.com  
**Support Email**: aryhharyanto@proton.me

---
Last Updated: January 2026  
API Version: 1.0.0 (Internal Only)
# from locust import HttpUser, task, between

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
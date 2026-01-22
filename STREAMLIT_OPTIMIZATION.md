# Streamlit Performance Optimization Guide

## Caching Strategies

### Data Caching
```python
@st.cache_data(ttl=3600)  # Cache for 1 hour
def load_benchmark_data():
    """Cache static benchmark data"""
    from config import BENCHMARKS
    return BENCHMARKS

@st.cache_data
def calculate_assessment(idea_data):
    """Cache calculation results"""
    from calculator import ViabilityCalculator
    calc = ViabilityCalculator(idea_data)
    return calc.get_full_assessment()
```

### Resource Caching
```python
@st.cache_resource
def load_large_model():
    """Cache ML models or large objects"""
    # Load once, reuse across sessions
    return model
```

### Clear Cache
```python
# Add cache clear button
if st.button("Clear Cache"):
    st.cache_data.clear()
    st.cache_resource.clear()
    st.success("Cache cleared!")
```

## Memory Optimization

### Lazy Loading
```python
# Don't load all data at once
def load_data_on_demand(category):
    if category == "Tech/SaaS":
        return load_tech_benchmarks()
    elif category == "E-commerce":
        return load_ecommerce_benchmarks()
```

### Session State Management
```python
# Initialize only what's needed
if 'results' not in st.session_state:
    st.session_state.results = None

# Clear when done
if st.button("Reset"):
    for key in list(st.session_state.keys()):
        del st.session_state[key]
```

## UI Performance

### Progressive Loading
```python
# Show UI immediately, load data in background
placeholder = st.empty()
placeholder.info("Loading...")

data = load_data()

placeholder.empty()  # Clear loading message
st.write(data)
```

### Pagination
```python
# For large datasets
page_size = 10
page = st.number_input('Page', min_value=1, max_value=total_pages)
start = (page - 1) * page_size
end = start + page_size

st.dataframe(data[start:end])
```

## Network Optimization

### Reduce API Calls
```python
# Batch requests
@st.cache_data(ttl=600)
def batch_api_call(queries):
    return [call_api(q) for q in queries]
```

### Compress Data
```python
import gzip
import json

def compress_export(data):
    json_str = json.dumps(data)
    compressed = gzip.compress(json_str.encode())
    return compressed
```

## Monitoring Performance

### Add Timing
```python
import time

start = time.time()
result = expensive_operation()
end = time.time()

if end - start > 1.0:
    st.warning(f"Slow operation: {end - start:.2f}s")
```

### Resource Usage
```python
import psutil

def show_resource_usage():
    cpu = psutil.cpu_percent()
    memory = psutil.virtual_memory().percent
    
    st.sidebar.metric("CPU", f"{cpu}%")
    st.sidebar.metric("Memory", f"{memory}%")
```

---
Last Updated: January 2026
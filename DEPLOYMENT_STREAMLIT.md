# Streamlit Cloud Deployment Guide

## Quick Deploy to Streamlit Cloud

### Prerequisites
- GitHub account
- Streamlit Cloud account (free at https://share.streamlit.io)
- Repository pushed to GitHub

### Step-by-Step Deployment

#### 1. Prepare Repository

Ensure your repository has these files:
```
startup-viability-assessor/
├── app.py
├── requirements.txt
├── README.md
├── .streamlit/
│   └── config.toml
├── calculator.py
├── validators.py
├── utils.py
├── config.py
└── (other files)
```

#### 2. Push to GitHub
```bash
# Initialize git (if not already)
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit - Startup Viability Assessor"

# Add remote
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git

# Push
git push -u origin main
```

#### 3. Deploy on Streamlit Cloud

1. Go to https://share.streamlit.io
2. Click "New app"
3. Select your GitHub repository
4. Configure:
   - **Repository**: your-username/startup-viability-assessor
   - **Branch**: main
   - **Main file path**: app.py
5. Click "Deploy"

#### 4. Access Your App

Your app will be available at:
```
https://your-username-startup-viability-assessor.streamlit.app
```

### Configuration

#### Environment Variables (Secrets)

For sensitive data, use Streamlit secrets:

1. In Streamlit Cloud dashboard, go to app settings
2. Click "Secrets"
3. Add your secrets in TOML format:
```toml
# Example secrets
[api]
market_data_key = "your_key_here"

[database]
connection_string = "postgresql://..."
```

Access in code:
```python
import streamlit as st

api_key = st.secrets["api"]["market_data_key"]
```

#### Custom Domain (Pro Feature)

1. In app settings, go to "General"
2. Add custom domain
3. Update DNS records as instructed

### Updating Your App

Streamlit Cloud auto-deploys on git push:
```bash
# Make changes
git add .
git commit -m "Update: description of changes"
git push

# App will automatically redeploy
```

### Monitoring

#### View Logs

1. Open app in Streamlit Cloud
2. Click "Manage app"
3. View "Logs" tab for real-time logs

#### Check Status

- Green dot: App is running
- Yellow dot: App is starting
- Red dot: App has errors

### Troubleshooting

#### App Won't Start

**Check requirements.txt**:
```bash
# Ensure all dependencies are listed
streamlit>=1.28.0
pandas>=2.0.0
numpy>=1.24.0
matplotlib>=3.7.0
```

**Check Python version**:
```toml
# In .streamlit/config.toml or streamlit_app.yaml
python_version = "3.9"
```

#### Memory Issues

Streamlit Cloud free tier limits:
- 1 GB RAM
- 1 CPU core

Optimize:
```python
# Use caching
@st.cache_data
def expensive_calculation(data):
    return result

# Lazy loading
@st.cache_resource
def load_large_data():
    return data
```

#### Slow Performance

1. Enable caching for expensive operations
2. Reduce data size
3. Optimize calculations
4. Consider upgrading plan

### Resource Limits

#### Free Tier
- 1 GB RAM
- 1 vCPU
- Unlimited public apps
- Community support

#### Paid Tiers
- More resources
- Private apps
- Custom domains
- Priority support

### Best Practices

#### 1. Optimize Performance
```python
# Cache data loading
@st.cache_data(ttl=3600)
def load_benchmark_data():
    return pd.read_csv('benchmarks.csv')

# Cache expensive calculations
@st.cache_data
def calculate_metrics(data):
    calculator = ViabilityCalculator(data)
    return calculator.get_full_assessment()
```

#### 2. Handle Errors Gracefully
```python
try:
    results = calculator.get_full_assessment()
except Exception as e:
    st.error("An error occurred. Please try again.")
    if st.secrets.get("debug_mode", False):
        st.exception(e)
```

#### 3. Add Loading States
```python
with st.spinner('Calculating viability...'):
    results = calculate_assessment(data)
    
st.success('Assessment complete!')
```

#### 4. Implement Analytics
```python
# Track usage (anonymized)
if st.secrets.get("enable_analytics", False):
    log_assessment({
        'category': data['category'],
        'timestamp': datetime.now()
    })
```

### Security on Streamlit Cloud

#### Secrets Management

Never commit secrets to GitHub:
```bash
# Add to .gitignore
.streamlit/secrets.toml
.env
*.key
```

Use Streamlit Cloud secrets instead.

#### HTTPS

All Streamlit Cloud apps are automatically served over HTTPS.

#### Rate Limiting

Implement app-level rate limiting:
```python
import time

if 'last_request' not in st.session_state:
    st.session_state.last_request = 0

current_time = time.time()
if current_time - st.session_state.last_request < 2:
    st.warning("Please wait before submitting again")
    st.stop()

st.session_state.last_request = current_time
```

### Backup Strategy

#### Code Backup
- Git version control
- GitHub repository
- Multiple branches for safety

#### Data Backup
- Export functionality for users
- Regular database backups (future)

### Monitoring & Alerts

#### Set Up Monitoring

1. Enable email notifications in Streamlit Cloud
2. Monitor app health dashboard
3. Check logs regularly

#### Custom Monitoring
```python
# Add to app.py
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

# Log important events
logger.info(f"Assessment calculated: {results['overall_viability']['score']}")
```

### Cost Management

#### Free Tier Usage
- Monitor resource usage
- Optimize code to stay within limits
- Consider paid tier if needed

#### Upgrading
When to upgrade:
- Consistent high traffic
- Need for private apps
- Require more resources
- Want custom domain

### Multi-Environment Setup

#### Development
```bash
# Local development
streamlit run app.py
```

#### Staging
- Create `staging` branch
- Deploy to separate Streamlit Cloud app
- Test before production

#### Production
- Deploy `main` branch
- Use semantic versioning
- Tag releases

### CI/CD Integration

#### Automated Testing

Create `.github/workflows/test.yml`:
```yaml
name: Test Before Deploy

on:
  push:
    branches: [ main ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-python@v4
        with:
          python-version: '3.9'
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
          pip install pytest
      - name: Run tests
        run: pytest tests/
```

### Custom Subdomain

Free users get:
```
username-reponame-branchname.streamlit.app
```

To get cleaner URL:
1. Rename repository to desired name
2. Use `main` branch
3. Result: `username-cleanname.streamlit.app`

### Sharing Your App

#### Public Sharing
```
https://your-app.streamlit.app
```

#### Embed in Website
```html
<iframe 
  src="https://your-app.streamlit.app/?embed=true"
  height="800"
  width="100%"
></iframe>
```

#### Social Media
Streamlit Cloud generates preview cards automatically.

### Maintenance

#### Regular Tasks
- [ ] Check logs weekly
- [ ] Update dependencies monthly
- [ ] Review performance metrics
- [ ] Test major updates in staging
- [ ] Monitor user feedback

#### Version Updates
```bash
# Update Streamlit
pip install --upgrade streamlit

# Test locally
streamlit run app.py

# Update requirements.txt
pip freeze > requirements.txt

# Deploy
git add requirements.txt
git commit -m "Update dependencies"
git push
```

### Getting Help

#### Resources
- **Streamlit Docs**: https://docs.streamlit.io
- **Community Forum**: https://discuss.streamlit.io
- **GitHub Issues**: For Streamlit bugs
- **Stack Overflow**: Tag `streamlit`

#### App-Specific Support
- **Email**: aryhharyanto@proton.me
- **GitHub**: Your repository issues

### Migration from Streamlit Cloud

If moving to self-hosted:

1. Export environment variables
2. Set up server (AWS/GCP/Azure)
3. Install dependencies
4. Configure reverse proxy (nginx)
5. Set up SSL certificate
6. Deploy with PM2 or systemd

---

**Quick Start Checklist**:
- [ ] Push code to GitHub
- [ ] Sign up for Streamlit Cloud
- [ ] Deploy app
- [ ] Configure secrets (if needed)
- [ ] Test deployment
- [ ] Share URL

**Deployment Time**: ~5 minutes  
**Cost**: Free tier available  
**Maintenance**: Minimal (auto-updates)

---
Last Updated: January 2026
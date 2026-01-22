#  Deployment Guide - Startup Idea Viability Assessor

## Local Deployment

### Prerequisites
- Python 3.8+
- pip package manager
- 4GB RAM minimum
- Modern web browser

### Quick Start

1. **Clone/Download Project**
```bash
cd startup-viability-assessor
```

2. **Install Dependencies**
```bash
pip install -r requirements.txt
```

3. **Run Application**
```bash
streamlit run app.py
```

4. **Access Application**
Open browser at: `http://localhost:8501`

## Cloud Deployment Options

### Option 1: Streamlit Cloud (Recommended for MVP)

1. Push code to GitHub repository
2. Go to https://share.streamlit.io
3. Connect GitHub account
4. Select repository and branch
5. Deploy (free tier available)

**Pros**: Free, easy, built for Streamlit
**Cons**: Limited resources on free tier

### Option 2: Heroku

1. Create `Procfile`:
```
web: sh setup.sh && streamlit run app.py
```

2. Create `setup.sh`:
```bash
mkdir -p ~/.streamlit/
echo "\
[server]\n\
headless = true\n\
port = $PORT\n\
enableCORS = false\n\
\n\
" > ~/.streamlit/config.toml
```

3. Deploy:
```bash
heroku create your-app-name
git push heroku main
```

**Pros**: Reliable, scalable
**Cons**: Paid after free tier

### Option 3: Google Cloud Run

1. Create `Dockerfile`:
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt ./
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8080
CMD streamlit run app.py --server.port=8080 --server.address=0.0.0.0
```

2. Build and deploy:
```bash
gcloud builds submit --tag gcr.io/PROJECT_ID/viability-assessor
gcloud run deploy --image gcr.io/PROJECT_ID/viability-assessor --platform managed
```

**Pros**: Auto-scaling, pay-per-use
**Cons**: Requires GCP account

### Option 4: AWS EC2

1. Launch EC2 instance (t2.micro for testing)
2. SSH into instance
3. Install dependencies:
```bash
sudo apt update
sudo apt install python3-pip
pip3 install -r requirements.txt
```

4. Run with nohup:
```bash
nohup streamlit run app.py --server.port=80 &
```

**Pros**: Full control, scalable
**Cons**: Requires server management

## Production Considerations

### Security

1. **Environment Variables**
Create `.env` file for sensitive data:
```
API_KEY=your_api_key_here
DATABASE_URL=your_db_url
```

2. **HTTPS**
Always use HTTPS in production. Most cloud platforms provide this automatically.

3. **Rate Limiting**
Implement rate limiting to prevent abuse:
```python
# In app.py
from streamlit_extras.stoggle import stoggle
import time

if 'last_request' not in st.session_state:
    st.session_state.last_request = 0

current_time = time.time()
if current_time - st.session_state.last_request < 2:  # 2 second cooldown
    st.warning("Please wait before submitting again")
else:
    st.session_state.last_request = current_time
```

### Performance Optimization

1. **Caching**
Add caching for expensive calculations:
```python
@st.cache_data(ttl=3600)
def calculate_expensive_metrics(data):
    # Your calculation here
    pass
```

2. **Database Integration** (Optional)
For storing user assessments:
```bash
pip install sqlalchemy psycopg2-binary
```

3. **CDN for Static Assets**
Use CDN for faster asset delivery

### Monitoring

1. **Application Monitoring**
```bash
pip install streamlit-analytics
```

2. **Error Tracking**
```bash
pip install sentry-sdk
```

Add to app.py:
```python
import sentry_sdk
sentry_sdk.init(dsn="YOUR_DSN_HERE")
```

### Backup Strategy

1. **Code**: Use Git version control
2. **Data**: Regular database backups
3. **Logs**: Centralized logging (CloudWatch, Stackdriver)

## Scaling Strategy

### Phase 1: MVP (0-100 users)
- Streamlit Cloud free tier
- No database needed
- Basic analytics

### Phase 2: Growth (100-1000 users)
- Upgrade to paid Streamlit Cloud or AWS
- Add PostgreSQL database
- Implement user accounts
- Advanced analytics

### Phase 3: Scale (1000+ users)
- Microservices architecture
- Load balancing
- CDN integration
- Multi-region deployment

## Maintenance

### Regular Updates
```bash
# Update dependencies
pip install --upgrade -r requirements.txt

# Check for security vulnerabilities
pip install safety
safety check
```

### Monitoring Checklist
- [ ] Application uptime
- [ ] Response times
- [ ] Error rates
- [ ] User metrics
- [ ] Resource usage

## Troubleshooting

### Common Issues

**Issue**: App won't start
**Solution**: Check Python version, reinstall dependencies

**Issue**: Slow performance
**Solution**: Enable caching, optimize calculations

**Issue**: Memory errors
**Solution**: Increase server RAM or optimize data handling

## Cost Estimation

### Free Tier Options
- Streamlit Cloud: Free (limited resources)
- Heroku: $0 (500 dyno hours/month)
- GCP/AWS: Free tier (12 months)

### Paid Options
- Streamlit Cloud: $20-250/month
- Heroku: $7-500/month
- AWS/GCP: $10-500/month (varies by usage)

## Support

For deployment issues:
- Email: aryhharyanto@proton.me
- Check documentation
- Review error logs

---
Last Updated: January 2026
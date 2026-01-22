import streamlit as st
import time
from datetime import datetime

def health_check():
    """
    Health check endpoint for monitoring services
    Access at: /?health=true
    """
    query_params = st.query_params
    
    if query_params.get('health') == 'true':
        health_status = {
            'status': 'healthy',
            'timestamp': datetime.now().isoformat(),
            'version': '1.0.0',
            'uptime': time.time()
        }
        
        st.json(health_status)
        st.stop()

# Add to app.py at the beginning
# from streamlit_health import health_check
# health_check()
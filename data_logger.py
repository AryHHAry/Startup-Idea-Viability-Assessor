# Anonymous data logging for aggregate insights (when feature is enabled)

import json
from datetime import datetime
from config import FEATURES

class AnonymousLogger:
    """Log anonymized usage data for trend analysis"""
    
    def __init__(self):
        self.enabled = FEATURES['enable_logging']
        self.log_data = []
    
    def log_assessment(self, idea_data, results):
        """
        Log anonymized assessment data
        
        Args:
            idea_data (dict): Input parameters (anonymized)
            results (dict): Assessment results
        """
        if not self.enabled:
            return
        
        # Anonymize data - remove any PII
        anonymized_data = {
            'timestamp': datetime.now().isoformat(),
            'category': idea_data.get('category'),
            'revenue_model': idea_data.get('revenue_model'),
            'competition': idea_data.get('competition'),
            'market_size_range': self._categorize_market_size(idea_data.get('market_size', 0)),
            'cost_range': self._categorize_cost(idea_data.get('initial_cost', 0)),
            'team_size_range': self._categorize_team_size(idea_data.get('team_size', 0)),
            'risk_level': results.get('risk', {}).get('risk_level'),
            'scalability_score': results.get('scalability', {}).get('total_score'),
            'viability_score': results.get('overall_viability', {}).get('score'),
            'viability_grade': results.get('overall_viability', {}).get('grade')
        }
        
        self.log_data.append(anonymized_data)
    
    def _categorize_market_size(self, size):
        """Categorize market size into ranges"""
        if size < 10000:
            return 'micro'
        elif size < 100000:
            return 'small'
        elif size < 1000000:
            return 'medium'
        else:
            return 'large'
    
    def _categorize_cost(self, cost):
        """Categorize cost into ranges"""
        if cost < 25000:
            return 'bootstrap'
        elif cost < 100000:
            return 'seed'
        elif cost < 1000000:
            return 'series_a'
        else:
            return 'growth'
    
    def _categorize_team_size(self, size):
        """Categorize team size"""
        if size <= 2:
            return 'solo_small'
        elif size <= 10:
            return 'small_team'
        elif size <= 50:
            return 'medium_team'
        else:
            return 'large_team'
    
    def get_aggregate_insights(self):
        """
        Generate aggregate insights from logged data
        
        Returns:
            dict: Trend analysis and statistics
        """
        if not self.log_data:
            return None
        
        total_assessments = len(self.log_data)
        
        insights = {
            'total_assessments': total_assessments,
            'most_common_category': self._most_common([d['category'] for d in self.log_data]),
            'most_common_revenue_model': self._most_common([d['revenue_model'] for d in self.log_data]),
            'average_viability_score': sum(d['viability_score'] for d in self.log_data) / total_assessments,
            'average_scalability': sum(d['scalability_score'] for d in self.log_data) / total_assessments,
            'risk_distribution': self._count_distribution([d['risk_level'] for d in self.log_data]),
            'grade_distribution': self._count_distribution([d['viability_grade'] for d in self.log_data])
        }
        
        return insights
    
    def _most_common(self, items):
        """Find most common item in list"""
        if not items:
            return None
        return max(set(items), key=items.count)
    
    def _count_distribution(self, items):
        """Count distribution of items"""
        from collections import Counter
        return dict(Counter(items))
    
    def export_logs(self, filename='usage_logs.json'):
        """Export logs to file"""
        if not self.log_data:
            return None
        
        with open(filename, 'w') as f:
            json.dump(self.log_data, f, indent=2)
        
        return filename
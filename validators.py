# Input validation and data quality checks

from config import THRESHOLDS
import re

class InputValidator:
    """Validates user inputs and provides feedback"""
    
    @staticmethod
    def validate_idea_description(idea):
        """
        Validate idea description
        
        Args:
            idea (str): Idea description
            
        Returns:
            tuple: (is_valid, error_message)
        """
        if not idea or len(idea.strip()) < 10:
            return False, "Idea description must be at least 10 characters"
        
        if len(idea) > 1000:
            return False, "Idea description too long (max 1000 characters)"
        
        return True, ""
    
    @staticmethod
    def validate_email(email):
        """Validate email format"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if re.match(pattern, email):
            return True, ""
        return False, "Invalid email format"
    
    @staticmethod
    def validate_market_size(market_size):
        """Validate market size"""
        if market_size < THRESHOLDS['minimum_market_size']:
            return False, f"Market size too small (minimum {THRESHOLDS['minimum_market_size']:,})"
        
        if market_size > 10000000000:  # 10 billion
            return False, "Market size seems unrealistic"
        
        return True, ""
    
    @staticmethod
    def validate_initial_cost(cost):
        """Validate initial cost"""
        if cost < 1000:
            return False, "Initial cost too low (minimum $1,000)"
        
        if cost > 100000000:  # 100 million
            return False, "Initial cost seems too high for early stage"
        
        return True, ""
    
    @staticmethod
    def validate_team_size(team_size):
        """Validate team size"""
        if team_size < 1:
            return False, "Team size must be at least 1"
        
        if team_size > 1000:
            return False, "Team size too large for startup assessment"
        
        if team_size < THRESHOLDS['minimum_team_size']:
            return True, f"⚠️ Warning: Team size below recommended minimum ({THRESHOLDS['minimum_team_size']})"
        
        return True, ""
    
    @staticmethod
    def validate_breakeven_months(months):
        """Validate break-even timeline"""
        if months < 1:
            return False, "Break-even timeline must be at least 1 month"
        
        if months > 120:  # 10 years
            return False, "Break-even timeline too long (max 10 years)"
        
        if months > THRESHOLDS['maximum_breakeven_months']:
            return True, f"⚠️ Warning: Break-even timeline exceeds {THRESHOLDS['maximum_breakeven_months']} months"
        
        return True, ""
    
    @staticmethod
    def validate_all_inputs(idea_data):
        """
        Validate all inputs at once
        
        Args:
            idea_data (dict): All input parameters
            
        Returns:
            tuple: (is_valid, list of error messages)
        """
        errors = []
        warnings = []
        
        # Validate idea description
        valid, msg = InputValidator.validate_idea_description(idea_data.get('idea', ''))
        if not valid:
            errors.append(msg)
        
        # Validate market size
        valid, msg = InputValidator.validate_market_size(idea_data.get('market_size', 0))
        if not valid:
            errors.append(msg)
        elif msg:
            warnings.append(msg)
        
        # Validate initial cost
        valid, msg = InputValidator.validate_initial_cost(idea_data.get('initial_cost', 0))
        if not valid:
            errors.append(msg)
        
        # Validate team size
        valid, msg = InputValidator.validate_team_size(idea_data.get('team_size', 0))
        if not valid:
            errors.append(msg)
        elif msg:
            warnings.append(msg)
        
        # Validate break-even
        valid, msg = InputValidator.validate_breakeven_months(idea_data.get('breakeven_months', 0))
        if not valid:
            errors.append(msg)
        elif msg:
            warnings.append(msg)
        
        is_valid = len(errors) == 0
        all_messages = errors + warnings
        
        return is_valid, all_messages


class DataQualityChecker:
    """Check data quality and flag potential issues"""
    
    @staticmethod
    def check_data_consistency(idea_data, results):
        """
        Check for inconsistencies in data and results
        
        Returns:
            list: List of warnings/flags
        """
        flags = []
        
        # Check if costs exceed revenue significantly
        if results.get('profitability', {}).get('net_profit', 0) < -100000:
            flags.append("⚠️ Large negative profit - verify cost estimates")
        
        # Check unrealistic market share
        if results.get('profitability', {}).get('market_share', 0) > 10:
            flags.append("⚠️ High market share assumption - may be optimistic")
        
        # Check funding vs burn rate
        funding = results.get('funding', {})
        if funding.get('monthly_burn_rate', 0) > funding.get('total_funding_needed', 0) / 6:
            flags.append("⚠️ High burn rate - runway may be insufficient")
        
        # Check team size vs market size
        if idea_data.get('team_size', 0) > 20 and idea_data.get('market_size', 0) < 50000:
            flags.append("⚠️ Large team for small market - consider optimization")
        
        return flags
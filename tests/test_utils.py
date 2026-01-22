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
        dirty = "file:with/invalid*chars"
        clean = sanitize_filename(dirty)
        assert '' not in clean
        assert ':' not in clean
import re
from typing import Dict, Any, Optional
from datetime import datetime

class QueryParser:
    """Parse natural language queries to extract business intelligence parameters"""
    
    def __init__(self):
        self.quarter_patterns = {
            r'\bthis quarter\b': 'current',
            r'\blast quarter\b': 'previous',
            r'\bq1\b': 'Q1',
            r'\bq2\b': 'Q2', 
            r'\bq3\b': 'Q3',
            r'\bq4\b': 'Q4',
            r'\bfirst quarter\b': 'Q1',
            r'\bsecond quarter\b': 'Q2',
            r'\bthird quarter\b': 'Q3',
            r'\bfourth quarter\b': 'Q4'
        }
        
        self.year_patterns = {
            r'\bthis year\b': 'current',
            r'\blast year\b': 'previous',
            r'\b(\d{4})\b': 'specific'
        }
        
        self.comparison_patterns = {
            r'\bcompare\b': 'compare',
            r'\bvs\b': 'compare',
            r'\bversus\b': 'compare',
            r'\bagainst\b': 'compare',
            r'\bwith\b': 'compare'
        }
        
        self.metric_patterns = {
            r'\brevenue\b': 'revenue',
            r'\bsales\b': 'revenue',
            r'\bincome\b': 'revenue',
            r'\bgrowth\b': 'growth',
            r'\bperformance\b': 'performance'
        }
    
    def parse_query(self, query: str) -> Dict[str, Any]:
        """Parse a natural language query and extract parameters"""
        query_lower = query.lower()
        
        parsed = {
            'original_query': query,
            'comparison_type': None,
            'metric': 'revenue',  # default
            'quarters': [],
            'years': [],
            'regions': [],
            'analysis_type': 'quarterly_comparison'
        }
        
        # Detect comparison type
        for pattern, comp_type in self.comparison_patterns.items():
            if re.search(pattern, query_lower):
                parsed['comparison_type'] = comp_type
                break
        
        # Detect metric
        for pattern, metric in self.metric_patterns.items():
            if re.search(pattern, query_lower):
                parsed['metric'] = metric
                break
        
        # Extract quarters
        current_quarter = self._get_current_quarter()
        current_year = datetime.now().year
        
        # Find all quarter patterns in the query
        for pattern, quarter in self.quarter_patterns.items():
            matches = re.findall(pattern, query_lower)
            for match in matches:
                if quarter == 'current':
                    if current_quarter not in parsed['quarters']:
                        parsed['quarters'].append(current_quarter)
                elif quarter == 'previous':
                    prev_quarter = self._get_previous_quarter(current_quarter)
                    if prev_quarter not in parsed['quarters']:
                        parsed['quarters'].append(prev_quarter)
                else:
                    if quarter not in parsed['quarters']:  # Avoid duplicates
                        parsed['quarters'].append(quarter)
        
        # Extract years
        for pattern, year_type in self.year_patterns.items():
            if re.search(pattern, query_lower):
                if year_type == 'current':
                    parsed['years'].append(current_year)
                elif year_type == 'previous':
                    parsed['years'].append(current_year - 1)
                elif year_type == 'specific':
                    # Extract all specific years from pattern
                    matches = re.findall(r'\b(\d{4})\b', query_lower)
                    for match in matches:
                        year = int(match)
                        if year not in parsed['years']:  # Avoid duplicates
                            parsed['years'].append(year)
        
        # If no specific quarters/years mentioned, assume current quarter vs same quarter last year
        if not parsed['quarters']:
            parsed['quarters'] = [current_quarter]
        
        if not parsed['years']:
            parsed['years'] = [current_year, current_year - 1]
        
        # Determine analysis type
        if len(parsed['quarters']) == 1 and len(parsed['years']) == 2:
            parsed['analysis_type'] = 'year_over_year'
        elif len(parsed['quarters']) == 2 and len(parsed['years']) == 1:
            parsed['analysis_type'] = 'quarter_over_quarter'
        elif len(parsed['quarters']) == 2 and len(parsed['years']) == 2:
            parsed['analysis_type'] = 'period_comparison'
        
        return parsed
    
    def _get_current_quarter(self) -> str:
        """Get current quarter based on current date"""
        current_month = datetime.now().month
        if current_month <= 3:
            return "Q1"
        elif current_month <= 6:
            return "Q2"
        elif current_month <= 9:
            return "Q3"
        else:
            return "Q4"
    
    def _get_previous_quarter(self, current_quarter: str) -> str:
        """Get previous quarter"""
        quarter_map = {"Q1": "Q4", "Q2": "Q1", "Q3": "Q2", "Q4": "Q3"}
        return quarter_map.get(current_quarter, "Q1")
    
    def extract_insights(self, parsed_query: Dict[str, Any], data_results: Dict[str, Any]) -> str:
        """Generate insights based on parsed query and data results"""
        data_values = list(data_results.get('data', {}).values())
        
        if len(data_values) < 2:
            return "Revenue analysis completed successfully."
        
        if parsed_query.get('analysis_type') == 'year_over_year':
            current_value = data_values[0]
            previous_value = data_values[1]
            
            if current_value > previous_value:
                growth_rate = ((current_value - previous_value) / previous_value) * 100
                if growth_rate > 15:
                    return f"Strong year-over-year growth of {growth_rate:.1f}% driven by market expansion."
                elif growth_rate > 5:
                    return f"Steady growth of {growth_rate:.1f}% compared to last year."
                else:
                    return f"Modest growth of {growth_rate:.1f}% year-over-year."
            else:
                decline_rate = ((previous_value - current_value) / previous_value) * 100
                return f"Revenue declined by {decline_rate:.1f}% compared to last year."
        
        elif parsed_query.get('analysis_type') == 'quarter_over_quarter':
            current_value = data_values[0]
            previous_value = data_values[1]
            
            if current_value > previous_value:
                growth_rate = ((current_value - previous_value) / previous_value) * 100
                if growth_rate > 20:
                    return f"Exceptional quarter-over-quarter growth of {growth_rate:.1f}%."
                elif growth_rate > 10:
                    return f"Strong quarter-over-quarter growth of {growth_rate:.1f}%."
                else:
                    return f"Modest quarter-over-quarter growth of {growth_rate:.1f}%."
            else:
                decline_rate = ((previous_value - current_value) / previous_value) * 100
                return f"Quarter-over-quarter decline of {decline_rate:.1f}%."
        
        return "Revenue analysis completed successfully." 
from typing import Dict, List, Any
import json

class ChartRecommender:
    """Recommend the best chart type based on analysis type and data characteristics"""
    
    def __init__(self):
        self.chart_rules = {
            'year_over_year': {
                'primary': 'bar',
                'secondary': 'line',
                'description': 'Bar chart for clear comparison between two periods'
            },
            'quarter_over_quarter': {
                'primary': 'line',
                'secondary': 'bar',
                'description': 'Line chart to show trend over quarters'
            },
            'period_comparison': {
                'primary': 'bar',
                'secondary': 'table',
                'description': 'Bar chart for comparing different time periods'
            },
            'regional_breakdown': {
                'primary': 'pie',
                'secondary': 'bar',
                'description': 'Pie chart to show regional distribution'
            },
            'trend_analysis': {
                'primary': 'line',
                'secondary': 'area',
                'description': 'Line chart to show trends over time'
            }
        }
    
    def recommend_chart(self, analysis_type: str, data: Dict[str, Any], comparison_data: Dict[str, Any] = None) -> Dict[str, Any]:
        """Recommend the best chart type based on analysis and data"""
        
        # Base recommendation from analysis type
        base_recommendation = self.chart_rules.get(analysis_type, {
            'primary': 'bar',
            'secondary': 'table',
            'description': 'Bar chart for general comparison'
        })
        
        # Adjust based on data characteristics
        chart_type = self._adjust_chart_type(base_recommendation['primary'], data, comparison_data)
        
        # Generate chart configuration
        chart_config = self._generate_chart_config(chart_type, data, analysis_type)
        
        return {
            'chart_type': chart_type,
            'description': base_recommendation['description'],
            'config': chart_config,
            'alternative': base_recommendation['secondary']
        }
    
    def _adjust_chart_type(self, base_type: str, data: Dict[str, Any], comparison_data: Dict[str, Any] = None) -> str:
        """Adjust chart type based on data characteristics"""
        
        # If we have regional breakdown data, consider pie chart
        if 'regional_breakdown' in data and len(data['regional_breakdown']) > 1:
            return 'pie'
        
        # If we have time series data with multiple points, prefer line chart
        if len(data) > 2 and all(isinstance(k, str) and ('Q' in k or '202' in k) for k in data.keys()):
            return 'line'
        
        # If we have comparison data with significant differences, bar chart works well
        if comparison_data and 'growth_rate' in comparison_data:
            growth_rate = abs(comparison_data['growth_rate'])
            if growth_rate > 20:  # High growth/decline
                return 'bar'
            elif growth_rate < 5:  # Low change
                return 'line'  # Line chart better for subtle changes
        
        # Default to base type
        return base_type
    
    def _generate_chart_config(self, chart_type: str, data: Dict[str, Any], analysis_type: str) -> Dict[str, Any]:
        """Generate configuration for the recommended chart type"""
        
        config = {
            'type': chart_type,
            'title': self._generate_chart_title(analysis_type, data),
            'data': data,
            'options': {}
        }
        
        if chart_type == 'bar':
            config['options'] = {
                'orientation': 'vertical',
                'show_values': True,
                'color_scheme': 'blue_green' if analysis_type == 'year_over_year' else 'blue_orange'
            }
        elif chart_type == 'line':
            config['options'] = {
                'show_points': True,
                'smooth': True,
                'show_trend_line': True
            }
        elif chart_type == 'pie':
            config['options'] = {
                'show_percentages': True,
                'show_labels': True,
                'explode_largest': True
            }
        elif chart_type == 'table':
            config['options'] = {
                'show_totals': True,
                'highlight_differences': True,
                'format_currency': True
            }
        
        return config
    
    def _generate_chart_title(self, analysis_type: str, data: Dict[str, Any]) -> str:
        """Generate appropriate chart title based on analysis type"""
        
        if analysis_type == 'year_over_year':
            periods = list(data.keys())
            if len(periods) >= 2:
                return f"Revenue Comparison: {periods[0]} vs {periods[1]}"
            return "Year-over-Year Revenue Comparison"
        
        elif analysis_type == 'quarter_over_quarter':
            return "Quarter-over-Quarter Revenue Trend"
        
        elif analysis_type == 'regional_breakdown':
            return "Revenue by Region"
        
        elif analysis_type == 'trend_analysis':
            return "Revenue Trend Analysis"
        
        else:
            return "Revenue Analysis"
    
    def get_chart_justification(self, chart_type: str, analysis_type: str, data: Dict[str, Any]) -> str:
        """Provide justification for the recommended chart type"""
        
        justifications = {
            'bar': {
                'year_over_year': "Bar chart clearly shows the comparison between two periods with easy-to-read values.",
                'quarter_over_quarter': "Bar chart effectively displays quarterly comparisons with clear value differences.",
                'regional_breakdown': "Bar chart allows easy comparison of revenue across different regions."
            },
            'line': {
                'year_over_year': "Line chart shows the trend and growth pattern over time.",
                'quarter_over_quarter': "Line chart is ideal for showing trends and patterns across quarters.",
                'trend_analysis': "Line chart best represents time-series data and trend analysis."
            },
            'pie': {
                'regional_breakdown': "Pie chart clearly shows the proportion of revenue contributed by each region.",
                'quarter_over_quarter': "Pie chart effectively displays the distribution of revenue across quarters."
            },
            'table': {
                'year_over_year': "Table provides detailed numerical comparison with exact values and percentages.",
                'quarter_over_quarter': "Table shows precise quarterly data with calculated differences."
            }
        }
        
        return justifications.get(chart_type, {}).get(analysis_type, 
            f"{chart_type.title()} chart is suitable for this type of analysis.") 
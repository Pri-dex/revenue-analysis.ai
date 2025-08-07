from typing import Dict, Any
import json
from data_model import RevenueDataset
from query_parser import QueryParser
from financial_calculator import FinancialCalculator
from chart_recommender import ChartRecommender

class BusinessAnalyticsEngine:
    """Main analytics engine for processing business intelligence queries with enhanced metrics"""
    
    def __init__(self):
        self.dataset = RevenueDataset()
        self.query_parser = QueryParser()
        self.financial_calculator = FinancialCalculator()
        self.chart_recommender = ChartRecommender()
    
    def process_query(self, query: str) -> Dict[str, Any]:
        """Process a natural language query and return comprehensive analysis with enhanced metrics"""
        
        # Step 1: Parse the query
        parsed_query = self.query_parser.parse_query(query)
        
        # Step 2: Extract relevant data
        data_results = self._extract_data(parsed_query)
        
        # Step 3: Perform financial calculations
        comparison_data = self._perform_calculations(parsed_query, data_results)
        
        # Step 4: Generate insights
        insights = self.query_parser.extract_insights(parsed_query, data_results)
        
        # Step 5: Recommend chart type
        chart_recommendation = self.chart_recommender.recommend_chart(
            parsed_query['analysis_type'], 
            data_results['data'], 
            comparison_data
        )
        
        # Step 6: Generate summary
        # Pass both comparison_data and data_results to handle different scenarios
        summary_data = comparison_data.copy() if comparison_data else {}
        summary_data['data'] = data_results['data']
        summary = self.financial_calculator.generate_summary_text(summary_data)
        
        # Step 7: Format final response
        response = {
            "summary": summary,
            "data": data_results['data'],
            "insight": insights,
            "chart_type": chart_recommendation['chart_type'],
            "analysis_details": {
                "parsed_query": parsed_query,
                "comparison_data": comparison_data,
                "chart_recommendation": chart_recommendation
            }
        }
        
        return response
    
    def _extract_data(self, parsed_query: Dict[str, Any]) -> Dict[str, Any]:
        """Extract relevant data based on parsed query with enhanced metrics"""
        
        quarters = parsed_query['quarters']
        years = parsed_query['years']
        
        data = {}
        
        # Handle year-over-year comparison
        if parsed_query['analysis_type'] == 'year_over_year':
            quarter = quarters[0] if quarters else self.dataset.get_latest_available_quarter()
            current_year = years[0] if years else self.dataset.get_latest_available_year()
            previous_year = years[1] if len(years) > 1 else current_year - 1
            
            data[f"{quarter} {current_year}"] = self.dataset.get_quarterly_revenue(quarter, current_year)
            data[f"{quarter} {previous_year}"] = self.dataset.get_quarterly_revenue(quarter, previous_year)
        
        # Handle quarter-over-quarter comparison
        elif parsed_query['analysis_type'] == 'quarter_over_quarter':
            year = years[0] if years else self.dataset.get_latest_available_year()
            if len(quarters) >= 2:
                data[f"{quarters[0]} {year}"] = self.dataset.get_quarterly_revenue(quarters[0], year)
                data[f"{quarters[1]} {year}"] = self.dataset.get_quarterly_revenue(quarters[1], year)
            else:
                # Default to current and previous quarter
                current_q = self.dataset.get_latest_available_quarter()
                prev_q = self._get_previous_quarter(current_q)
                data[f"{current_q} {year}"] = self.dataset.get_quarterly_revenue(current_q, year)
                data[f"{prev_q} {year}"] = self.dataset.get_quarterly_revenue(prev_q, year)
        
        # Handle period comparison
        elif parsed_query['analysis_type'] == 'period_comparison':
            for quarter in quarters:
                for year in years:
                    key = f"{quarter} {year}"
                    data[key] = self.dataset.get_quarterly_revenue(quarter, year)
        
        # Default fallback for any other case
        if not data:
            current_q = self.dataset.get_latest_available_quarter()
            current_year = self.dataset.get_latest_available_year()
            data[f"{current_q} {current_year}"] = self.dataset.get_quarterly_revenue(current_q, current_year)
        
        return {"data": data}
    
    def _perform_calculations(self, parsed_query: Dict[str, Any], data_results: Dict[str, Any]) -> Dict[str, Any]:
        """Perform enhanced financial calculations including profit, cost, anomalies, and product performance"""
        
        quarters = parsed_query.get('quarters', [])
        years = parsed_query.get('years', [])
        
        # Ensure we have at least one quarter and year
        if not quarters:
            quarters = [self.dataset.get_latest_available_quarter()]
        if not years:
            years = [self.dataset.get_latest_available_year()]
        
        if parsed_query.get('analysis_type') == 'year_over_year':
            quarter = quarters[0] if quarters else self.dataset.get_latest_available_quarter()
            current_year = years[0] if years else self.dataset.get_latest_available_year()
            previous_year = years[1] if len(years) > 1 else current_year - 1
            
            return self.financial_calculator.compare_quarters(
                self.dataset, quarter, current_year, quarter, previous_year
            )
        
        elif parsed_query.get('analysis_type') == 'quarter_over_quarter':
            year = years[0] if years else self.dataset.get_latest_available_year()
            if len(quarters) >= 2:
                return self.financial_calculator.compare_quarters(
                    self.dataset, quarters[0], year, quarters[1], year
                )
            else:
                current_q = self.dataset.get_latest_available_quarter()
                prev_q = self._get_previous_quarter(current_q)
                return self.financial_calculator.compare_quarters(
                    self.dataset, current_q, year, prev_q, year
                )
        
        elif parsed_query.get('analysis_type') == 'period_comparison':
            # For period comparison, return enhanced data for the first period
            if quarters and years:
                quarter = quarters[0]
                year = years[0]
                return self.financial_calculator.calculate_quarterly_revenue_data(
                    self.dataset, quarter, year
                )
        
        # Default: return enhanced data for latest quarter
        current_q = self.dataset.get_latest_available_quarter()
        current_year = self.dataset.get_latest_available_year()
        return self.financial_calculator.calculate_quarterly_revenue_data(
            self.dataset, current_q, current_year
        )
    
    def _get_previous_quarter(self, current_quarter: str) -> str:
        """Get the previous quarter"""
        quarter_order = {"Q1": "Q4", "Q2": "Q1", "Q3": "Q2", "Q4": "Q3"}
        return quarter_order.get(current_quarter, "Q1")
    
    def get_detailed_analysis(self, query: str) -> Dict[str, Any]:
        """Get detailed analysis with enhanced metrics including profit, cost, anomalies, and product performance"""
        
        # Get basic analysis
        basic_response = self.process_query(query)
        
        # Extract quarters and years for enhanced analysis
        parsed_query = basic_response['analysis_details']['parsed_query']
        quarters = parsed_query.get('quarters', [])
        years = parsed_query.get('years', [])
        
        # Get current period for enhanced analysis
        current_quarter = quarters[0] if quarters else self.dataset.get_latest_available_quarter()
        current_year = years[0] if years else self.dataset.get_latest_available_year()
        
        # Enhanced analysis components
        enhanced_analysis = {
            # Basic response
            **basic_response,
            
            # Enhanced metrics
            'profitability_analysis': self.financial_calculator.calculate_profitability_metrics(
                self.dataset, current_quarter, current_year
            ),
            'anomaly_analysis': self.financial_calculator.analyze_anomalies(
                self.dataset, current_quarter, current_year
            ),
            'product_performance_analysis': self.financial_calculator.analyze_product_performance(
                self.dataset, current_quarter, current_year
            ),
            
            # Regional breakdown with enhanced metrics
            'regional_breakdown': self.dataset.get_quarterly_breakdown(current_quarter, current_year),
            'regional_profit_breakdown': self.dataset.get_quarterly_profit_data(current_quarter, current_year),
            'regional_cost_breakdown': self.dataset.get_quarterly_cost_data(current_quarter, current_year),
            
            # Regional insights
            'regional_insights': self._generate_regional_insights(current_quarter, current_year)
        }
        
        return enhanced_analysis
    
    def _generate_regional_insights(self, quarter: str, year: int) -> str:
        """Generate insights about regional performance with enhanced metrics"""
        
        revenue_breakdown = self.dataset.get_quarterly_breakdown(quarter, year)
        profit_breakdown = self.dataset.get_quarterly_profit_data(quarter, year)
        cost_breakdown = self.dataset.get_quarterly_cost_data(quarter, year)
        
        if not revenue_breakdown:
            return "No regional data available for analysis."
        
        # Find top and bottom performers
        top_revenue_region = max(revenue_breakdown.items(), key=lambda x: x[1])
        bottom_revenue_region = min(revenue_breakdown.items(), key=lambda x: x[1])
        
        # Calculate profit margins by region
        regional_margins = {}
        for region in revenue_breakdown.keys():
            revenue = revenue_breakdown.get(region, 0)
            profit = profit_breakdown.get(region, 0)
            margin = (profit / revenue) * 100 if revenue > 0 else 0
            regional_margins[region] = round(margin, 2)
        
        best_margin_region = max(regional_margins.items(), key=lambda x: x[1])
        worst_margin_region = min(regional_margins.items(), key=lambda x: x[1])
        
        insights = f"Regional Analysis for {quarter} {year}: "
        insights += f"Top revenue region is {top_revenue_region[0]} (₹{top_revenue_region[1]:.1f} Cr), "
        insights += f"while {bottom_revenue_region[0]} has the lowest revenue (₹{bottom_revenue_region[1]:.1f} Cr). "
        insights += f"Best profit margin is in {best_margin_region[0]} ({best_margin_region[1]:.1f}%), "
        insights += f"and {worst_margin_region[0]} has the lowest margin ({worst_margin_region[1]:.1f}%)."
        
        return insights
    
    def format_response_for_dashboard(self, response: Dict[str, Any]) -> str:
        """Format response for dashboard display with enhanced metrics"""
        
        if 'summary' in response:
            formatted_response = response['summary']
            
            # Add enhanced metrics if available
            if 'profitability_analysis' in response:
                profitability = response['profitability_analysis']
                formatted_response += f"\n\n💰 Profitability: {profitability['summary']}"
            
            if 'anomaly_analysis' in response:
                anomalies = response['anomaly_analysis']
                formatted_response += f"\n\n⚠️ Anomalies: {anomalies['summary']}"
            
            if 'product_performance_analysis' in response:
                products = response['product_performance_analysis']
                formatted_response += f"\n\n📦 Products: {products['summary']}"
            
            if 'regional_insights' in response:
                formatted_response += f"\n\n🌍 Regional: {response['regional_insights']}"
            
            return formatted_response
        
        return "Analysis completed with enhanced metrics including profit, cost, anomalies, and product performance." 
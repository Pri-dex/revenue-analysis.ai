from typing import Dict, List, Tuple
import math

class FinancialCalculator:
    """Perform financial calculations for revenue analysis with enhanced metrics"""
    
    @staticmethod
    def calculate_growth_rate(current: float, previous: float) -> float:
        """Calculate percentage growth rate between two values"""
        if previous == 0:
            return 0.0
        return ((current - previous) / previous) * 100
    
    @staticmethod
    def calculate_compound_annual_growth_rate(values: List[float], periods: int) -> float:
        """Calculate CAGR given a list of values over periods"""
        if len(values) < 2 or periods <= 0:
            return 0.0
        
        initial_value = values[0]
        final_value = values[-1]
        
        if initial_value <= 0:
            return 0.0
        
        return (math.pow(final_value / initial_value, 1 / periods) - 1) * 100
    
    @staticmethod
    def calculate_quarterly_revenue_data(dataset, quarter: str, year: int) -> Dict[str, float]:
        """Calculate comprehensive quarterly revenue data with enhanced metrics"""
        total_revenue = dataset.get_quarterly_revenue(quarter, year)
        regional_breakdown = dataset.get_quarterly_breakdown(quarter, year)
        profit_data = dataset.get_quarterly_profit_data(quarter, year)
        cost_data = dataset.get_quarterly_cost_data(quarter, year)
        
        # Calculate total profit and cost
        total_profit = sum(profit_data.values()) if profit_data else 0
        total_cost = sum(cost_data.values()) if cost_data else 0
        
        # Calculate overall profit margin
        overall_profit_margin = (total_profit / total_revenue) * 100 if total_revenue > 0 else 0
        
        return {
            'total': total_revenue,
            'regional_breakdown': regional_breakdown,
            'profit_data': profit_data,
            'cost_data': cost_data,
            'total_profit': total_profit,
            'total_cost': total_cost,
            'profit_margin': overall_profit_margin,
            'top_region': max(regional_breakdown.items(), key=lambda x: x[1])[0] if regional_breakdown else None,
            'bottom_region': min(regional_breakdown.items(), key=lambda x: x[1])[0] if regional_breakdown else None,
            'top_profit_region': max(profit_data.items(), key=lambda x: x[1])[0] if profit_data else None,
            'top_cost_region': max(cost_data.items(), key=lambda x: x[1])[0] if cost_data else None
        }
    
    @staticmethod
    def compare_quarters(dataset, quarter1: str, year1: int, quarter2: str, year2: int) -> Dict[str, any]:
        """Compare two quarters and calculate key metrics with enhanced analysis"""
        revenue1 = dataset.get_quarterly_revenue(quarter1, year1)
        revenue2 = dataset.get_quarterly_revenue(quarter2, year2)
        
        growth_rate = FinancialCalculator.calculate_growth_rate(revenue1, revenue2)
        absolute_change = revenue1 - revenue2
        
        # Regional comparison
        breakdown1 = dataset.get_quarterly_breakdown(quarter1, year1)
        breakdown2 = dataset.get_quarterly_breakdown(quarter2, year2)
        
        # Profit and cost comparison
        profit1 = dataset.get_quarterly_profit_data(quarter1, year1)
        profit2 = dataset.get_quarterly_profit_data(quarter2, year2)
        cost1 = dataset.get_quarterly_cost_data(quarter1, year1)
        cost2 = dataset.get_quarterly_cost_data(quarter2, year2)
        
        regional_growth = {}
        regional_profit_growth = {}
        regional_cost_growth = {}
        
        for region in set(breakdown1.keys()) | set(breakdown2.keys()):
            rev1 = breakdown1.get(region, 0)
            rev2 = breakdown2.get(region, 0)
            if rev2 > 0:
                regional_growth[region] = FinancialCalculator.calculate_growth_rate(rev1, rev2)
            
            prof1 = profit1.get(region, 0)
            prof2 = profit2.get(region, 0)
            if prof2 > 0:
                regional_profit_growth[region] = FinancialCalculator.calculate_growth_rate(prof1, prof2)
            
            cst1 = cost1.get(region, 0)
            cst2 = cost2.get(region, 0)
            if cst2 > 0:
                regional_cost_growth[region] = FinancialCalculator.calculate_growth_rate(cst1, cst2)
        
        # Anomaly analysis
        anomalies1 = dataset.get_anomalies(quarter1, year1)
        anomalies2 = dataset.get_anomalies(quarter2, year2)
        
        # Product performance comparison
        product_perf1 = dataset.get_product_performance(quarter1, year1)
        product_perf2 = dataset.get_product_performance(quarter2, year2)
        
        return {
            'current_period': f"{quarter1} {year1}",
            'previous_period': f"{quarter2} {year2}",
            'current_revenue': revenue1,
            'previous_revenue': revenue2,
            'growth_rate': growth_rate,
            'absolute_change': absolute_change,
            'regional_growth': regional_growth,
            'regional_profit_growth': regional_profit_growth,
            'regional_cost_growth': regional_cost_growth,
            'current_profit': sum(profit1.values()) if profit1 else 0,
            'previous_profit': sum(profit2.values()) if profit2 else 0,
            'current_cost': sum(cost1.values()) if cost1 else 0,
            'previous_cost': sum(cost2.values()) if cost2 else 0,
            'profit_growth_rate': FinancialCalculator.calculate_growth_rate(
                sum(profit1.values()) if profit1 else 0, 
                sum(profit2.values()) if profit2 else 0
            ),
            'cost_growth_rate': FinancialCalculator.calculate_growth_rate(
                sum(cost1.values()) if cost1 else 0, 
                sum(cost2.values()) if cost2 else 0
            ),
            'anomalies_current': len(anomalies1),
            'anomalies_previous': len(anomalies2),
            'product_performance_current': product_perf1,
            'product_performance_previous': product_perf2,
            'best_performing_region': max(regional_growth.items(), key=lambda x: x[1])[0] if regional_growth else None,
            'worst_performing_region': min(regional_growth.items(), key=lambda x: x[1])[0] if regional_growth else None,
            'best_profit_region': max(regional_profit_growth.items(), key=lambda x: x[1])[0] if regional_profit_growth else None,
            'worst_profit_region': min(regional_profit_growth.items(), key=lambda x: x[1])[0] if regional_profit_growth else None
        }
    
    @staticmethod
    def analyze_anomalies(dataset, quarter: str, year: int) -> Dict[str, any]:
        """Analyze anomalies for a specific quarter"""
        anomalies = dataset.get_anomalies(quarter, year)
        
        if not anomalies:
            return {
                'anomaly_count': 0,
                'anomalies': [],
                'average_anomaly_score': 0,
                'regions_affected': [],
                'summary': 'No anomalies detected in this period.'
            }
        
        anomaly_details = []
        for anomaly in anomalies:
            anomaly_details.append({
                'region': anomaly.region,
                'revenue': anomaly.revenue,
                'anomaly_score': anomaly.anomaly_score,
                'growth_rate': anomaly.growth_rate,
                'profit_margin': anomaly.profit_margin
            })
        
        # Calculate anomaly statistics
        avg_anomaly_score = sum(a.anomaly_score for a in anomalies) / len(anomalies) if anomalies else 0
        regions_with_anomalies = list(set(a.region for a in anomalies))
        
        return {
            'anomaly_count': len(anomalies),
            'anomalies': anomaly_details,
            'average_anomaly_score': round(avg_anomaly_score, 2),
            'regions_affected': regions_with_anomalies,
            'summary': f"Found {len(anomalies)} anomalies across {len(regions_with_anomalies)} regions."
        }
    
    @staticmethod
    def analyze_product_performance(dataset, quarter: str, year: int) -> Dict[str, any]:
        """Analyze product performance for a specific quarter"""
        product_perf = dataset.get_product_performance(quarter, year)
        highest_lowest = dataset.get_highest_lowest_products(quarter, year)
        
        if not product_perf:
            return {
                'product_count': 0,
                'products': [],
                'summary': 'No product performance data available.'
            }
        
        # Aggregate product performance across all regions
        all_products = set()
        for region_data in product_perf.values():
            all_products.update(region_data.keys())
        
        aggregated_performance = {}
        for product in all_products:
            total_revenue = sum(region_data.get(product, 0) for region_data in product_perf.values())
            aggregated_performance[product] = total_revenue
        
        # Find top and bottom products
        if aggregated_performance:
            top_product = max(aggregated_performance.items(), key=lambda x: x[1])
            bottom_product = min(aggregated_performance.items(), key=lambda x: x[1])
        else:
            top_product = bottom_product = (None, 0)
        
        return {
            'product_count': len(all_products),
            'products': list(all_products),
            'aggregated_performance': aggregated_performance,
            'top_product': top_product[0],
            'top_product_revenue': top_product[1],
            'bottom_product': bottom_product[0],
            'bottom_product_revenue': bottom_product[1],
            'regional_breakdown': highest_lowest,
            'summary': f"Analyzed {len(all_products)} products. Top performer: {top_product[0]} (₹{top_product[1]:.1f} Cr), Lowest: {bottom_product[0]} (₹{bottom_product[1]:.1f} Cr)"
        }
    
    @staticmethod
    def calculate_profitability_metrics(dataset, quarter: str, year: int) -> Dict[str, any]:
        """Calculate comprehensive profitability metrics"""
        profit_data = dataset.get_quarterly_profit_data(quarter, year)
        cost_data = dataset.get_quarterly_cost_data(quarter, year)
        revenue_data = dataset.get_quarterly_breakdown(quarter, year)
        
        if not profit_data or not cost_data or not revenue_data:
            return {
                'total_profit': 0,
                'total_cost': 0,
                'total_revenue': 0,
                'overall_margin': 0,
                'regional_margins': {},
                'summary': 'No profitability data available.'
            }
        
        total_profit = sum(profit_data.values())
        total_cost = sum(cost_data.values())
        total_revenue = sum(revenue_data.values())
        
        # Calculate regional profit margins
        regional_margins = {}
        for region in revenue_data.keys():
            revenue = revenue_data.get(region, 0)
            profit = profit_data.get(region, 0)
            margin = (profit / revenue) * 100 if revenue > 0 else 0
            regional_margins[region] = round(margin, 2)
        
        overall_margin = (total_profit / total_revenue) * 100 if total_revenue > 0 else 0
        
        # Find best and worst performing regions by margin
        if regional_margins:
            best_margin_region = max(regional_margins.items(), key=lambda x: x[1])
            worst_margin_region = min(regional_margins.items(), key=lambda x: x[1])
        else:
            best_margin_region = worst_margin_region = (None, 0)
        
        return {
            'total_profit': total_profit,
            'total_cost': total_cost,
            'total_revenue': total_revenue,
            'overall_margin': round(overall_margin, 2),
            'regional_margins': regional_margins,
            'best_margin_region': best_margin_region[0],
            'best_margin': best_margin_region[1],
            'worst_margin_region': worst_margin_region[0],
            'worst_margin': worst_margin_region[1],
            'summary': f"Overall profit margin: {overall_margin:.1f}%. Best region: {best_margin_region[0]} ({best_margin_region[1]:.1f}%), Worst: {worst_margin_region[0]} ({worst_margin_region[1]:.1f}%)"
        }
    
    @staticmethod
    def format_currency(amount: float, currency: str = "₹") -> str:
        """Format currency amount with appropriate suffix"""
        if amount >= 10000000:  # 1 Cr
            return f"{currency}{amount/10000000:.1f} Cr"
        elif amount >= 100000:  # 1 Lakh
            return f"{currency}{amount/100000:.1f} L"
        else:
            return f"{currency}{amount:,.0f}"
    
    @staticmethod
    def generate_summary_text(comparison_data: Dict[str, any]) -> str:
        """Generate natural language summary of comparison data with enhanced metrics"""
        # Handle case where comparison_data might be empty or have different structure
        if not comparison_data:
            return "Revenue analysis completed. No comparison data available."
        
        # Try to extract data from comparison_data
        if 'current_period' in comparison_data and 'previous_period' in comparison_data:
            current_period = comparison_data['current_period']
            previous_period = comparison_data['previous_period']
            current_revenue = comparison_data.get('current_revenue', 0)
            previous_revenue = comparison_data.get('previous_revenue', 0)
            growth_rate = comparison_data.get('growth_rate', 0)
            
            # Enhanced metrics
            current_profit = comparison_data.get('current_profit', 0)
            previous_profit = comparison_data.get('previous_profit', 0)
            profit_growth = comparison_data.get('profit_growth_rate', 0)
            anomalies_current = comparison_data.get('anomalies_current', 0)
            anomalies_previous = comparison_data.get('anomalies_previous', 0)
            
            current_formatted = FinancialCalculator.format_currency(current_revenue)
            previous_formatted = FinancialCalculator.format_currency(previous_revenue)
            current_profit_formatted = FinancialCalculator.format_currency(current_profit)
            previous_profit_formatted = FinancialCalculator.format_currency(previous_profit)
            
            summary = f"Revenue for {current_period} was {current_formatted}, compared to {previous_formatted} in {previous_period}. "
            
            if growth_rate > 0:
                summary += f"This represents a {growth_rate:.1f}% growth. "
            elif growth_rate < 0:
                summary += f"This represents a {abs(growth_rate):.1f}% decline. "
            else:
                summary += "Revenue remained unchanged. "
            
            # Add profit analysis
            if current_profit > 0 and previous_profit > 0:
                summary += f"Profit for {current_period} was {current_profit_formatted} ({profit_growth:+.1f}% vs {previous_period}). "
            
            # Add anomaly analysis
            if anomalies_current > 0:
                summary += f"Detected {anomalies_current} revenue anomalies in {current_period}. "
            if anomalies_previous > 0:
                summary += f"Previous period had {anomalies_previous} anomalies. "
            
            return summary
        
        # Fallback for other data structures
        return "Revenue analysis completed with enhanced metrics including profit, cost, anomalies, and product performance data."
    
    @staticmethod
    def identify_trends(quarterly_data: List[Tuple[str, int, float]]) -> Dict[str, str]:
        """Identify trends in quarterly data with enhanced analysis"""
        if len(quarterly_data) < 2:
            return {"trend": "Insufficient data for trend analysis"}
        
        revenues = [data[2] for data in quarterly_data]
        
        # Calculate growth rates
        growth_rates = []
        for i in range(1, len(revenues)):
            growth_rate = FinancialCalculator.calculate_growth_rate(revenues[i], revenues[i-1])
            growth_rates.append(growth_rate)
        
        # Determine trend
        avg_growth = sum(growth_rates) / len(growth_rates)
        
        if avg_growth > 5:
            trend = "Strong upward trend"
        elif avg_growth > 0:
            trend = "Moderate upward trend"
        elif avg_growth > -5:
            trend = "Slight decline"
        else:
            trend = "Significant decline"
        
        # Check for volatility
        volatility = sum(abs(rate - avg_growth) for rate in growth_rates) / len(growth_rates)
        
        if volatility > 10:
            trend += " with high volatility"
        elif volatility > 5:
            trend += " with moderate volatility"
        else:
            trend += " with stable growth"
        
        return {
            "trend": trend,
            "average_growth_rate": round(avg_growth, 2),
            "volatility": round(volatility, 2),
            "periods_analyzed": len(quarterly_data)
        } 
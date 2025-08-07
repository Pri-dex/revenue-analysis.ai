#!/usr/bin/env python3
"""
Test script to demonstrate enhanced revenue data with new attributes:
- Growth rate
- Profit and cost data
- Anomaly detection
- Product performance (highest and lowest products)
"""

from analytics_engine import BusinessAnalyticsEngine
from data_model import RevenueDataset
from financial_calculator import FinancialCalculator

def test_enhanced_revenue_data():
    """Test the enhanced revenue data with all new attributes"""
    
    print("=" * 80)
    print("ENHANCED REVENUE DATA TEST")
    print("=" * 80)
    
    # Initialize components
    dataset = RevenueDataset()
    calculator = FinancialCalculator()
    engine = BusinessAnalyticsEngine()
    
    # Test 1: Display sample data with enhanced attributes
    print("\n1. SAMPLE DATA WITH ENHANCED ATTRIBUTES")
    print("-" * 50)
    
    # Show a few sample data points with all attributes
    sample_data = dataset.data[:4]  # First 4 data points
    for data_point in sample_data:
        print(f"\n{data_point.quarter} {data_point.year} - {data_point.region}:")
        print(f"  Revenue: ₹{data_point.revenue:.1f} Cr")
        print(f"  Growth Rate: {data_point.growth_rate}%" if data_point.growth_rate else "  Growth Rate: N/A (first period)")
        print(f"  Profit: ₹{data_point.profit:.1f} Cr")
        print(f"  Cost: ₹{data_point.cost:.1f} Cr")
        print(f"  Profit Margin: {data_point.profit_margin:.1f}%")
        print(f"  Anomaly: {'Yes' if data_point.is_anomaly else 'No'} (Score: {data_point.anomaly_score})")
        print(f"  Highest Product: {data_point.highest_product}")
        print(f"  Lowest Product: {data_point.lowest_product}")
        print(f"  Product Performance: {data_point.product_performance}")
    
    # Test 2: Profitability Analysis
    print("\n\n2. PROFITABILITY ANALYSIS")
    print("-" * 50)
    
    quarter = "Q3"
    year = 2024
    profitability = calculator.calculate_profitability_metrics(dataset, quarter, year)
    
    print(f"Profitability Analysis for {quarter} {year}:")
    print(f"  Total Revenue: ₹{profitability['total_revenue']:.1f} Cr")
    print(f"  Total Profit: ₹{profitability['total_profit']:.1f} Cr")
    print(f"  Total Cost: ₹{profitability['total_cost']:.1f} Cr")
    print(f"  Overall Profit Margin: {profitability['overall_margin']:.1f}%")
    print(f"  Best Margin Region: {profitability['best_margin_region']} ({profitability['best_margin']:.1f}%)")
    print(f"  Worst Margin Region: {profitability['worst_margin_region']} ({profitability['worst_margin']:.1f}%)")
    print(f"  Regional Margins: {profitability['regional_margins']}")
    
    # Test 3: Anomaly Detection
    print("\n\n3. ANOMALY DETECTION")
    print("-" * 50)
    
    anomaly_analysis = calculator.analyze_anomalies(dataset, quarter, year)
    
    print(f"Anomaly Analysis for {quarter} {year}:")
    print(f"  Anomaly Count: {anomaly_analysis['anomaly_count']}")
    print(f"  Average Anomaly Score: {anomaly_analysis['average_anomaly_score']}")
    print(f"  Regions Affected: {anomaly_analysis['regions_affected']}")
    print(f"  Summary: {anomaly_analysis['summary']}")
    
    if anomaly_analysis['anomalies']:
        print("  Anomaly Details:")
        for anomaly in anomaly_analysis['anomalies']:
            print(f"    {anomaly['region']}: Revenue ₹{anomaly['revenue']:.1f} Cr, Score {anomaly['anomaly_score']}")
    
    # Test 4: Product Performance Analysis
    print("\n\n4. PRODUCT PERFORMANCE ANALYSIS")
    print("-" * 50)
    
    product_analysis = calculator.analyze_product_performance(dataset, quarter, year)
    
    print(f"Product Performance Analysis for {quarter} {year}:")
    print(f"  Product Count: {product_analysis['product_count']}")
    print(f"  Products: {product_analysis['products']}")
    print(f"  Top Product: {product_analysis['top_product']} (₹{product_analysis['top_product_revenue']:.1f} Cr)")
    print(f"  Bottom Product: {product_analysis['bottom_product']} (₹{product_analysis['bottom_product_revenue']:.1f} Cr)")
    print(f"  Summary: {product_analysis['summary']}")
    
    print("  Regional Product Breakdown:")
    for region, products in product_analysis['regional_breakdown'].items():
        print(f"    {region}: Highest={products['highest']}, Lowest={products['lowest']}")
    
    # Test 5: Enhanced Analytics Engine
    print("\n\n5. ENHANCED ANALYTICS ENGINE")
    print("-" * 50)
    
    test_queries = [
        "Compare Q3 2024 revenue with Q2 2024",
        "Show me Q3 2024 revenue analysis",
        "What's the profit margin for Q3 2024?",
        "Are there any anomalies in Q3 2024?",
        "Which products performed best in Q3 2024?"
    ]
    
    for query in test_queries:
        print(f"\nQuery: {query}")
        print("-" * 30)
        
        try:
            detailed_response = engine.get_detailed_analysis(query)
            formatted_response = engine.format_response_for_dashboard(detailed_response)
            print(formatted_response)
        except Exception as e:
            print(f"Error: {e}")
    
    # Test 6: Growth Rate Analysis
    print("\n\n6. GROWTH RATE ANALYSIS")
    print("-" * 50)
    
    # Compare Q3 2024 vs Q2 2024
    comparison = calculator.compare_quarters(dataset, "Q3", 2024, "Q2", 2024)
    
    print(f"Growth Analysis (Q3 2024 vs Q2 2024):")
    print(f"  Revenue Growth: {comparison['growth_rate']:.1f}%")
    print(f"  Profit Growth: {comparison['profit_growth_rate']:.1f}%")
    print(f"  Cost Growth: {comparison['cost_growth_rate']:.1f}%")
    print(f"  Anomalies: {comparison['anomalies_current']} vs {comparison['anomalies_previous']}")
    
    print("  Regional Growth Rates:")
    for region, growth in comparison['regional_growth'].items():
        print(f"    {region}: {growth:.1f}%")
    
    print("  Regional Profit Growth:")
    for region, growth in comparison['regional_profit_growth'].items():
        print(f"    {region}: {growth:.1f}%")
    
    # Test 7: Comprehensive Financial Data
    print("\n\n7. COMPREHENSIVE FINANCIAL DATA")
    print("-" * 50)
    
    financial_data = calculator.calculate_quarterly_revenue_data(dataset, quarter, year)
    
    print(f"Comprehensive Financial Data for {quarter} {year}:")
    print(f"  Total Revenue: ₹{financial_data['total']:.1f} Cr")
    print(f"  Total Profit: ₹{financial_data['total_profit']:.1f} Cr")
    print(f"  Total Cost: ₹{financial_data['total_cost']:.1f} Cr")
    print(f"  Profit Margin: {financial_data['profit_margin']:.1f}%")
    print(f"  Top Revenue Region: {financial_data['top_region']}")
    print(f"  Bottom Revenue Region: {financial_data['bottom_region']}")
    print(f"  Top Profit Region: {financial_data['top_profit_region']}")
    print(f"  Top Cost Region: {financial_data['top_cost_region']}")
    
    print("\n" + "=" * 80)
    print("ENHANCED REVENUE DATA TEST COMPLETED")
    print("=" * 80)

if __name__ == "__main__":
    test_enhanced_revenue_data() 
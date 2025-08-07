#!/usr/bin/env python3
"""
Test script to verify the comparison between Q1 2025 and Q1 2024 works correctly
"""

from analytics_engine import BusinessAnalyticsEngine
from data_model import RevenueDataset
from financial_calculator import FinancialCalculator

def test_q1_comparison():
    """Test the specific comparison between Q1 2025 and Q1 2024"""
    
    print("=" * 80)
    print("TESTING Q1 2025 vs Q1 2024 COMPARISON")
    print("=" * 80)
    
    # Initialize components
    engine = BusinessAnalyticsEngine()
    dataset = RevenueDataset()
    calculator = FinancialCalculator()
    
    # Test the specific query
    query = "compare q1 2025 and q1 2024"
    print(f"\nQuery: {query}")
    print("-" * 50)
    
    try:
        # Get detailed analysis
        detailed_response = engine.get_detailed_analysis(query)
        formatted_response = engine.format_response_for_dashboard(detailed_response)
        print("ANALYSIS RESULTS:")
        print(formatted_response)
        
        # Show the parsed query details
        parsed_query = detailed_response['analysis_details']['parsed_query']
        print(f"\nPARSED QUERY DETAILS:")
        print(f"  Quarters: {parsed_query.get('quarters', [])}")
        print(f"  Years: {parsed_query.get('years', [])}")
        print(f"  Analysis Type: {parsed_query.get('analysis_type', 'unknown')}")
        
        # Show comparison data
        comparison_data = detailed_response['analysis_details']['comparison_data']
        if comparison_data:
            print(f"\nCOMPARISON DATA:")
            print(f"  Current Period: {comparison_data.get('current_period', 'N/A')}")
            print(f"  Previous Period: {comparison_data.get('previous_period', 'N/A')}")
            print(f"  Revenue Growth: {comparison_data.get('growth_rate', 0):.1f}%")
            print(f"  Profit Growth: {comparison_data.get('profit_growth_rate', 0):.1f}%")
            
            # Show regional growth
            regional_growth = comparison_data.get('regional_growth', {})
            if regional_growth:
                print(f"  Regional Growth Rates:")
                for region, growth in regional_growth.items():
                    print(f"    {region}: {growth:.1f}%")
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
    
    # Also test the direct comparison using the calculator
    print(f"\n" + "=" * 80)
    print("DIRECT CALCULATOR COMPARISON")
    print("=" * 80)
    
    try:
        comparison = calculator.compare_quarters(dataset, "Q1", 2025, "Q1", 2024)
        
        print(f"Direct Comparison Results:")
        print(f"  Current Period: {comparison['current_period']}")
        print(f"  Previous Period: {comparison['previous_period']}")
        print(f"  Current Revenue: ₹{comparison['current_revenue']:.1f} Cr")
        print(f"  Previous Revenue: ₹{comparison['previous_revenue']:.1f} Cr")
        print(f"  Revenue Growth: {comparison['growth_rate']:.1f}%")
        print(f"  Profit Growth: {comparison['profit_growth_rate']:.1f}%")
        print(f"  Cost Growth: {comparison['cost_growth_rate']:.1f}%")
        
        print(f"  Regional Growth:")
        for region, growth in comparison['regional_growth'].items():
            print(f"    {region}: {growth:.1f}%")
            
    except Exception as e:
        print(f"Error in direct comparison: {e}")
        import traceback
        traceback.print_exc()
    
    # Test data availability
    print(f"\n" + "=" * 80)
    print("DATA AVAILABILITY CHECK")
    print("=" * 80)
    
    q1_2025_revenue = dataset.get_quarterly_revenue("Q1", 2025)
    q1_2024_revenue = dataset.get_quarterly_revenue("Q1", 2024)
    
    print(f"Q1 2025 Total Revenue: ₹{q1_2025_revenue:.1f} Cr")
    print(f"Q1 2024 Total Revenue: ₹{q1_2024_revenue:.1f} Cr")
    print(f"Growth: {((q1_2025_revenue - q1_2024_revenue) / q1_2024_revenue) * 100:.1f}%")
    
    print(f"\n" + "=" * 80)
    print("TEST COMPLETED")
    print("=" * 80)

if __name__ == "__main__":
    test_q1_comparison() 
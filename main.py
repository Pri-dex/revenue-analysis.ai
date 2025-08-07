#!/usr/bin/env python3
"""
Business Analytics Assistant for Revenue Reporting Dashboard
"""

from analytics_engine import BusinessAnalyticsEngine
import json

def main():
    """Main function to demonstrate the business analytics assistant"""
    
    # Initialize the analytics engine
    engine = BusinessAnalyticsEngine()
    
    # The user query from the task
    user_query = "Compare this quarter's revenue with last year."
    
    print("=" * 60)
    print("BUSINESS ANALYTICS ASSISTANT")
    print("=" * 60)
    print(f"User Query: {user_query}")
    print("-" * 60)
    
    # Process the query
    try:
        # Get detailed analysis
        detailed_response = engine.get_detailed_analysis(user_query)
        
        # Format for dashboard
        dashboard_response = engine.format_response_for_dashboard(detailed_response)
        
        print("ANALYSIS RESULTS:")
        print("-" * 60)
        
        # Display the formatted response
        print(dashboard_response)
        
        print("\n" + "=" * 60)
        print("DETAILED BREAKDOWN:")
        print("=" * 60)
        
        # Display additional insights
        if 'regional_breakdown' in detailed_response:
            print(f"\nRegional Breakdown:")
            for region, revenue in detailed_response['regional_breakdown'].items():
                print(f"  {region}: ₹{revenue:.1f} Cr")
        
        if 'regional_insights' in detailed_response:
            print(f"\nRegional Insights: {detailed_response['regional_insights']}")
        
        # Display analysis details
        analysis_details = detailed_response['analysis_details']
        print(f"\nAnalysis Type: {analysis_details['parsed_query']['analysis_type']}")
        print(f"Comparison Data: {analysis_details['comparison_data']}")
        
        # Chart recommendation details
        chart_rec = analysis_details['chart_recommendation']
        print(f"\nChart Recommendation: {chart_rec['chart_type']}")
        print(f"Chart Description: {chart_rec['description']}")
        
    except Exception as e:
        print(f"Error processing query: {e}")
        import traceback
        traceback.print_exc()

def test_additional_queries():
    """Test additional queries to demonstrate the system's capabilities"""
    
    engine = BusinessAnalyticsEngine()
    
    test_queries = [
        "Show me Q2 revenue for 2024",
        "Compare Q1 and Q2 of this year",
        "What's the revenue trend over the last 4 quarters?",
        "Show regional breakdown for Q3 2024"
    ]
    
    print("\n" + "=" * 60)
    print("ADDITIONAL QUERY TESTS")
    print("=" * 60)
    
    for i, query in enumerate(test_queries, 1):
        print(f"\nTest {i}: {query}")
        print("-" * 40)
        
        try:
            response = engine.process_query(query)
            dashboard_response = engine.format_response_for_dashboard(response)
            print(dashboard_response)
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
    
    # Uncomment the line below to run additional tests
    # test_additional_queries() 
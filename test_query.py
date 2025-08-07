#!/usr/bin/env python3
"""
Test script to demonstrate the exact output format requested in the task
"""

from analytics_engine import BusinessAnalyticsEngine
import json

def test_user_query():
    """Test the specific user query from the task"""
    
    # Initialize the analytics engine
    engine = BusinessAnalyticsEngine()
    
    # The user query from the task
    user_query = "Compare this quarter's revenue with last year."
    
    print("User Query:", user_query)
    print("-" * 50)
    
    # Process the query
    response = engine.process_query(user_query)
    
    # Format for dashboard (exact format requested)
    dashboard_response = engine.format_response_for_dashboard(response)
    
    print("OUTPUT (exact format requested):")
    print(dashboard_response)
    
    # Also show the parsed JSON for verification
    parsed_response = json.loads(dashboard_response)
    print("\nVERIFICATION:")
    print(f"Summary: {parsed_response['summary']}")
    print(f"Data: {parsed_response['data']}")
    print(f"Insight: {parsed_response['insight']}")
    print(f"Chart Type: {parsed_response['chart_type']}")

if __name__ == "__main__":
    test_user_query() 
# Business Analytics Assistant for Revenue Reporting Dashboard

A comprehensive business intelligence system that processes natural language queries and provides detailed revenue analysis with chart recommendations. Built with React frontend, Node.js backend, and MongoDB database.

## Features

- **Natural Language Query Processing**: Understands business queries in plain English
- **Financial Calculations**: Performs growth rate analysis, CAGR calculations, and currency formatting
- **Smart Chart Recommendations**: Suggests the best visualization type based on data characteristics
- **Regional Analysis**: Provides breakdown by geographical regions
- **Comprehensive Insights**: Generates actionable business insights

## System Architecture

The system consists of several key components:

### 1. Data Model (`data_model.py`)
- `RevenueData`: Data class for revenue data points
- `RevenueDataset`: Manages and provides access to revenue data
- Includes sample data for demonstration

### 2. Query Parser (`query_parser.py`)
- `QueryParser`: Parses natural language queries
- Extracts quarters, years, comparison types, and metrics
- Supports various query patterns and formats

### 3. Financial Calculator (`financial_calculator.py`)
- `FinancialCalculator`: Performs financial calculations
- Growth rate calculations, CAGR, currency formatting
- Generates natural language summaries

### 4. Chart Recommender (`chart_recommender.py`)
- `ChartRecommender`: Recommends optimal chart types
- Considers data characteristics and analysis type
- Provides chart configurations and justifications

### 5. Analytics Engine (`analytics_engine.py`)
- `BusinessAnalyticsEngine`: Main orchestrator
- Coordinates all components
- Generates comprehensive analysis responses

## Installation

1. Clone the repository
2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

```python
from analytics_engine import BusinessAnalyticsEngine

# Initialize the engine
engine = BusinessAnalyticsEngine()

# Process a query
query = "Compare this quarter's revenue with last year."
response = engine.process_query(query)

# Get formatted response for dashboard
dashboard_response = engine.format_response_for_dashboard(response)
print(dashboard_response)
```

### Running the Demo

```bash
python main.py
```

This will process the example query: "Compare this quarter's revenue with last year."

## Query Examples

The system supports various types of queries:

- **Year-over-Year Comparison**: "Compare this quarter's revenue with last year"
- **Quarter-over-Quarter**: "Compare Q1 and Q2 of this year"
- **Specific Periods**: "Show me Q2 revenue for 2024"
- **Trend Analysis**: "What's the revenue trend over the last 4 quarters?"
- **Regional Analysis**: "Show regional breakdown for Q3 2024"

## Output Format

The system returns responses in the following JSON format:

```json
{
  "summary": "Q2 2024: ₹12.4 Cr | Q2 2023: ₹10.7 Cr. Growth: 15.88%",
  "data": {
    "Q2 2024": 12.4,
    "Q2 2023": 10.7
  },
  "insight": "Strong year-over-year growth of 15.9% driven by market expansion.",
  "chart_type": "bar"
}
```

## Chart Recommendations

The system intelligently recommends chart types based on:

- **Analysis Type**: Year-over-year, quarter-over-quarter, trend analysis
- **Data Characteristics**: Number of data points, regional breakdown
- **Growth Patterns**: High vs. low growth rates

### Chart Types Supported:
- **Bar Charts**: For clear period comparisons
- **Line Charts**: For trend analysis and time series
- **Pie Charts**: For regional breakdowns
- **Tables**: For detailed numerical comparisons

## Sample Data

The system includes sample revenue data for:
- **Time Period**: Q1 2023 to Q3 2024
- **Regions**: North, South, East, West
- **Revenue Range**: ₹6.9 Cr to ₹14.0 Cr per quarter

## Extending the System

### Adding New Query Patterns

1. Update `QueryParser` with new regex patterns
2. Add corresponding logic in `parse_query` method

### Adding New Chart Types

1. Update `ChartRecommender` with new chart rules
2. Add chart configuration in `_generate_chart_config`

### Adding New Data Sources

1. Extend `RevenueDataset` class
2. Implement data loading methods
3. Update data access patterns

## Dependencies

- `pandas`: Data manipulation
- `numpy`: Numerical computations
- `matplotlib`: Chart generation (optional)
- `seaborn`: Statistical visualizations (optional)
- `plotly`: Interactive charts (optional)
- `python-dateutil`: Date utilities

## License

This project is for educational and demonstration purposes.

## Contributing

Feel free to extend the system with additional features:
- More query patterns
- Additional chart types
- Enhanced financial calculations
- Integration with external data sources 
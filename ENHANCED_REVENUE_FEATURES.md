# Enhanced Revenue Data Features

## Overview
The revenue data system has been significantly enhanced with additional attributes to provide comprehensive business intelligence and analytics capabilities.

## New Revenue Data Attributes

### 1. Growth Rate Analysis
- **Attribute**: `growth_rate`
- **Type**: `Optional[float]`
- **Description**: Calculated percentage growth rate compared to the previous period
- **Calculation**: `((current_revenue - previous_revenue) / previous_revenue) * 100`
- **Example**: `15.2%` growth from Q2 to Q3

### 2. Profit and Cost Data
- **Attribute**: `profit`
- **Type**: `Optional[float]`
- **Description**: Calculated profit amount for the period
- **Calculation**: `revenue - cost`

- **Attribute**: `cost`
- **Type**: `Optional[float]`
- **Description**: Calculated cost amount for the period
- **Calculation**: Based on cost ratios (varies by quarter: 65% to 57%)

- **Attribute**: `profit_margin`
- **Type**: `Optional[float]`
- **Description**: Profit margin percentage
- **Calculation**: `(profit / revenue) * 100`
- **Example**: `43.0%` profit margin

### 3. Anomaly Detection
- **Attribute**: `is_anomaly`
- **Type**: `bool`
- **Description**: Flag indicating if the revenue data point is an anomaly
- **Detection Method**: Statistical analysis using z-score (threshold: 2.0 standard deviations)

- **Attribute**: `anomaly_score`
- **Type**: `Optional[float]`
- **Description**: Z-score indicating how far the value deviates from the mean
- **Example**: `2.5` indicates significant deviation

### 4. Product Performance Analysis
- **Attribute**: `product_performance`
- **Type**: `Optional[Dict[str, float]]`
- **Description**: Revenue breakdown by product category
- **Products**: Software, Hardware, Services, Consulting, Training
- **Example**: `{'Software': 2.28, 'Hardware': 1.26, 'Services': 0.97, ...}`

- **Attribute**: `highest_product`
- **Type**: `Optional[str]`
- **Description**: Product category with highest revenue in the period
- **Example**: `"Software"`

- **Attribute**: `lowest_product`
- **Type**: `Optional[str]`
- **Description**: Product category with lowest revenue in the period
- **Example**: `"Hardware"`

## Enhanced Analytics Capabilities

### 1. Profitability Analysis
```python
profitability = calculator.calculate_profitability_metrics(dataset, quarter, year)
```
- Total revenue, profit, and cost calculations
- Regional profit margin analysis
- Best and worst performing regions by margin
- Overall profitability metrics

### 2. Anomaly Detection
```python
anomalies = calculator.analyze_anomalies(dataset, quarter, year)
```
- Statistical anomaly detection using z-scores
- Anomaly count and average scores
- Regional anomaly analysis
- Detailed anomaly reporting

### 3. Product Performance Analysis
```python
products = calculator.analyze_product_performance(dataset, quarter, year)
```
- Product revenue aggregation across regions
- Top and bottom performing products
- Regional product breakdown
- Product performance trends

### 4. Enhanced Growth Analysis
```python
comparison = calculator.compare_quarters(dataset, quarter1, year1, quarter2, year2)
```
- Revenue growth rates
- Profit growth rates
- Cost growth rates
- Regional growth comparisons
- Anomaly comparison between periods

## Sample Data Structure

```python
@dataclass
class RevenueData:
    quarter: str                    # "Q3"
    year: int                       # 2024
    revenue: float                  # 13.2
    region: Optional[str]           # "North"
    date: Optional[date]            # 2024-09-30
    
    # Enhanced Attributes
    growth_rate: Optional[float]    # 6.5%
    profit: Optional[float]         # 5.68 Cr
    cost: Optional[float]           # 7.52 Cr
    profit_margin: Optional[float]  # 43.0%
    is_anomaly: bool                # False
    anomaly_score: Optional[float]  # 1.79
    product_performance: Optional[Dict[str, float]]  # {'Software': 2.28, ...}
    highest_product: Optional[str]  # "Software"
    lowest_product: Optional[str]   # "Hardware"
```

## Usage Examples

### 1. Basic Revenue Analysis
```python
# Get revenue with all enhanced metrics
revenue_data = dataset.get_quarterly_revenue("Q3", 2024, "North")
# Returns: 13.2 Cr
```

### 2. Profitability Analysis
```python
# Get comprehensive profitability metrics
profitability = calculator.calculate_profitability_metrics(dataset, "Q3", 2024)
print(f"Profit Margin: {profitability['overall_margin']:.1f}%")
# Output: Profit Margin: 43.0%
```

### 3. Anomaly Detection
```python
# Find anomalies in a period
anomalies = dataset.get_anomalies("Q3", 2024)
for anomaly in anomalies:
    print(f"Anomaly in {anomaly.region}: Score {anomaly.anomaly_score}")
```

### 4. Product Performance
```python
# Get product performance analysis
products = calculator.analyze_product_performance(dataset, "Q3", 2024)
print(f"Top Product: {products['top_product']}")
print(f"Bottom Product: {products['bottom_product']}")
```

### 5. Enhanced Analytics Engine
```python
# Get comprehensive analysis with all metrics
engine = BusinessAnalyticsEngine()
response = engine.get_detailed_analysis("Compare Q3 2024 with Q2 2024")
# Includes revenue, profit, anomalies, and product performance
```

## Benefits

1. **Comprehensive Financial Analysis**: Now includes profit, cost, and margin analysis
2. **Anomaly Detection**: Automatic identification of unusual revenue patterns
3. **Product Intelligence**: Detailed product performance tracking
4. **Growth Tracking**: Automated growth rate calculations
5. **Enhanced Insights**: More detailed business intelligence and recommendations
6. **Better Decision Making**: More data points for informed business decisions

## Data Coverage

The enhanced system includes data for:
- **Periods**: Q1 2023 to Q3 2024
- **Regions**: North, South, East, West
- **Products**: Software, Hardware, Services, Consulting, Training
- **Metrics**: Revenue, Profit, Cost, Growth, Anomalies, Product Performance

## Technical Implementation

- **Data Model**: Enhanced `RevenueData` class with new attributes
- **Calculations**: New methods in `FinancialCalculator` class
- **Analytics**: Enhanced `BusinessAnalyticsEngine` with comprehensive analysis
- **Sample Data**: Realistic sample data with varying cost ratios and product performance
- **Anomaly Detection**: Statistical analysis using z-scores
- **Growth Calculation**: Automated quarter-over-quarter and year-over-year analysis 
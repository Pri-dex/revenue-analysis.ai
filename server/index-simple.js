const express = require('express');
const cors = require('cors');
const natural = require('natural');
const moment = require('moment');

const app = express();
const PORT = process.env.PORT || 5000;

// Middleware
app.use(cors());
app.use(express.json());

// Sample data (in-memory for testing)
const sampleData = [
  // Q1 2023
  { quarter: 'Q1', year: 2023, region: 'North', revenue: 9.2 },
  { quarter: 'Q1', year: 2023, region: 'South', revenue: 8.5 },
  { quarter: 'Q1', year: 2023, region: 'East', revenue: 7.8 },
  { quarter: 'Q1', year: 2023, region: 'West', revenue: 6.9 },
  
  // Q2 2023
  { quarter: 'Q2', year: 2023, region: 'North', revenue: 10.7 },
  { quarter: 'Q2', year: 2023, region: 'South', revenue: 9.8 },
  { quarter: 'Q2', year: 2023, region: 'East', revenue: 8.9 },
  { quarter: 'Q2', year: 2023, region: 'West', revenue: 7.6 },
  
  // Q3 2023
  { quarter: 'Q3', year: 2023, region: 'North', revenue: 11.3 },
  { quarter: 'Q3', year: 2023, region: 'South', revenue: 10.2 },
  { quarter: 'Q3', year: 2023, region: 'East', revenue: 9.1 },
  { quarter: 'Q3', year: 2023, region: 'West', revenue: 8.4 },
  
  // Q4 2023
  { quarter: 'Q4', year: 2023, region: 'North', revenue: 12.1 },
  { quarter: 'Q4', year: 2023, region: 'South', revenue: 11.5 },
  { quarter: 'Q4', year: 2023, region: 'East', revenue: 10.3 },
  { quarter: 'Q4', year: 2023, region: 'West', revenue: 9.2 },
  
  // Q1 2024
  { quarter: 'Q1', year: 2024, region: 'North', revenue: 10.8 },
  { quarter: 'Q1', year: 2024, region: 'South', revenue: 11.2 },
  { quarter: 'Q1', year: 2024, region: 'East', revenue: 9.5 },
  { quarter: 'Q1', year: 2024, region: 'West', revenue: 8.1 },
  
  // Q2 2024
  { quarter: 'Q2', year: 2024, region: 'North', revenue: 12.4 },
  { quarter: 'Q2', year: 2024, region: 'South', revenue: 13.1 },
  { quarter: 'Q2', year: 2024, region: 'East', revenue: 10.8 },
  { quarter: 'Q2', year: 2024, region: 'West', revenue: 9.5 },
  
  // Q3 2024
  { quarter: 'Q3', year: 2024, region: 'North', revenue: 13.2 },
  { quarter: 'Q3', year: 2024, region: 'South', revenue: 14.0 },
  { quarter: 'Q3', year: 2024, region: 'East', revenue: 11.5 },
  { quarter: 'Q3', year: 2024, region: 'West', revenue: 10.2 }
];

// Helper functions
function getQuarterlyRevenue(quarter, year, region = null) {
  let filtered = sampleData.filter(item => item.quarter === quarter && item.year === year);
  if (region) {
    filtered = filtered.filter(item => item.region === region);
  }
  return filtered.reduce((sum, item) => sum + item.revenue, 0);
}

function getRegionalBreakdown(quarter, year) {
  const regions = ['North', 'South', 'East', 'West'];
  const breakdown = {};
  regions.forEach(region => {
    breakdown[region] = getQuarterlyRevenue(quarter, year, region);
  });
  return breakdown;
}

// Natural language query parser
class QueryParser {
  constructor() {
    this.tokenizer = new natural.WordTokenizer();
  }

  parseQuery(query) {
    const tokens = this.tokenizer.tokenize(query.toLowerCase());
    const parsed = {
      quarters: [],
      years: [],
      comparisonType: 'year_over_year',
      metric: 'revenue'
    };

    // Extract quarters
    if (tokens.includes('this') && tokens.includes('quarter')) {
      parsed.quarters.push(this.getCurrentQuarter());
    } else if (tokens.includes('last') && tokens.includes('quarter')) {
      parsed.quarters.push(this.getPreviousQuarter());
    } else {
      // Extract specific quarters
      tokens.forEach(token => {
        if (token.match(/q[1-4]/i)) {
          parsed.quarters.push(token.toUpperCase());
        }
      });
    }

    // Extract years
    if (tokens.includes('this') && tokens.includes('year')) {
      parsed.years.push(moment().year());
    } else if (tokens.includes('last') && tokens.includes('year')) {
      parsed.years.push(moment().year() - 1);
    } else {
      // Extract specific years
      tokens.forEach(token => {
        if (token.match(/20\d{2}/)) {
          parsed.years.push(parseInt(token));
        }
      });
    }

    // Default values if none found
    if (parsed.quarters.length === 0) {
      parsed.quarters.push(this.getCurrentQuarter());
    }
    if (parsed.years.length === 0) {
      parsed.years = [moment().year(), moment().year() - 1];
    }

    return parsed;
  }

  getCurrentQuarter() {
    const month = moment().month() + 1;
    if (month <= 3) return 'Q1';
    if (month <= 6) return 'Q2';
    if (month <= 9) return 'Q3';
    return 'Q4';
  }

  getPreviousQuarter() {
    const current = this.getCurrentQuarter();
    const quarters = ['Q1', 'Q2', 'Q3', 'Q4'];
    const currentIndex = quarters.indexOf(current);
    return quarters[(currentIndex - 1 + 4) % 4];
  }
}

// Financial calculator
class FinancialCalculator {
  static calculateGrowthRate(current, previous) {
    if (previous === 0) return 0;
    return ((current - previous) / previous) * 100;
  }

  static formatCurrency(amount) {
    if (amount >= 10000000) {
      return `₹${(amount / 10000000).toFixed(1)} Cr`;
    } else if (amount >= 100000) {
      return `₹${(amount / 100000).toFixed(1)} L`;
    }
    return `₹${amount.toLocaleString()}`;
  }
}

// Chart recommender
class ChartRecommender {
  static recommendChart(analysisType, dataPoints) {
    if (dataPoints > 2) return 'line';
    if (analysisType === 'year_over_year') return 'bar';
    return 'bar';
  }
}

// API Routes
app.post('/api/analyze', async (req, res) => {
  try {
    const { query } = req.body;
    const parser = new QueryParser();
    const parsed = parser.parseQuery(query);

    // Get current and previous year data
    const currentQuarter = parsed.quarters[0];
    const currentYear = parsed.years[0];
    const previousYear = parsed.years[1] || currentYear - 1;

    const currentRevenue = getQuarterlyRevenue(currentQuarter, currentYear);
    const previousRevenue = getQuarterlyRevenue(currentQuarter, previousYear);
    const growthRate = FinancialCalculator.calculateGrowthRate(currentRevenue, previousRevenue);

    // Get regional breakdown
    const regionalBreakdown = getRegionalBreakdown(currentQuarter, currentYear);

    // Generate insights
    let insight = '';
    if (growthRate > 20) {
      insight = `Exceptional year-over-year growth of ${growthRate.toFixed(1)}% driven by market expansion.`;
    } else if (growthRate > 10) {
      insight = `Strong year-over-year growth of ${growthRate.toFixed(1)}%.`;
    } else if (growthRate > 0) {
      insight = `Modest growth of ${growthRate.toFixed(1)}% year-over-year.`;
    } else {
      insight = `Revenue declined by ${Math.abs(growthRate).toFixed(1)}% compared to last year.`;
    }

    // Prepare response
    const response = {
      summary: `${currentQuarter} ${currentYear}: ${FinancialCalculator.formatCurrency(currentRevenue)} | ${currentQuarter} ${previousYear}: ${FinancialCalculator.formatCurrency(previousRevenue)}. Growth: ${growthRate.toFixed(2)}%`,
      data: {
        [`${currentQuarter} ${currentYear}`]: currentRevenue,
        [`${currentQuarter} ${previousYear}`]: previousRevenue
      },
      insight: insight,
      chart_type: ChartRecommender.recommendChart(parsed.comparisonType, 2),
      regional_breakdown: regionalBreakdown
    };

    res.json(response);
  } catch (error) {
    console.error('Analysis error:', error);
    res.status(500).json({ error: 'Analysis failed' });
  }
});

// Get all revenue data for charts
app.get('/api/revenue-data', async (req, res) => {
  try {
    res.json(sampleData);
  } catch (error) {
    console.error('Data fetch error:', error);
    res.status(500).json({ error: 'Failed to fetch data' });
  }
});

// ARIMA forecasting endpoint
app.post('/api/forecast', async (req, res) => {
  try {
    const { periods = 4 } = req.body;
    
    // Get historical data for forecasting
    const quarterlyTotals = {};
    sampleData.forEach(item => {
      const key = `${item.quarter} ${item.year}`;
      if (!quarterlyTotals[key]) {
        quarterlyTotals[key] = 0;
      }
      quarterlyTotals[key] += item.revenue;
    });

    const historicalData = Object.values(quarterlyTotals);
    const forecast = simpleForecast(historicalData, periods);

    res.json({
      forecast: forecast,
      periods: periods,
      method: 'trend_analysis'
    });
  } catch (error) {
    console.error('Forecast error:', error);
    res.status(500).json({ error: 'Forecasting failed' });
  }
});

// Simple forecasting function
function simpleForecast(historicalData, periods) {
  if (historicalData.length < 2) return [];
  
  const recentTrend = historicalData.slice(-4).reduce((sum, val, i, arr) => {
    if (i === 0) return 0;
    return sum + (val - arr[i-1]);
  }, 0) / 3;

  const lastValue = historicalData[historicalData.length - 1];
  const forecast = [];
  
  for (let i = 1; i <= periods; i++) {
    forecast.push(Math.max(0, lastValue + (recentTrend * i)));
  }
  
  return forecast;
}

// Test endpoint
app.get('/api/test', (req, res) => {
  res.json({ message: 'Server is running!', timestamp: new Date().toISOString() });
});

// Start server
app.listen(PORT, () => {
  console.log(`🚀 Server running on port ${PORT}`);
  console.log(`📊 Analytics API ready at http://localhost:${PORT}`);
  console.log(`🧪 Test endpoint: http://localhost:${PORT}/api/test`);
});

module.exports = app; 
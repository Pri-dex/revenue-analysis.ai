const express = require('express');
const cors = require('cors');
const { MongoClient, ObjectId } = require('mongodb');
const natural = require('natural');
const moment = require('moment');
require('dotenv').config();

const app = express();
const PORT = process.env.PORT || 5000;

// Middleware
app.use(cors());
app.use(express.json());

// MongoDB connection
let db;
const client = new MongoClient(process.env.MONGODB_URI || 'mongodb://localhost:27017/analytics_db');

// Initialize database with sample data
async function initializeDatabase() {
  try {
    // Connect to MongoDB
    await client.connect();
    db = client.db();
    
    // Create collection
    const collection = db.collection('revenue_data');
    
    // Check if data already exists
    const existingData = await collection.countDocuments();
    
    if (existingData === 0) {
      // Insert sample data
      const sampleData = [
        // Q1 2023
        { quarter: 'Q1', year: 2023, region: 'North', revenue: 9.2, created_at: new Date() },
        { quarter: 'Q1', year: 2023, region: 'South', revenue: 8.5, created_at: new Date() },
        { quarter: 'Q1', year: 2023, region: 'East', revenue: 7.8, created_at: new Date() },
        { quarter: 'Q1', year: 2023, region: 'West', revenue: 6.9, created_at: new Date() },
        // Q2 2023
        { quarter: 'Q2', year: 2023, region: 'North', revenue: 10.7, created_at: new Date() },
        { quarter: 'Q2', year: 2023, region: 'South', revenue: 9.8, created_at: new Date() },
        { quarter: 'Q2', year: 2023, region: 'East', revenue: 8.9, created_at: new Date() },
        { quarter: 'Q2', year: 2023, region: 'West', revenue: 7.6, created_at: new Date() },
        // Q3 2023
        { quarter: 'Q3', year: 2023, region: 'North', revenue: 11.3, created_at: new Date() },
        { quarter: 'Q3', year: 2023, region: 'South', revenue: 10.2, created_at: new Date() },
        { quarter: 'Q3', year: 2023, region: 'East', revenue: 9.1, created_at: new Date() },
        { quarter: 'Q3', year: 2023, region: 'West', revenue: 8.4, created_at: new Date() },
        // Q4 2023
        { quarter: 'Q4', year: 2023, region: 'North', revenue: 12.1, created_at: new Date() },
        { quarter: 'Q4', year: 2023, region: 'South', revenue: 11.5, created_at: new Date() },
        { quarter: 'Q4', year: 2023, region: 'East', revenue: 10.3, created_at: new Date() },
        { quarter: 'Q4', year: 2023, region: 'West', revenue: 9.2, created_at: new Date() },
        // Q1 2024
        { quarter: 'Q1', year: 2024, region: 'North', revenue: 10.8, created_at: new Date() },
        { quarter: 'Q1', year: 2024, region: 'South', revenue: 11.2, created_at: new Date() },
        { quarter: 'Q1', year: 2024, region: 'East', revenue: 9.5, created_at: new Date() },
        { quarter: 'Q1', year: 2024, region: 'West', revenue: 8.1, created_at: new Date() },
        // Q2 2024
        { quarter: 'Q2', year: 2024, region: 'North', revenue: 12.4, created_at: new Date() },
        { quarter: 'Q2', year: 2024, region: 'South', revenue: 13.1, created_at: new Date() },
        { quarter: 'Q2', year: 2024, region: 'East', revenue: 10.8, created_at: new Date() },
        { quarter: 'Q2', year: 2024, region: 'West', revenue: 9.5, created_at: new Date() },
        // Q3 2024
        { quarter: 'Q3', year: 2024, region: 'North', revenue: 13.2, created_at: new Date() },
        { quarter: 'Q3', year: 2024, region: 'South', revenue: 14.0, created_at: new Date() },
        { quarter: 'Q3', year: 2024, region: 'East', revenue: 11.5, created_at: new Date() },
        { quarter: 'Q3', year: 2024, region: 'West', revenue: 10.2, created_at: new Date() }
      ];
      
      await collection.insertMany(sampleData);
      console.log('Sample data inserted successfully');
    }
  } catch (error) {
    console.error('Database initialization error:', error);
  }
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

  static calculateProfit(revenue, margin = 0.32) {
    return revenue * margin;
  }

  static calculateConversionRate(conversions, total_visitors = 10000) {
    return (conversions / total_visitors) * 100;
  }

  static detectAnomaly(current, historical_average, threshold = 0.2) {
    const deviation = Math.abs(current - historical_average) / historical_average;
    return deviation > threshold ? {
      type: current > historical_average ? 'spike' : 'drop',
      percentage: (deviation * 100).toFixed(1)
    } : null;
  }

  static generateForecast(historicalData, periods = 1) {
    if (historicalData.length < 2) return historicalData[0] || 0;
    
    const recentData = historicalData.slice(-4);
    if (recentData.length < 2) return historicalData[historicalData.length - 1] || 0;
    
    const recentTrend = recentData.reduce((sum, val, i, arr) => {
      if (i === 0) return 0;
      return sum + (val - arr[i-1]);
    }, 0) / (recentData.length - 1);

    const lastValue = historicalData[historicalData.length - 1];
    return Math.max(0, lastValue + (recentTrend * periods));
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

    // Fetch data from MongoDB
    const collection = db.collection('revenue_data');
    
    const currentData = await collection.aggregate([
      { $match: { quarter: currentQuarter, year: currentYear } },
      { $group: { _id: null, total: { $sum: '$revenue' } } }
    ]).toArray();

    const previousData = await collection.aggregate([
      { $match: { quarter: currentQuarter, year: previousYear } },
      { $group: { _id: null, total: { $sum: '$revenue' } } }
    ]).toArray();

    const currentRevenue = parseFloat(currentData[0]?.total || 0);
    const previousRevenue = parseFloat(previousData[0]?.total || 0);
    const growthRate = FinancialCalculator.calculateGrowthRate(currentRevenue, previousRevenue);

    // Get regional breakdown
    const regionalData = await collection.aggregate([
      { $match: { quarter: currentQuarter, year: currentYear } },
      { $group: { _id: '$region', total: { $sum: '$revenue' } } }
    ]).toArray();

    const regionalBreakdown = {};
    regionalData.forEach(row => {
      regionalBreakdown[row._id] = parseFloat(row.total);
    });

    // Get historical data for anomaly detection and forecasting
    const historicalData = await collection.aggregate([
      { $group: { _id: { quarter: '$quarter', year: '$year' }, total: { $sum: '$revenue' } } },
      { $sort: { '_id.year': 1, '_id.quarter': 1 } }
    ]).toArray();

    const historicalValues = historicalData.map(row => parseFloat(row.total));
    const historicalAverage = historicalValues.length > 0 
      ? historicalValues.reduce((sum, val) => sum + val, 0) / historicalValues.length
      : 0;

    // Calculate additional metrics
    const profit = FinancialCalculator.calculateProfit(currentRevenue);
    const conversionRate = FinancialCalculator.calculateConversionRate(currentRevenue * 100); // Simplified calculation
    const anomaly = historicalAverage > 0 ? FinancialCalculator.detectAnomaly(currentRevenue, historicalAverage) : null;
    const forecastNextQuarter = FinancialCalculator.generateForecast(historicalValues, 1);

    // Determine top region
    const topRegion = Object.keys(regionalBreakdown).length > 0 
      ? Object.entries(regionalBreakdown).reduce((a, b) => regionalBreakdown[a[0]] > regionalBreakdown[b[0]] ? a : b)[0]
      : 'Unknown';

    // Generate comprehensive business insight
    let businessInsight = '';
    if (growthRate > 20) {
      businessInsight = `Exceptional ${growthRate.toFixed(1)}% growth driven by strong performance in ${topRegion} region and market expansion initiatives.`;
    } else if (growthRate > 10) {
      businessInsight = `Strong ${growthRate.toFixed(1)}% growth with ${topRegion} leading regional performance.`;
    } else if (growthRate > 0) {
      businessInsight = `Modest ${growthRate.toFixed(1)}% growth, with ${topRegion} showing the strongest regional performance.`;
    } else {
      businessInsight = `Revenue declined by ${Math.abs(growthRate).toFixed(1)}%, requiring attention to ${topRegion} region performance.`;
    }

    if (anomaly) {
      businessInsight += ` ${anomaly.type === 'spike' ? 'Unusual growth spike' : 'Significant revenue drop'} detected (${anomaly.percentage}% deviation from average).`;
    }

    // Prepare comprehensive response
    const response = {
      intent: "compare_revenue",
      time_period: {
        current: `${currentQuarter} ${currentYear}`,
        comparison: `${currentQuarter} ${previousYear}`
      },
      total_revenue: {
        [currentYear]: FinancialCalculator.formatCurrency(currentRevenue),
        [previousYear]: FinancialCalculator.formatCurrency(previousRevenue)
      },
      growth_rate: `${growthRate.toFixed(1)}%`,
      region_breakdown: Object.fromEntries(
        Object.entries(regionalBreakdown).map(([region, revenue]) => [
          region, 
          FinancialCalculator.formatCurrency(revenue)
        ])
      ),
      top_product: "Revenue Analytics", // Placeholder - can be enhanced with product data
      customer_segment: "Business Customers", // Placeholder - can be enhanced with customer data
      profit: FinancialCalculator.formatCurrency(profit),
      conversion_rate: `${conversionRate.toFixed(1)}%`,
      anomaly: anomaly,
      forecast_next_quarter: FinancialCalculator.formatCurrency(forecastNextQuarter),
      business_insight: businessInsight,
      recommended_visualization: ChartRecommender.recommendChart(parsed.comparisonType, 2),
      // Legacy fields for backward compatibility
      summary: `${currentQuarter} ${currentYear}: ${FinancialCalculator.formatCurrency(currentRevenue)} | ${currentQuarter} ${previousYear}: ${FinancialCalculator.formatCurrency(previousRevenue)}. Growth: ${growthRate.toFixed(2)}%`,
      data: {
        [`${currentQuarter} ${currentYear}`]: currentRevenue,
        [`${currentQuarter} ${previousYear}`]: previousRevenue
      },
      insight: businessInsight,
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
    const collection = db.collection('revenue_data');
    const result = await collection.find({}, { projection: { _id: 0, quarter: 1, year: 1, region: 1, revenue: 1 } })
      .sort({ year: 1, quarter: 1 })
      .toArray();
    res.json(result);
  } catch (error) {
    console.error('Data fetch error:', error);
    res.status(500).json({ error: 'Failed to fetch data' });
  }
});

// Add new revenue data
app.post('/api/revenue-data', async (req, res) => {
  try {
    const { quarter, year, region, revenue } = req.body;
    
    // Validation
    if (!quarter || !year || !region || !revenue) {
      return res.status(400).json({ error: 'All fields are required' });
    }
    
    if (!['Q1', 'Q2', 'Q3', 'Q4'].includes(quarter)) {
      return res.status(400).json({ error: 'Quarter must be Q1, Q2, Q3, or Q4' });
    }
    
    if (year < 2020 || year > 2030) {
      return res.status(400).json({ error: 'Year must be between 2020 and 2030' });
    }
    
    if (revenue < 0) {
      return res.status(400).json({ error: 'Revenue must be positive' });
    }
    
    const collection = db.collection('revenue_data');
    
    // Check if data already exists for this quarter, year, and region
    const existing = await collection.findOne({ quarter, year, region });
    if (existing) {
      return res.status(409).json({ error: 'Data already exists for this quarter, year, and region' });
    }
    
    // Insert new data
    const newData = {
      quarter,
      year: parseInt(year),
      region,
      revenue: parseFloat(revenue),
      created_at: new Date()
    };
    
    await collection.insertOne(newData);
    res.status(201).json({ message: 'Data added successfully', data: newData });
  } catch (error) {
    console.error('Data insertion error:', error);
    res.status(500).json({ error: 'Failed to add data' });
  }
});

// Delete revenue data
app.delete('/api/revenue-data/:id', async (req, res) => {
  try {
    const { id } = req.params;
    const collection = db.collection('revenue_data');
    
    const result = await collection.deleteOne({ _id: new ObjectId(id) });
    
    if (result.deletedCount === 0) {
      return res.status(404).json({ error: 'Data not found' });
    }
    
    res.json({ message: 'Data deleted successfully' });
  } catch (error) {
    console.error('Data deletion error:', error);
    res.status(500).json({ error: 'Failed to delete data' });
  }
});

// Get all data with IDs for management
app.get('/api/revenue-data/manage', async (req, res) => {
  try {
    const collection = db.collection('revenue_data');
    const result = await collection.find({})
      .sort({ year: 1, quarter: 1, region: 1 })
      .toArray();
    res.json(result);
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
    const collection = db.collection('revenue_data');
    const result = await collection.aggregate([
      { $group: { _id: { quarter: '$quarter', year: '$year' }, total: { $sum: '$revenue' } } },
      { $sort: { '_id.year': 1, '_id.quarter': 1 } }
    ]).toArray();

    // Simple trend-based forecasting (in a real app, you'd use a proper ARIMA library)
    const historicalData = result.map(row => parseFloat(row.total));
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

// Simple forecasting function (placeholder for ARIMA)
function simpleForecast(historicalData, periods) {
  if (historicalData.length < 2) return [];
  
  const recentData = historicalData.slice(-4);
  if (recentData.length < 2) return [];
  
  const recentTrend = recentData.reduce((sum, val, i, arr) => {
    if (i === 0) return 0;
    return sum + (val - arr[i-1]);
  }, 0) / (recentData.length - 1);

  const lastValue = historicalData[historicalData.length - 1];
  const forecast = [];
  
  for (let i = 1; i <= periods; i++) {
    forecast.push(Math.max(0, lastValue + (recentTrend * i)));
  }
  
  return forecast;
}

// Start server
app.listen(PORT, async () => {
  console.log(`Server running on port ${PORT}`);
  await initializeDatabase();
});

// Graceful shutdown
process.on('SIGINT', async () => {
  console.log('Shutting down gracefully...');
  await client.close();
  process.exit(0);
});

module.exports = app; 
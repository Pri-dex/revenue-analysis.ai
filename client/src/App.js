import React, { useState, useEffect } from 'react';
import {
  Container,
  Box,
  Typography,
  TextField,
  Button,
  Card,
  CardContent,
  Grid,
  Paper,
  Chip,
  Alert,
  CircularProgress,
  AppBar,
  Toolbar,
  Tabs,
  Tab
} from '@mui/material';
import {
  BarChart,
  Bar,
  LineChart,
  Line,
  PieChart,
  Pie,
  Cell,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ResponsiveContainer
} from 'recharts';
import { Analytics as AnalyticsIcon, Storage as StorageIcon } from '@mui/icons-material';
import axios from 'axios';
import DataManager from './DataManager';
import './App.css';

function App() {
  const [activeTab, setActiveTab] = useState(0);
  const [query, setQuery] = useState('');
  const [analysis, setAnalysis] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [revenueData, setRevenueData] = useState([]);
  const [forecast, setForecast] = useState(null);

  useEffect(() => {
    fetchRevenueData();
  }, []);

  const fetchRevenueData = async () => {
    try {
      const response = await axios.get('/api/revenue-data');
      setRevenueData(response.data);
    } catch (error) {
      console.error('Error fetching revenue data:', error);
    }
  };

  const handleAnalyze = async () => {
    if (!query.trim()) return;

    setLoading(true);
    setError('');
    setAnalysis(null);

    try {
      const response = await axios.post('/api/analyze', { query });
      setAnalysis(response.data);
    } catch (error) {
      setError('Analysis failed. Please try again.');
      console.error('Analysis error:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleForecast = async () => {
    try {
      const response = await axios.post('/api/forecast', { periods: 4 });
      setForecast(response.data);
    } catch (error) {
      console.error('Forecast error:', error);
    }
  };

  const handleTabChange = (event, newValue) => {
    setActiveTab(newValue);
  };

  const renderChart = () => {
    if (!analysis) return null;

    const chartData = Object.entries(analysis.data).map(([period, value]) => ({
      period,
      revenue: value
    }));

    if (analysis.chart_type === 'bar') {
      return (
        <ResponsiveContainer width="100%" height={400}>
          <BarChart data={chartData}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey="period" />
            <YAxis />
            <Tooltip formatter={(value) => `₹${value.toFixed(1)} Cr`} />
            <Legend />
            <Bar dataKey="revenue" fill="#8884d8" />
          </BarChart>
        </ResponsiveContainer>
      );
    }

    if (analysis.chart_type === 'line') {
      return (
        <ResponsiveContainer width="100%" height={400}>
          <LineChart data={chartData}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey="period" />
            <YAxis />
            <Tooltip formatter={(value) => `₹${value.toFixed(1)} Cr`} />
            <Legend />
            <Line type="monotone" dataKey="revenue" stroke="#8884d8" strokeWidth={2} />
          </LineChart>
        </ResponsiveContainer>
      );
    }

    return null;
  };

  const renderRegionalChart = () => {
    if (!analysis?.regional_breakdown) return null;

    const pieData = Object.entries(analysis.regional_breakdown).map(([region, revenue]) => ({
      name: region,
      value: revenue
    }));

    const COLORS = ['#0088FE', '#00C49F', '#FFBB28', '#FF8042'];

    return (
      <ResponsiveContainer width="100%" height={300}>
        <PieChart>
          <Pie
            data={pieData}
            cx="50%"
            cy="50%"
            labelLine={false}
            label={({ name, percent }) => `${name} ${(percent * 100).toFixed(0)}%`}
            outerRadius={80}
            fill="#8884d8"
            dataKey="value"
          >
            {pieData.map((entry, index) => (
              <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
            ))}
          </Pie>
          <Tooltip formatter={(value) => `₹${value.toFixed(1)} Cr`} />
        </PieChart>
      </ResponsiveContainer>
    );
  };

  const renderTrendChart = () => {
    if (!revenueData.length) return null;

    const trendData = revenueData.reduce((acc, item) => {
      const key = `${item.quarter} ${item.year}`;
      if (!acc[key]) {
        acc[key] = { period: key, total: 0 };
      }
      acc[key].total += parseFloat(item.revenue);
      return acc;
    }, {});

    const chartData = Object.values(trendData).sort((a, b) => {
      const [aQuarter, aYear] = a.period.split(' ');
      const [bQuarter, bYear] = b.period.split(' ');
      return aYear - bYear || aQuarter.localeCompare(bQuarter);
    });

    return (
      <ResponsiveContainer width="100%" height={400}>
        <LineChart data={chartData}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="period" />
          <YAxis />
          <Tooltip formatter={(value) => `₹${value.toFixed(1)} Cr`} />
          <Legend />
          <Line 
            type="monotone" 
            dataKey="total" 
            stroke="#82ca9d" 
            strokeWidth={2}
            name="Total Revenue"
          />
        </LineChart>
      </ResponsiveContainer>
    );
  };

  return (
    <Box sx={{ flexGrow: 1 }}>
      {/* Navigation Bar */}
      <AppBar position="static">
        <Toolbar>
          <Typography variant="h6" component="div" sx={{ flexGrow: 1 }}>
            📊 Business Analytics Dashboard
          </Typography>
          <Tabs value={activeTab} onChange={handleTabChange} sx={{ color: 'white' }}>
            <Tab 
              icon={<AnalyticsIcon />} 
              label="Analytics" 
              sx={{ color: 'white' }}
            />
            <Tab 
              icon={<StorageIcon />} 
              label="Data Management" 
              sx={{ color: 'white' }}
            />
          </Tabs>
        </Toolbar>
      </AppBar>

      {/* Content */}
      <Container maxWidth="xl">
        <Box sx={{ my: 4 }}>
          {activeTab === 0 && (
            <>
              <Typography variant="h4" component="h1" gutterBottom align="center">
                📈 Revenue Analytics
              </Typography>
              
              <Typography variant="h6" align="center" color="text.secondary" gutterBottom>
                Natural Language Revenue Analysis with React, Node.js, MongoDB & Recharts
              </Typography>

        {/* Query Input */}
        <Paper elevation={3} sx={{ p: 3, mb: 3 }}>
          <Grid container spacing={2} alignItems="center">
            <Grid item xs={12} md={8}>
              <TextField
                fullWidth
                label="Ask about your revenue data..."
                placeholder="e.g., Compare this quarter's revenue with last year"
                value={query}
                onChange={(e) => setQuery(e.target.value)}
                onKeyPress={(e) => e.key === 'Enter' && handleAnalyze()}
                variant="outlined"
              />
            </Grid>
            <Grid item xs={12} md={4}>
              <Button
                fullWidth
                variant="contained"
                onClick={handleAnalyze}
                disabled={loading || !query.trim()}
                sx={{ height: 56 }}
              >
                {loading ? <CircularProgress size={24} /> : 'Analyze'}
              </Button>
            </Grid>
          </Grid>
        </Paper>

        {/* Error Display */}
        {error && (
          <Alert severity="error" sx={{ mb: 3 }}>
            {error}
          </Alert>
        )}

        {/* Analysis Results */}
        {analysis && (
          <Grid container spacing={3}>
            {/* Summary Card */}
            <Grid item xs={12}>
              <Card>
                <CardContent>
                  <Typography variant="h5" gutterBottom>
                    📈 Analysis Results
                  </Typography>
                  <Typography variant="body1" paragraph>
                    {analysis.summary}
                  </Typography>
                  
                  {/* Key Metrics */}
                  <Grid container spacing={2} sx={{ mb: 2 }}>
                    <Grid item xs={6} md={3}>
                      <Typography variant="subtitle2" color="text.secondary">Growth Rate</Typography>
                      <Typography variant="h6" color="primary">{analysis.growth_rate}</Typography>
                    </Grid>
                    <Grid item xs={6} md={3}>
                      <Typography variant="subtitle2" color="text.secondary">Profit</Typography>
                      <Typography variant="h6" color="success.main">{analysis.profit}</Typography>
                    </Grid>
                    <Grid item xs={6} md={3}>
                      <Typography variant="subtitle2" color="text.secondary">Conversion Rate</Typography>
                      <Typography variant="h6" color="info.main">{analysis.conversion_rate}</Typography>
                    </Grid>
                    <Grid item xs={6} md={3}>
                      <Typography variant="subtitle2" color="text.secondary">Next Quarter Forecast</Typography>
                      <Typography variant="h6" color="warning.main">{analysis.forecast_next_quarter}</Typography>
                    </Grid>
                  </Grid>

                  {/* Business Insight */}
                  <Chip 
                    label={analysis.business_insight} 
                    color="primary" 
                    variant="outlined"
                    sx={{ mr: 1, mb: 1 }}
                  />
                  
                  {/* Anomaly Alert */}
                  {analysis.anomaly && (
                    <Chip 
                      label={`${analysis.anomaly.type.toUpperCase()}: ${analysis.anomaly.percentage}% deviation`}
                      color={analysis.anomaly.type === 'spike' ? 'success' : 'error'}
                      variant="filled"
                      sx={{ mr: 1, mb: 1 }}
                    />
                  )}
                  
                  <Chip 
                    label={`Chart: ${analysis.recommended_visualization.toUpperCase()}`} 
                    color="secondary" 
                    variant="outlined"
                  />
                </CardContent>
              </Card>
            </Grid>

            {/* Main Chart */}
            <Grid item xs={12} md={8}>
              <Card>
                <CardContent>
                  <Typography variant="h6" gutterBottom>
                    Revenue Comparison
                  </Typography>
                  {renderChart()}
                </CardContent>
              </Card>
            </Grid>

            {/* Regional Breakdown */}
            <Grid item xs={12} md={4}>
              <Card>
                <CardContent>
                  <Typography variant="h6" gutterBottom>
                    Regional Distribution
                  </Typography>
                  {renderRegionalChart()}
                </CardContent>
              </Card>
            </Grid>

            {/* Business Intelligence Details */}
            <Grid item xs={12}>
              <Card>
                <CardContent>
                  <Typography variant="h6" gutterBottom>
                    📊 Business Intelligence Details
                  </Typography>
                  <Grid container spacing={3}>
                    <Grid item xs={12} md={6}>
                      <Typography variant="subtitle1" gutterBottom>Time Period Analysis</Typography>
                      <Typography variant="body2" paragraph>
                        <strong>Current:</strong> {analysis.time_period?.current || 'N/A'}<br/>
                        <strong>Comparison:</strong> {analysis.time_period?.comparison || 'N/A'}
                      </Typography>
                      
                      <Typography variant="subtitle1" gutterBottom>Revenue Breakdown</Typography>
                      <Typography variant="body2" paragraph>
                        {Object.entries(analysis.total_revenue || {}).map(([year, revenue]) => (
                          <span key={year}>
                            <strong>{year}:</strong> {revenue}<br/>
                          </span>
                        ))}
                      </Typography>
                    </Grid>
                    
                    <Grid item xs={12} md={6}>
                      <Typography variant="subtitle1" gutterBottom>Business Metrics</Typography>
                      <Typography variant="body2" paragraph>
                        <strong>Top Product:</strong> {analysis.top_product || 'N/A'}<br/>
                        <strong>Customer Segment:</strong> {analysis.customer_segment || 'N/A'}<br/>
                        <strong>Intent:</strong> {analysis.intent || 'N/A'}
                      </Typography>
                      
                      <Typography variant="subtitle1" gutterBottom>Regional Performance</Typography>
                      <Typography variant="body2" paragraph>
                        {Object.entries(analysis.region_breakdown || {}).map(([region, revenue]) => (
                          <span key={region}>
                            <strong>{region}:</strong> {revenue}<br/>
                          </span>
                        ))}
                      </Typography>
                    </Grid>
                  </Grid>
                </CardContent>
              </Card>
            </Grid>

            {/* Trend Analysis */}
            <Grid item xs={12}>
              <Card>
                <CardContent>
                  <Typography variant="h6" gutterBottom>
                    Revenue Trend Over Time
                  </Typography>
                  {renderTrendChart()}
                </CardContent>
              </Card>
            </Grid>
          </Grid>
        )}

        {/* Quick Actions */}
        <Paper elevation={3} sx={{ p: 3, mt: 3 }}>
          <Typography variant="h6" gutterBottom>
            🚀 Quick Actions
          </Typography>
          <Grid container spacing={2}>
            <Grid item>
              <Button 
                variant="outlined" 
                onClick={() => setQuery("Compare this quarter's revenue with last year")}
              >
                This Quarter vs Last Year
              </Button>
            </Grid>
            <Grid item>
              <Button 
                variant="outlined" 
                onClick={() => setQuery("Show Q2 revenue for 2024")}
              >
                Q2 2024 Revenue
              </Button>
            </Grid>
            <Grid item>
              <Button 
                variant="outlined" 
                onClick={handleForecast}
              >
                Generate Forecast
              </Button>
            </Grid>
          </Grid>
        </Paper>

        {/* Forecast Results */}
        {forecast && (
          <Card sx={{ mt: 3 }}>
            <CardContent>
              <Typography variant="h6" gutterBottom>
                🔮 Revenue Forecast (Next {forecast.periods} Quarters)
              </Typography>
              <Typography variant="body2" color="text.secondary" paragraph>
                Based on historical trend analysis
              </Typography>
              <Grid container spacing={2}>
                {forecast.forecast.map((value, index) => (
                  <Grid item key={index}>
                    <Chip 
                      label={`Q${index + 1}: ₹${value.toFixed(1)} Cr`}
                      color="success"
                      variant="outlined"
                    />
                  </Grid>
                ))}
              </Grid>
            </CardContent>
          </Card>
        )}
            </>
          )}
          
          {activeTab === 1 && <DataManager />}
        </Box>
      </Container>
    </Box>
  );
}

export default App; 
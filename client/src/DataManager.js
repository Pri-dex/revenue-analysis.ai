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
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  Alert,
  IconButton,
  Chip
} from '@mui/material';
import { Delete as DeleteIcon, Add as AddIcon } from '@mui/icons-material';
import axios from 'axios';

function DataManager() {
  const [data, setData] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [success, setSuccess] = useState('');
  const [openDialog, setOpenDialog] = useState(false);
  const [formData, setFormData] = useState({
    quarter: '',
    year: '',
    region: '',
    revenue: ''
  });

  const regions = ['North', 'South', 'East', 'West'];
  const quarters = ['Q1', 'Q2', 'Q3', 'Q4'];

  useEffect(() => {
    fetchData();
  }, []);

  const fetchData = async () => {
    try {
      setLoading(true);
      const response = await axios.get('/api/revenue-data/manage');
      setData(response.data);
    } catch (error) {
      setError('Failed to fetch data');
      console.error('Error fetching data:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      setLoading(true);
      setError('');
      
      const response = await axios.post('/api/revenue-data', formData);
      setSuccess('Data added successfully!');
      setFormData({ quarter: '', year: '', region: '', revenue: '' });
      setOpenDialog(false);
      fetchData(); // Refresh the data
    } catch (error) {
      setError(error.response?.data?.error || 'Failed to add data');
    } finally {
      setLoading(false);
    }
  };

  const handleDelete = async (id) => {
    if (!window.confirm('Are you sure you want to delete this data?')) return;
    
    try {
      await axios.delete(`/api/revenue-data/${id}`);
      setSuccess('Data deleted successfully!');
      fetchData(); // Refresh the data
    } catch (error) {
      setError('Failed to delete data');
    }
  };

  const handleInputChange = (field, value) => {
    setFormData(prev => ({ ...prev, [field]: value }));
  };

  return (
    <Container maxWidth="xl">
      <Box sx={{ my: 4 }}>
        <Typography variant="h4" component="h1" gutterBottom align="center">
          📊 Data Management
        </Typography>
        
        <Typography variant="h6" align="center" color="text.secondary" gutterBottom>
          Add, view, and manage your revenue data
        </Typography>

        {/* Success/Error Messages */}
        {success && (
          <Alert severity="success" sx={{ mb: 3 }} onClose={() => setSuccess('')}>
            {success}
          </Alert>
        )}
        
        {error && (
          <Alert severity="error" sx={{ mb: 3 }} onClose={() => setError('')}>
            {error}
          </Alert>
        )}

        {/* Add Data Button */}
        <Box sx={{ mb: 3, textAlign: 'center' }}>
          <Button
            variant="contained"
            startIcon={<AddIcon />}
            onClick={() => setOpenDialog(true)}
            size="large"
          >
            Add New Revenue Data
          </Button>
        </Box>

        {/* Data Table */}
        <Card>
          <CardContent>
            <Typography variant="h6" gutterBottom>
              Current Revenue Data
            </Typography>
            
            {loading ? (
              <Typography>Loading...</Typography>
            ) : (
              <TableContainer component={Paper}>
                <Table>
                  <TableHead>
                    <TableRow>
                      <TableCell>Quarter</TableCell>
                      <TableCell>Year</TableCell>
                      <TableCell>Region</TableCell>
                      <TableCell>Revenue (Cr)</TableCell>
                      <TableCell>Created</TableCell>
                      <TableCell>Actions</TableCell>
                    </TableRow>
                  </TableHead>
                  <TableBody>
                    {data.map((row) => (
                      <TableRow key={row._id}>
                        <TableCell>
                          <Chip label={row.quarter} color="primary" variant="outlined" />
                        </TableCell>
                        <TableCell>{row.year}</TableCell>
                        <TableCell>{row.region}</TableCell>
                        <TableCell>₹{row.revenue.toFixed(1)} Cr</TableCell>
                        <TableCell>
                          {new Date(row.created_at).toLocaleDateString()}
                        </TableCell>
                        <TableCell>
                          <IconButton
                            color="error"
                            onClick={() => handleDelete(row._id)}
                            size="small"
                          >
                            <DeleteIcon />
                          </IconButton>
                        </TableCell>
                      </TableRow>
                    ))}
                  </TableBody>
                </Table>
              </TableContainer>
            )}
          </CardContent>
        </Card>

        {/* Add Data Dialog */}
        <Dialog open={openDialog} onClose={() => setOpenDialog(false)} maxWidth="sm" fullWidth>
          <DialogTitle>Add New Revenue Data</DialogTitle>
          <form onSubmit={handleSubmit}>
            <DialogContent>
              <Grid container spacing={2}>
                <Grid item xs={6}>
                  <FormControl fullWidth required>
                    <InputLabel>Quarter</InputLabel>
                    <Select
                      value={formData.quarter}
                      onChange={(e) => handleInputChange('quarter', e.target.value)}
                      label="Quarter"
                    >
                      {quarters.map(q => (
                        <MenuItem key={q} value={q}>{q}</MenuItem>
                      ))}
                    </Select>
                  </FormControl>
                </Grid>
                
                <Grid item xs={6}>
                  <TextField
                    fullWidth
                    label="Year"
                    type="number"
                    value={formData.year}
                    onChange={(e) => handleInputChange('year', e.target.value)}
                    required
                    inputProps={{ min: 2020, max: 2030 }}
                  />
                </Grid>
                
                <Grid item xs={6}>
                  <FormControl fullWidth required>
                    <InputLabel>Region</InputLabel>
                    <Select
                      value={formData.region}
                      onChange={(e) => handleInputChange('region', e.target.value)}
                      label="Region"
                    >
                      {regions.map(r => (
                        <MenuItem key={r} value={r}>{r}</MenuItem>
                      ))}
                    </Select>
                  </FormControl>
                </Grid>
                
                <Grid item xs={6}>
                  <TextField
                    fullWidth
                    label="Revenue (Cr)"
                    type="number"
                    value={formData.revenue}
                    onChange={(e) => handleInputChange('revenue', e.target.value)}
                    required
                    inputProps={{ min: 0, step: 0.1 }}
                    helperText="Enter revenue in Crores (Cr)"
                  />
                </Grid>
              </Grid>
            </DialogContent>
            <DialogActions>
              <Button onClick={() => setOpenDialog(false)}>Cancel</Button>
              <Button type="submit" variant="contained" disabled={loading}>
                {loading ? 'Adding...' : 'Add Data'}
              </Button>
            </DialogActions>
          </form>
        </Dialog>
      </Box>
    </Container>
  );
}

export default DataManager; 
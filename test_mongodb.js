const { MongoClient } = require('mongodb');
require('dotenv').config();

async function testMongoDB() {
  const client = new MongoClient(process.env.MONGODB_URI || 'mongodb://localhost:27017/analytics_db');
  
  try {
    console.log('🔌 Connecting to MongoDB...');
    await client.connect();
    console.log('✅ Connected to MongoDB successfully!');
    
    const db = client.db();
    const collection = db.collection('revenue_data');
    
    // Test data retrieval
    const count = await collection.countDocuments();
    console.log(`📊 Found ${count} documents in revenue_data collection`);
    
    if (count > 0) {
      const sampleData = await collection.findOne();
      console.log('📋 Sample document:', sampleData);
    }
    
    // Test aggregation
    const totalRevenue = await collection.aggregate([
      { $group: { _id: null, total: { $sum: '$revenue' } } }
    ]).toArray();
    
    console.log('💰 Total revenue across all data:', totalRevenue[0]?.total || 0);
    
  } catch (error) {
    console.error('❌ MongoDB test failed:', error);
  } finally {
    await client.close();
    console.log('🔌 MongoDB connection closed');
  }
}

testMongoDB(); 
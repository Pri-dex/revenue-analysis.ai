# MongoDB Setup Guide

This project has been migrated from PostgreSQL to MongoDB. Follow these steps to set up MongoDB:

## Prerequisites

1. **Install MongoDB Community Edition**
   - Download from: https://www.mongodb.com/try/download/community
   - Or use Docker: `docker run -d -p 27017:27017 --name mongodb mongo:latest`

2. **Install Node.js dependencies**
   ```bash
   npm install
   ```

## Configuration

1. **Environment Variables**
   - Copy `env.example` to `.env`
   - Update `MONGODB_URI` if needed:
     ```
     MONGODB_URI=mongodb://localhost:27017/analytics_db
     ```

2. **MongoDB Atlas (Cloud Option)**
   - If using MongoDB Atlas, replace the URI with your connection string:
     ```
     MONGODB_URI=mongodb+srv://username:password@cluster.mongodb.net/analytics_db?retryWrites=true&w=majority
     ```

## Running the Application

1. **Start MongoDB** (if running locally)
   ```bash
   # Windows
   net start MongoDB
   
   # macOS/Linux
   sudo systemctl start mongod
   ```

2. **Start the server**
   ```bash
   npm start
   ```

3. **Start the client** (in a new terminal)
   ```bash
   npm run client
   ```

## Database Structure

The application uses a single collection called `revenue_data` with the following document structure:

```json
{
  "_id": ObjectId,
  "quarter": "Q1",
  "year": 2023,
  "region": "North",
  "revenue": 9.2,
  "created_at": ISODate
}
```

## Migration Notes

- All PostgreSQL queries have been converted to MongoDB aggregation pipelines
- Data is automatically initialized with sample revenue data on first run
- The application maintains the same API endpoints and functionality 
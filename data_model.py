from dataclasses import dataclass
from typing import Dict, List, Optional
from datetime import datetime, date
import pandas as pd
import random

@dataclass
class RevenueData:
    """Data class to represent revenue data points with enhanced attributes"""
    quarter: str
    year: int
    revenue: float
    region: Optional[str] = None
    date: Optional[date] = None
    # New attributes
    growth_rate: Optional[float] = None
    profit: Optional[float] = None
    cost: Optional[float] = None
    profit_margin: Optional[float] = None
    is_anomaly: bool = False
    anomaly_score: Optional[float] = None
    product_performance: Optional[Dict[str, float]] = None
    highest_product: Optional[str] = None
    lowest_product: Optional[str] = None

class RevenueDataset:
    """Class to manage and analyze revenue data with enhanced metrics"""
    
    def __init__(self):
        self.data: List[RevenueData] = []
        self._load_sample_data()
    
    def _load_sample_data(self):
        """Load sample revenue data for demonstration with enhanced attributes"""
        sample_data = []
        
        # Define product categories
        products = ["Software", "Hardware", "Services", "Consulting", "Training"]
        
        # Q1 2023
        for region in ["North", "South", "East", "West"]:
            revenue = {"North": 9.2, "South": 8.5, "East": 7.8, "West": 6.9}[region]
            cost = revenue * 0.65  # 65% cost ratio
            profit = revenue - cost
            profit_margin = (profit / revenue) * 100 if revenue > 0 else 0
            
            # Generate product performance data
            product_performance = {}
            for product in products:
                product_performance[product] = round(revenue * random.uniform(0.1, 0.3), 2)
            
            highest_product = max(product_performance.items(), key=lambda x: x[1])[0]
            lowest_product = min(product_performance.items(), key=lambda x: x[1])[0]
            
            # Calculate growth rate (will be calculated later)
            growth_rate = None
            
            # Check for anomalies (revenue > 2 standard deviations from mean)
            is_anomaly = False
            anomaly_score = None
            
            sample_data.append(RevenueData(
                quarter="Q1", year=2023, revenue=revenue, region=region,
                growth_rate=growth_rate, profit=profit, cost=cost, profit_margin=profit_margin,
                is_anomaly=is_anomaly, anomaly_score=anomaly_score,
                product_performance=product_performance,
                highest_product=highest_product, lowest_product=lowest_product
            ))
        
        # Q2 2023
        for region in ["North", "South", "East", "West"]:
            revenue = {"North": 10.7, "South": 9.8, "East": 8.9, "West": 7.6}[region]
            cost = revenue * 0.62  # Slightly improved cost ratio
            profit = revenue - cost
            profit_margin = (profit / revenue) * 100 if revenue > 0 else 0
            
            product_performance = {}
            for product in products:
                product_performance[product] = round(revenue * random.uniform(0.1, 0.3), 2)
            
            highest_product = max(product_performance.items(), key=lambda x: x[1])[0]
            lowest_product = min(product_performance.items(), key=lambda x: x[1])[0]
            
            sample_data.append(RevenueData(
                quarter="Q2", year=2023, revenue=revenue, region=region,
                growth_rate=growth_rate, profit=profit, cost=cost, profit_margin=profit_margin,
                is_anomaly=is_anomaly, anomaly_score=anomaly_score,
                product_performance=product_performance,
                highest_product=highest_product, lowest_product=lowest_product
            ))
        
        # Q3 2023
        for region in ["North", "South", "East", "West"]:
            revenue = {"North": 11.3, "South": 10.2, "East": 9.1, "West": 8.4}[region]
            cost = revenue * 0.60  # Further improved cost ratio
            profit = revenue - cost
            profit_margin = (profit / revenue) * 100 if revenue > 0 else 0
            
            product_performance = {}
            for product in products:
                product_performance[product] = round(revenue * random.uniform(0.1, 0.3), 2)
            
            highest_product = max(product_performance.items(), key=lambda x: x[1])[0]
            lowest_product = min(product_performance.items(), key=lambda x: x[1])[0]
            
            sample_data.append(RevenueData(
                quarter="Q3", year=2023, revenue=revenue, region=region,
                growth_rate=growth_rate, profit=profit, cost=cost, profit_margin=profit_margin,
                is_anomaly=is_anomaly, anomaly_score=anomaly_score,
                product_performance=product_performance,
                highest_product=highest_product, lowest_product=lowest_product
            ))
        
        # Q4 2023
        for region in ["North", "South", "East", "West"]:
            revenue = {"North": 12.1, "South": 11.5, "East": 10.3, "West": 9.2}[region]
            cost = revenue * 0.58  # Best cost ratio
            profit = revenue - cost
            profit_margin = (profit / revenue) * 100 if revenue > 0 else 0
            
            product_performance = {}
            for product in products:
                product_performance[product] = round(revenue * random.uniform(0.1, 0.3), 2)
            
            highest_product = max(product_performance.items(), key=lambda x: x[1])[0]
            lowest_product = min(product_performance.items(), key=lambda x: x[1])[0]
            
            sample_data.append(RevenueData(
                quarter="Q4", year=2023, revenue=revenue, region=region,
                growth_rate=growth_rate, profit=profit, cost=cost, profit_margin=profit_margin,
                is_anomaly=is_anomaly, anomaly_score=anomaly_score,
                product_performance=product_performance,
                highest_product=highest_product, lowest_product=lowest_product
            ))
        
        # Q1 2024
        for region in ["North", "South", "East", "West"]:
            revenue = {"North": 10.8, "South": 11.2, "East": 9.5, "West": 8.1}[region]
            cost = revenue * 0.61  # Slightly higher cost ratio
            profit = revenue - cost
            profit_margin = (profit / revenue) * 100 if revenue > 0 else 0
            
            product_performance = {}
            for product in products:
                product_performance[product] = round(revenue * random.uniform(0.1, 0.3), 2)
            
            highest_product = max(product_performance.items(), key=lambda x: x[1])[0]
            lowest_product = min(product_performance.items(), key=lambda x: x[1])[0]
            
            sample_data.append(RevenueData(
                quarter="Q1", year=2024, revenue=revenue, region=region,
                growth_rate=growth_rate, profit=profit, cost=cost, profit_margin=profit_margin,
                is_anomaly=is_anomaly, anomaly_score=anomaly_score,
                product_performance=product_performance,
                highest_product=highest_product, lowest_product=lowest_product
            ))
        
        # Q2 2024
        for region in ["North", "South", "East", "West"]:
            revenue = {"North": 12.4, "South": 13.1, "East": 10.8, "West": 9.5}[region]
            cost = revenue * 0.59  # Good cost ratio
            profit = revenue - cost
            profit_margin = (profit / revenue) * 100 if revenue > 0 else 0
            
            product_performance = {}
            for product in products:
                product_performance[product] = round(revenue * random.uniform(0.1, 0.3), 2)
            
            highest_product = max(product_performance.items(), key=lambda x: x[1])[0]
            lowest_product = min(product_performance.items(), key=lambda x: x[1])[0]
            
            sample_data.append(RevenueData(
                quarter="Q2", year=2024, revenue=revenue, region=region,
                growth_rate=growth_rate, profit=profit, cost=cost, profit_margin=profit_margin,
                is_anomaly=is_anomaly, anomaly_score=anomaly_score,
                product_performance=product_performance,
                highest_product=highest_product, lowest_product=lowest_product
            ))
        
        # Q3 2024
        for region in ["North", "South", "East", "West"]:
            revenue = {"North": 13.2, "South": 14.0, "East": 11.5, "West": 10.2}[region]
            cost = revenue * 0.57  # Excellent cost ratio
            profit = revenue - cost
            profit_margin = (profit / revenue) * 100 if revenue > 0 else 0
            
            product_performance = {}
            for product in products:
                product_performance[product] = round(revenue * random.uniform(0.1, 0.3), 2)
            
            highest_product = max(product_performance.items(), key=lambda x: x[1])[0]
            lowest_product = min(product_performance.items(), key=lambda x: x[1])[0]
            
            sample_data.append(RevenueData(
                quarter="Q3", year=2024, revenue=revenue, region=region,
                growth_rate=growth_rate, profit=profit, cost=cost, profit_margin=profit_margin,
                is_anomaly=is_anomaly, anomaly_score=anomaly_score,
                product_performance=product_performance,
                highest_product=highest_product, lowest_product=lowest_product
            ))
        
        # Q4 2024
        for region in ["North", "South", "East", "West"]:
            revenue = {"North": 14.1, "South": 15.2, "East": 12.3, "West": 11.1}[region]
            cost = revenue * 0.56  # Best cost ratio
            profit = revenue - cost
            profit_margin = (profit / revenue) * 100 if revenue > 0 else 0
            
            product_performance = {}
            for product in products:
                product_performance[product] = round(revenue * random.uniform(0.1, 0.3), 2)
            
            highest_product = max(product_performance.items(), key=lambda x: x[1])[0]
            lowest_product = min(product_performance.items(), key=lambda x: x[1])[0]
            
            sample_data.append(RevenueData(
                quarter="Q4", year=2024, revenue=revenue, region=region,
                growth_rate=growth_rate, profit=profit, cost=cost, profit_margin=profit_margin,
                is_anomaly=is_anomaly, anomaly_score=anomaly_score,
                product_performance=product_performance,
                highest_product=highest_product, lowest_product=lowest_product
            ))
        
        # Q1 2025
        for region in ["North", "South", "East", "West"]:
            revenue = {"North": 15.3, "South": 16.5, "East": 13.8, "West": 12.4}[region]
            cost = revenue * 0.55  # Excellent cost ratio
            profit = revenue - cost
            profit_margin = (profit / revenue) * 100 if revenue > 0 else 0
            
            product_performance = {}
            for product in products:
                product_performance[product] = round(revenue * random.uniform(0.1, 0.3), 2)
            
            highest_product = max(product_performance.items(), key=lambda x: x[1])[0]
            lowest_product = min(product_performance.items(), key=lambda x: x[1])[0]
            
            sample_data.append(RevenueData(
                quarter="Q1", year=2025, revenue=revenue, region=region,
                growth_rate=growth_rate, profit=profit, cost=cost, profit_margin=profit_margin,
                is_anomaly=is_anomaly, anomaly_score=anomaly_score,
                product_performance=product_performance,
                highest_product=highest_product, lowest_product=lowest_product
            ))
        
        self.data = sample_data
        self._calculate_growth_rates()
        self._detect_anomalies()
    
    def _calculate_growth_rates(self):
        """Calculate growth rates for all data points"""
        for data_point in self.data:
            # Find previous period data for same region
            prev_data = self._get_previous_period_data(data_point.quarter, data_point.year, data_point.region)
            if prev_data:
                growth_rate = ((data_point.revenue - prev_data.revenue) / prev_data.revenue) * 100
                data_point.growth_rate = round(growth_rate, 2)
    
    def _get_previous_period_data(self, quarter: str, year: int, region: str) -> Optional[RevenueData]:
        """Get data from the previous period for the same region"""
        quarter_order = {"Q1": "Q4", "Q2": "Q1", "Q3": "Q2", "Q4": "Q3"}
        prev_quarter = quarter_order[quarter]
        prev_year = year if quarter != "Q1" else year - 1
        
        for data_point in self.data:
            if (data_point.quarter == prev_quarter and 
                data_point.year == prev_year and 
                data_point.region == region):
                return data_point
        return None
    
    def _detect_anomalies(self):
        """Detect anomalies in revenue data using statistical methods"""
        # Group by region to detect anomalies within each region
        regions = ["North", "South", "East", "West"]
        
        for region in regions:
            region_data = [d for d in self.data if d.region == region]
            revenues = [d.revenue for d in region_data]
            
            if len(revenues) > 1:
                mean_revenue = sum(revenues) / len(revenues)
                variance = sum((r - mean_revenue) ** 2 for r in revenues) / len(revenues)
                std_dev = variance ** 0.5
                
                for data_point in region_data:
                    z_score = abs(data_point.revenue - mean_revenue) / std_dev if std_dev > 0 else 0
                    data_point.anomaly_score = round(z_score, 2)
                    data_point.is_anomaly = z_score > 2.0  # Mark as anomaly if z-score > 2
    
    def get_quarterly_revenue(self, quarter: str, year: int, region: Optional[str] = None) -> float:
        """Get total revenue for a specific quarter and year"""
        filtered_data = [
            d for d in self.data 
            if d.quarter == quarter and d.year == year
        ]
        
        if region:
            filtered_data = [d for d in filtered_data if d.region == region]
        
        return sum(d.revenue for d in filtered_data)
    
    def get_quarterly_breakdown(self, quarter: str, year: int) -> Dict[str, float]:
        """Get revenue breakdown by region for a quarter"""
        breakdown = {}
        for region in ["North", "South", "East", "West"]:
            revenue = self.get_quarterly_revenue(quarter, year, region)
            if revenue > 0:
                breakdown[region] = revenue
        return breakdown
    
    def get_quarterly_profit_data(self, quarter: str, year: int) -> Dict[str, float]:
        """Get profit breakdown by region for a quarter"""
        profit_data = {}
        for region in ["North", "South", "East", "West"]:
            region_data = [d for d in self.data if d.quarter == quarter and d.year == year and d.region == region]
            if region_data:
                total_profit = sum(d.profit for d in region_data)
                profit_data[region] = total_profit
        return profit_data
    
    def get_quarterly_cost_data(self, quarter: str, year: int) -> Dict[str, float]:
        """Get cost breakdown by region for a quarter"""
        cost_data = {}
        for region in ["North", "South", "East", "West"]:
            region_data = [d for d in self.data if d.quarter == quarter and d.year == year and d.region == region]
            if region_data:
                total_cost = sum(d.cost for d in region_data)
                cost_data[region] = total_cost
        return cost_data
    
    def get_anomalies(self, quarter: Optional[str] = None, year: Optional[int] = None) -> List[RevenueData]:
        """Get all anomalies or anomalies for specific period"""
        anomalies = [d for d in self.data if d.is_anomaly]
        
        if quarter:
            anomalies = [d for d in anomalies if d.quarter == quarter]
        if year:
            anomalies = [d for d in anomalies if d.year == year]
        
        return anomalies
    
    def get_product_performance(self, quarter: str, year: int, region: Optional[str] = None) -> Dict[str, Dict[str, float]]:
        """Get product performance data for a quarter"""
        filtered_data = [d for d in self.data if d.quarter == quarter and d.year == year]
        
        if region:
            filtered_data = [d for d in filtered_data if d.region == region]
        
        product_performance = {}
        for data_point in filtered_data:
            if data_point.product_performance:
                region_key = data_point.region or "Total"
                product_performance[region_key] = data_point.product_performance
        
        return product_performance
    
    def get_highest_lowest_products(self, quarter: str, year: int) -> Dict[str, Dict[str, str]]:
        """Get highest and lowest performing products by region"""
        result = {}
        for region in ["North", "South", "East", "West"]:
            region_data = [d for d in self.data if d.quarter == quarter and d.year == year and d.region == region]
            if region_data:
                data_point = region_data[0]  # Should only be one per region
                result[region] = {
                    "highest": data_point.highest_product,
                    "lowest": data_point.lowest_product
                }
        return result
    
    def get_current_quarter(self) -> str:
        """Get current quarter based on current date"""
        current_month = datetime.now().month
        if current_month <= 3:
            return "Q1"
        elif current_month <= 6:
            return "Q2"
        elif current_month <= 9:
            return "Q3"
        else:
            return "Q4"
    
    def get_latest_available_quarter(self) -> str:
        """Get the latest quarter that has data available"""
        # For demo purposes, return Q1 2025 as the latest available quarter
        return "Q1"
    
    def get_latest_available_year(self) -> int:
        """Get the latest year that has data available"""
        # For demo purposes, return 2025 as the latest available year
        return 2025 
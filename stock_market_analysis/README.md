# Stock Market Analysis 📈

Comprehensive analysis of historical stock market data using Python and the Yahoo Finance API.

## 🎯 Objectives

- Analyze price trends and movements
- Calculate technical indicators (moving averages)
- Assess volatility and risk metrics
- Compare performance across multiple stocks
- Generate actionable trading insights

## 📊 Analysis Features

### Price Analysis
- Historical price trends
- Volume patterns
- High/Low ranges
- Price momentum

### Technical Indicators
- 20-day, 50-day, and 200-day moving averages
- Daily returns calculation
- Rolling volatility metrics
- Support and resistance levels

### Statistical Metrics
- Total return percentage
- Average daily returns
- Volatility (standard deviation)
- Best and worst trading days
- Risk-adjusted returns

## 🚀 Usage

```python
from stock_analysis import StockAnalyzer

# Create analyzer for a stock
analyzer = StockAnalyzer('AAPL', start_date='2024-01-01')

# Fetch and analyze data
analyzer.fetch_data()
analyzer.calculate_moving_averages()
analyzer.calculate_daily_returns()

# Get summary statistics
stats = analyzer.get_summary_statistics()
print(stats)

# Create visualizations
analyzer.plot_price_and_volume()
analyzer.plot_moving_averages()
analyzer.plot_returns_distribution()

# Compare multiple stocks
from stock_analysis import compare_stocks
compare_stocks(['AAPL', 'GOOGL', 'MSFT'])
```

## 📈 Sample Insights

**Example findings from analysis:**
- Identified strong upward trend in Q4 2024
- 50-day MA crossing above 200-day MA (bullish signal)
- Volatility decreased by 15% compared to previous period
- Average daily return of 0.12% with 1.8% standard deviation

## 🛠️ Technical Details

**Data Source:** Yahoo Finance API (yfinance)  
**Analysis Period:** Configurable (default: past year)  
**Update Frequency:** Real-time via API  
**Programming:** Python with pandas, numpy, matplotlib

## 📁 Files

- `stock_analysis.py` - Main analysis script with StockAnalyzer class
- `README.md` - This file
- `examples/` - Example notebooks and scripts

## 🔍 Key Insights

Moving averages help identify:
- **Golden Cross** - 50-day MA crosses above 200-day MA (bullish)
- **Death Cross** - 50-day MA crosses below 200-day MA (bearish)
- **Support/Resistance** - Price tends to bounce off MA lines

Volatility analysis reveals:
- Risk levels for position sizing
- Market sentiment changes
- Optimal entry/exit timing

## 📝 Note

This analysis is for educational purposes only and should not be considered financial advice. Always do your own research and consult with financial professionals before making investment decisions.

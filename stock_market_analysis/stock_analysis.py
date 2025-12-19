"""
Stock Market Analysis
Analyzes historical stock data using yfinance API
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import yfinance as yf
from datetime import datetime, timedelta

# Set style for visualizations
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")


class StockAnalyzer:
    """
    Analyzes stock market data and generates insights.
    """
    
    def __init__(self, ticker, start_date=None, end_date=None):
        """
        Initialize stock analyzer.
        
        Args:
            ticker: Stock ticker symbol (e.g., 'AAPL', 'GOOGL')
            start_date: Start date for analysis (default: 1 year ago)
            end_date: End date for analysis (default: today)
        """
        self.ticker = ticker
        self.end_date = end_date or datetime.now().strftime('%Y-%m-%d')
        self.start_date = start_date or (datetime.now() - timedelta(days=365)).strftime('%Y-%m-%d')
        self.data = None
        
    def fetch_data(self):
        """
        Fetch stock data from Yahoo Finance.
        """
        print(f"Fetching data for {self.ticker}...")
        stock = yf.Ticker(self.ticker)
        self.data = stock.history(start=self.start_date, end=self.end_date)
        
        if self.data.empty:
            raise ValueError(f"No data found for ticker {self.ticker}")
        
        print(f"✓ Fetched {len(self.data)} trading days of data")
        return self.data
    
    def calculate_moving_averages(self, windows=[20, 50, 200]):
        """
        Calculate moving averages for the stock.
        
        Args:
            windows: List of window sizes for moving averages
        """
        if self.data is None:
            self.fetch_data()
        
        for window in windows:
            self.data[f'MA{window}'] = self.data['Close'].rolling(window=window).mean()
        
        print(f"✓ Calculated moving averages: {windows}")
        return self.data
    
    def calculate_daily_returns(self):
        """
        Calculate daily percentage returns.
        """
        if self.data is None:
            self.fetch_data()
        
        self.data['Daily_Return'] = self.data['Close'].pct_change() * 100
        return self.data
    
    def calculate_volatility(self, window=30):
        """
        Calculate rolling volatility (standard deviation of returns).
        
        Args:
            window: Rolling window size for volatility calculation
        """
        if 'Daily_Return' not in self.data.columns:
            self.calculate_daily_returns()
        
        self.data['Volatility'] = self.data['Daily_Return'].rolling(window=window).std()
        return self.data
    
    def get_summary_statistics(self):
        """
        Generate summary statistics for the stock.
        """
        if self.data is None:
            self.fetch_data()
        
        if 'Daily_Return' not in self.data.columns:
            self.calculate_daily_returns()
        
        stats = {
            'Ticker': self.ticker,
            'Start Date': self.data.index[0].strftime('%Y-%m-%d'),
            'End Date': self.data.index[-1].strftime('%Y-%m-%d'),
            'Starting Price': round(self.data['Close'].iloc[0], 2),
            'Ending Price': round(self.data['Close'].iloc[-1], 2),
            'Lowest Price': round(self.data['Close'].min(), 2),
            'Highest Price': round(self.data['Close'].max(), 2),
            'Average Volume': f"{int(self.data['Volume'].mean()):,}",
            'Total Return %': round(((self.data['Close'].iloc[-1] / self.data['Close'].iloc[0]) - 1) * 100, 2),
            'Average Daily Return %': round(self.data['Daily_Return'].mean(), 2),
            'Volatility (Std Dev) %': round(self.data['Daily_Return'].std(), 2),
            'Best Day %': round(self.data['Daily_Return'].max(), 2),
            'Worst Day %': round(self.data['Daily_Return'].min(), 2),
        }
        
        return stats
    
    def plot_price_and_volume(self, save_path=None):
        """
        Create price and volume chart.
        
        Args:
            save_path: Path to save the figure (optional)
        """
        if self.data is None:
            self.fetch_data()
        
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 8), sharex=True)
        
        # Price plot
        ax1.plot(self.data.index, self.data['Close'], label='Close Price', linewidth=2)
        ax1.set_title(f'{self.ticker} Stock Price Analysis', fontsize=16, fontweight='bold')
        ax1.set_ylabel('Price ($)', fontsize=12)
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        # Volume plot
        ax2.bar(self.data.index, self.data['Volume'], label='Volume', alpha=0.6)
        ax2.set_xlabel('Date', fontsize=12)
        ax2.set_ylabel('Volume', fontsize=12)
        ax2.legend()
        ax2.grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"✓ Chart saved to {save_path}")
        
        return fig
    
    def plot_moving_averages(self, save_path=None):
        """
        Plot closing price with moving averages.
        
        Args:
            save_path: Path to save the figure (optional)
        """
        if 'MA20' not in self.data.columns:
            self.calculate_moving_averages()
        
        plt.figure(figsize=(14, 7))
        
        plt.plot(self.data.index, self.data['Close'], label='Close Price', linewidth=2, alpha=0.7)
        plt.plot(self.data.index, self.data['MA20'], label='20-Day MA', linewidth=2, alpha=0.8)
        plt.plot(self.data.index, self.data['MA50'], label='50-Day MA', linewidth=2, alpha=0.8)
        plt.plot(self.data.index, self.data['MA200'], label='200-Day MA', linewidth=2, alpha=0.8)
        
        plt.title(f'{self.ticker} Price with Moving Averages', fontsize=16, fontweight='bold')
        plt.xlabel('Date', fontsize=12)
        plt.ylabel('Price ($)', fontsize=12)
        plt.legend(loc='best')
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"✓ Chart saved to {save_path}")
        
        return plt.gcf()
    
    def plot_returns_distribution(self, save_path=None):
        """
        Plot distribution of daily returns.
        
        Args:
            save_path: Path to save the figure (optional)
        """
        if 'Daily_Return' not in self.data.columns:
            self.calculate_daily_returns()
        
        plt.figure(figsize=(12, 6))
        
        plt.hist(self.data['Daily_Return'].dropna(), bins=50, alpha=0.7, edgecolor='black')
        plt.axvline(self.data['Daily_Return'].mean(), color='red', linestyle='--', 
                   linewidth=2, label=f'Mean: {self.data["Daily_Return"].mean():.2f}%')
        
        plt.title(f'{self.ticker} Daily Returns Distribution', fontsize=16, fontweight='bold')
        plt.xlabel('Daily Return (%)', fontsize=12)
        plt.ylabel('Frequency', fontsize=12)
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"✓ Chart saved to {save_path}")
        
        return plt.gcf()


def compare_stocks(tickers, start_date=None, end_date=None):
    """
    Compare performance of multiple stocks.
    
    Args:
        tickers: List of stock ticker symbols
        start_date: Start date for comparison
        end_date: End date for comparison
    """
    end_date = end_date or datetime.now().strftime('%Y-%m-%d')
    start_date = start_date or (datetime.now() - timedelta(days=365)).strftime('%Y-%m-%d')
    
    # Fetch data for all tickers
    data = {}
    for ticker in tickers:
        stock = yf.Ticker(ticker)
        data[ticker] = stock.history(start=start_date, end=end_date)['Close']
    
    # Create DataFrame
    df = pd.DataFrame(data)
    
    # Normalize to percentage change from start
    df_normalized = (df / df.iloc[0] - 1) * 100
    
    # Plot comparison
    plt.figure(figsize=(14, 7))
    
    for ticker in tickers:
        plt.plot(df_normalized.index, df_normalized[ticker], label=ticker, linewidth=2)
    
    plt.title('Stock Performance Comparison (Normalized)', fontsize=16, fontweight='bold')
    plt.xlabel('Date', fontsize=12)
    plt.ylabel('Return (%)', fontsize=12)
    plt.legend(loc='best')
    plt.grid(True, alpha=0.3)
    plt.axhline(y=0, color='black', linestyle='-', linewidth=0.8, alpha=0.5)
    plt.tight_layout()
    
    return df_normalized


def main():
    """
    Example usage of StockAnalyzer.
    """
    print("Stock Market Analysis Example")
    print("=" * 50)
    
    # Analyze Apple stock
    analyzer = StockAnalyzer('AAPL')
    analyzer.fetch_data()
    analyzer.calculate_moving_averages()
    analyzer.calculate_daily_returns()
    
    # Print summary statistics
    stats = analyzer.get_summary_statistics()
    print("\nSummary Statistics:")
    print("-" * 50)
    for key, value in stats.items():
        print(f"{key:.<30} {value}")
    
    print("\n✓ Analysis complete! Use plot methods to visualize data.")
    
    # Example: Compare tech stocks
    print("\n" + "=" * 50)
    print("Comparing Tech Stocks...")
    compare_stocks(['AAPL', 'GOOGL', 'MSFT', 'AMZN'])
    plt.show()


if __name__ == "__main__":
    main()

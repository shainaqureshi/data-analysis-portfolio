"""
Helper Functions for Data Analysis
Common utilities used across multiple analysis projects
"""

import pandas as pd
import numpy as np
from datetime import datetime


def load_data(filepath, **kwargs):
    """
    Load data from various file formats.
    
    Args:
        filepath: Path to data file
        **kwargs: Additional arguments for pandas read functions
        
    Returns:
        pandas DataFrame
    """
    file_ext = filepath.split('.')[-1].lower()
    
    if file_ext == 'csv':
        return pd.read_csv(filepath, **kwargs)
    elif file_ext in ['xls', 'xlsx']:
        return pd.read_excel(filepath, **kwargs)
    elif file_ext == 'json':
        return pd.read_json(filepath, **kwargs)
    elif file_ext == 'parquet':
        return pd.read_parquet(filepath, **kwargs)
    else:
        raise ValueError(f"Unsupported file format: {file_ext}")


def check_missing_data(df):
    """
    Generate a report of missing data in DataFrame.
    
    Args:
        df: pandas DataFrame
        
    Returns:
        DataFrame with missing data statistics
    """
    missing_stats = pd.DataFrame({
        'Column': df.columns,
        'Missing_Count': df.isnull().sum().values,
        'Missing_Percentage': (df.isnull().sum() / len(df) * 100).values
    })
    
    missing_stats = missing_stats[missing_stats['Missing_Count'] > 0].sort_values(
        'Missing_Percentage', ascending=False
    )
    
    return missing_stats


def detect_outliers_iqr(df, column, multiplier=1.5):
    """
    Detect outliers using the IQR (Interquartile Range) method.
    
    Args:
        df: pandas DataFrame
        column: Column name to check for outliers
        multiplier: IQR multiplier (default: 1.5)
        
    Returns:
        DataFrame with outliers and statistics
    """
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1
    
    lower_bound = Q1 - (multiplier * IQR)
    upper_bound = Q3 + (multiplier * IQR)
    
    outliers = df[(df[column] < lower_bound) | (df[column] > upper_bound)]
    
    stats = {
        'total_records': len(df),
        'outlier_count': len(outliers),
        'outlier_percentage': (len(outliers) / len(df)) * 100,
        'lower_bound': lower_bound,
        'upper_bound': upper_bound,
        'Q1': Q1,
        'Q3': Q3,
        'IQR': IQR
    }
    
    return outliers, stats


def normalize_column(df, column, method='min-max'):
    """
    Normalize a numeric column.
    
    Args:
        df: pandas DataFrame
        column: Column name to normalize
        method: Normalization method ('min-max' or 'z-score')
        
    Returns:
        Series with normalized values
    """
    if method == 'min-max':
        # Scale to 0-1 range
        min_val = df[column].min()
        max_val = df[column].max()
        return (df[column] - min_val) / (max_val - min_val)
    
    elif method == 'z-score':
        # Standardize to mean=0, std=1
        mean = df[column].mean()
        std = df[column].std()
        return (df[column] - mean) / std
    
    else:
        raise ValueError(f"Unknown normalization method: {method}")


def calculate_percentage_change(df, column, periods=1):
    """
    Calculate percentage change over specified periods.
    
    Args:
        df: pandas DataFrame
        column: Column name to calculate change for
        periods: Number of periods to shift (default: 1)
        
    Returns:
        Series with percentage changes
    """
    return df[column].pct_change(periods=periods) * 100


def create_date_features(df, date_column):
    """
    Extract useful features from a datetime column.
    
    Args:
        df: pandas DataFrame
        date_column: Name of datetime column
        
    Returns:
        DataFrame with additional date features
    """
    df = df.copy()
    
    # Ensure column is datetime
    if not pd.api.types.is_datetime64_any_dtype(df[date_column]):
        df[date_column] = pd.to_datetime(df[date_column])
    
    # Extract features
    df['year'] = df[date_column].dt.year
    df['month'] = df[date_column].dt.month
    df['day'] = df[date_column].dt.day
    df['day_of_week'] = df[date_column].dt.dayofweek
    df['day_name'] = df[date_column].dt.day_name()
    df['quarter'] = df[date_column].dt.quarter
    df['is_weekend'] = df['day_of_week'].isin([5, 6]).astype(int)
    
    return df


def get_summary_stats(df, numeric_only=True):
    """
    Generate comprehensive summary statistics.
    
    Args:
        df: pandas DataFrame
        numeric_only: Whether to include only numeric columns
        
    Returns:
        DataFrame with summary statistics
    """
    if numeric_only:
        df = df.select_dtypes(include=[np.number])
    
    stats = df.describe().T
    
    # Add additional statistics
    stats['missing'] = df.isnull().sum()
    stats['missing_pct'] = (df.isnull().sum() / len(df)) * 100
    stats['unique'] = df.nunique()
    stats['skew'] = df.skew()
    stats['kurtosis'] = df.kurtosis()
    
    return stats


def bin_numeric_column(df, column, bins=5, labels=None):
    """
    Bin a numeric column into categories.
    
    Args:
        df: pandas DataFrame
        column: Column name to bin
        bins: Number of bins or list of bin edges
        labels: Labels for the bins (optional)
        
    Returns:
        Series with binned values
    """
    return pd.cut(df[column], bins=bins, labels=labels)


def export_to_excel(dataframes_dict, output_path):
    """
    Export multiple DataFrames to a single Excel file with multiple sheets.
    
    Args:
        dataframes_dict: Dictionary where keys are sheet names and values are DataFrames
        output_path: Path to save the Excel file
    """
    with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
        for sheet_name, df in dataframes_dict.items():
            df.to_excel(writer, sheet_name=sheet_name, index=False)
    
    print(f"✓ Data exported to {output_path}")


def calculate_correlation_matrix(df, method='pearson'):
    """
    Calculate correlation matrix for numeric columns.
    
    Args:
        df: pandas DataFrame
        method: Correlation method ('pearson', 'spearman', 'kendall')
        
    Returns:
        Correlation matrix DataFrame
    """
    numeric_df = df.select_dtypes(include=[np.number])
    return numeric_df.corr(method=method)


def format_large_number(num):
    """
    Format large numbers with appropriate suffixes (K, M, B).
    
    Args:
        num: Number to format
        
    Returns:
        Formatted string
    """
    if num >= 1_000_000_000:
        return f"{num / 1_000_000_000:.2f}B"
    elif num >= 1_000_000:
        return f"{num / 1_000_000:.2f}M"
    elif num >= 1_000:
        return f"{num / 1_000:.2f}K"
    else:
        return str(num)


# Example usage
if __name__ == "__main__":
    print("Helper Functions for Data Analysis")
    print("=" * 50)
    print("\nAvailable functions:")
    
    functions = [
        "load_data() - Load data from various formats",
        "check_missing_data() - Check for missing values",
        "detect_outliers_iqr() - Detect outliers using IQR",
        "normalize_column() - Normalize numeric data",
        "calculate_percentage_change() - Calculate % change",
        "create_date_features() - Extract date features",
        "get_summary_stats() - Comprehensive statistics",
        "bin_numeric_column() - Create bins from numeric data",
        "export_to_excel() - Export to Excel with multiple sheets",
        "calculate_correlation_matrix() - Correlation analysis",
        "format_large_number() - Format numbers with K/M/B suffixes",
    ]
    
    for func in functions:
        print(f"  • {func}")

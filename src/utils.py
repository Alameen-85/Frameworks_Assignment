# src/utils.py - Utility functions for CORD-19 analysis

import pandas as pd
import numpy as np
from pathlib import Path

def load_data(filepath='data/metadata.csv', sample_size=None):
    """
    Load the CORD-19 metadata file
    
    Args:
        filepath: Path to metadata.csv file
        sample_size: If specified, returns a sample of data (useful for large files)
    
    Returns:
        pandas DataFrame
    """
    try:
        print(f"Loading data from {filepath}...")
        df = pd.read_csv(filepath)
        
        if sample_size:
            df = df.sample(n=min(sample_size, len(df)), random_state=42)
            print(f"Loaded sample of {len(df)} rows")
        else:
            print(f"Loaded {len(df)} rows")
        
        return df
    except FileNotFoundError:
        print(f"Error: {filepath} not found. Please download the dataset first.")
        return None

def explore_data(df):
    """
    Perform initial data exploration
    
    Args:
        df: pandas DataFrame
    """
    print("\n" + "="*60)
    print("DATA EXPLORATION REPORT")
    print("="*60)
    
    print(f"\nDataset Shape: {df.shape[0]} rows × {df.shape[1]} columns")
    
    print("\n--- Column Information ---")
    print(df.info())
    
    print("\n--- First Few Rows ---")
    print(df.head())
    
    print("\n--- Missing Values ---")
    missing = df.isnull().sum()
    print(missing[missing > 0] if missing.sum() > 0 else "No missing values")
    
    print("\n--- Basic Statistics ---")
    print(df.describe())

def clean_data(df):
    """
    Clean and prepare the dataset
    
    Args:
        df: pandas DataFrame
    
    Returns:
        Cleaned pandas DataFrame
    """
    df_clean = df.copy()
    
    # Convert publish_time to datetime
    if 'publish_time' in df_clean.columns:
        df_clean['publish_time'] = pd.to_datetime(df_clean['publish_time'], errors='coerce')
        df_clean['year'] = df_clean['publish_time'].dt.year
        df_clean['month'] = df_clean['publish_time'].dt.month
    
    # Extract abstract word count
    if 'abstract' in df_clean.columns:
        df_clean['abstract_word_count'] = df_clean['abstract'].fillna('').str.split().str.len()
    
    # Extract title word count
    if 'title' in df_clean.columns:
        df_clean['title_word_count'] = df_clean['title'].fillna('').str.split().str.len()
    
    # Remove rows with missing titles
    if 'title' in df_clean.columns:
        df_clean = df_clean.dropna(subset=['title'])
    
    print(f"Cleaned dataset shape: {df_clean.shape}")
    return df_clean

def get_top_journals(df, n=10):
    """Get top publishing journals"""
    if 'journal' in df.columns:
        return df['journal'].value_counts().head(n)
    return None

def get_top_sources(df, n=10):
    """Get top data sources"""
    if 'source_x' in df.columns:
        return df['source_x'].value_counts().head(n)
    return None

def get_publications_by_year(df):
    """Get publication count by year"""
    if 'year' in df.columns:
        return df['year'].value_counts().sort_index()
    return None

def extract_title_words(df, n_words=50):
    """Extract most frequent words from titles"""
    if 'title' not in df.columns:
        return None
    
    from collections import Counter
    
    # Combine all titles
    all_titles = ' '.join(df['title'].fillna('').str.lower())
    
    # Simple word extraction (basic stop word removal)
    stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by', 'from', 'is', 'are', 'was', 'were', 'be', 'as', 'it', 'this', 'that', 'which', 'who', 'where', 'when', 'why', 'how', 'all', 'each', 'every', 'both', 'few', 'more', 'most', 'other', 'some', 'such', 'no', 'nor', 'not', 'only', 'same', 'so', 'than', 'too', 'very', 'can', 'just', 'should', 'now', '19', 'covid', '-', '--'}
    
    words = [w for w in all_titles.split() if len(w) > 3 and w not in stop_words and w.isalpha()]
    word_freq = Counter(words).most_common(n_words)
    
    return pd.DataFrame(word_freq, columns=['word', 'frequency'])

def save_cleaned_data(df, filepath='data/cleaned_metadata.csv'):
    """Save cleaned dataset"""
    df.to_csv(filepath, index=False)
    print(f"Cleaned data saved to {filepath}")

if __name__ == "__main__":
    df = load_data()
    if df is not None:
        explore_data(df)
        df_clean = clean_data(df)
        save_cleaned_data(df_clean)
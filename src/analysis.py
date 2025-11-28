# src/analysis.py - Main data analysis and visualization script

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
from utils import load_data, clean_data, get_top_journals, get_publications_by_year, extract_title_words

# Set style for better-looking plots
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

def plot_publications_over_time(df, save_path='visualizations/publications_over_time.png'):
    """Plot number of publications over time"""
    pub_by_year = get_publications_by_year(df)
    
    if pub_by_year is None:
        print("Cannot create time series plot - 'year' column not found")
        return
    
    plt.figure(figsize=(12, 6))
    pub_by_year.plot(kind='bar', color='steelblue', edgecolor='black')
    plt.title('COVID-19 Research Publications by Year', fontsize=14, fontweight='bold')
    plt.xlabel('Year')
    plt.ylabel('Number of Publications')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    print(f"Saved: {save_path}")
    plt.close()

def plot_top_journals(df, n=15, save_path='visualizations/top_journals.png'):
    """Create bar chart of top publishing journals"""
    top_journals = get_top_journals(df, n)
    
    if top_journals is None:
        print("Cannot create journals plot - 'journal' column not found")
        return
    
    plt.figure(figsize=(12, 8))
    top_journals.plot(kind='barh', color='coral', edgecolor='black')
    plt.title(f'Top {n} Journals Publishing COVID-19 Research', fontsize=14, fontweight='bold')
    plt.xlabel('Number of Publications')
    plt.ylabel('Journal')
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    print(f"Saved: {save_path}")
    plt.close()

def create_title_wordcloud(df, save_path='visualizations/title_wordcloud.png'):
    """Generate word cloud from paper titles"""
    if 'title' not in df.columns:
        print("Cannot create wordcloud - 'title' column not found")
        return
    
    # Combine all titles
    all_titles = ' '.join(df['title'].fillna('').astype(str))
    
    # Create wordcloud
    wordcloud = WordCloud(width=1200, height=600, background_color='white').generate(all_titles)
    
    plt.figure(figsize=(14, 7))
    plt.imshow(wordcloud, interpolation='bilinear')
    plt.axis('off')
    plt.title('Word Cloud of Research Paper Titles', fontsize=14, fontweight='bold', pad=20)
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    print(f"Saved: {save_path}")
    plt.close()

def plot_sources_distribution(df, n=10, save_path='visualizations/sources_distribution.png'):
    """Plot distribution of papers by source"""
    if 'source_x' not in df.columns:
        print("Cannot create sources plot - 'source_x' column not found")
        return
    
    top_sources = df['source_x'].value_counts().head(n)
    
    plt.figure(figsize=(12, 8))
    top_sources.plot(kind='barh', color='lightgreen', edgecolor='black')
    plt.title(f'Top {n} Data Sources for COVID-19 Research Papers', fontsize=14, fontweight='bold')
    plt.xlabel('Number of Papers')
    plt.ylabel('Source')
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    print(f"Saved: {save_path}")
    plt.close()

def plot_abstract_statistics(df, save_path='visualizations/abstract_stats.png'):
    """Plot abstract word count distribution"""
    if 'abstract_word_count' not in df.columns:
        print("Cannot create abstract stats plot - 'abstract_word_count' not found")
        return
    
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    
    # Histogram
    axes[0].hist(df['abstract_word_count'].dropna(), bins=50, color='skyblue', edgecolor='black')
    axes[0].set_title('Distribution of Abstract Word Count')
    axes[0].set_xlabel('Word Count')
    axes[0].set_ylabel('Frequency')
    
    # Box plot
    axes[1].boxplot(df['abstract_word_count'].dropna())
    axes[1].set_title('Abstract Word Count - Box Plot')
    axes[1].set_ylabel('Word Count')
    
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    print(f"Saved: {save_path}")
    plt.close()

def print_summary_statistics(df):
    """Print summary statistics to console"""
    print("\n" + "="*70)
    print("CORD-19 ANALYSIS SUMMARY")
    print("="*70)
    
    if 'year' in df.columns:
        print(f"\nYear Range: {int(df['year'].min())} - {int(df['year'].max())}")
        print(f"Total Publications: {len(df)}")
    
    if 'journal' in df.columns:
        print(f"\nUnique Journals: {df['journal'].nunique()}")
        print(f"Top Journal: {df['journal'].value_counts().index[0]} ({df['journal'].value_counts().values[0]} papers)")
    
    if 'source_x' in df.columns:
        print(f"\nData Sources: {df['source_x'].nunique()}")
        print(f"Top Source: {df['source_x'].value_counts().index[0]} ({df['source_x'].value_counts().values[0]} papers)")
    
    if 'abstract_word_count' in df.columns:
        print(f"\nAbstract Word Count:")
        print(f"  Mean: {df['abstract_word_count'].mean():.0f} words")
        print(f"  Median: {df['abstract_word_count'].median():.0f} words")
        print(f"  Min: {df['abstract_word_count'].min():.0f} words")
        print(f"  Max: {df['abstract_word_count'].max():.0f} words")
    
    print("\n" + "="*70 + "\n")

def main():
    """Main execution function"""
    import os
    
    # Create visualizations directory
    os.makedirs('visualizations', exist_ok=True)
    
    # Load and clean data
    print("Starting CORD-19 Analysis...\n")
    df = load_data(sample_size=50000)  # Use sample for faster processing
    
    if df is None:
        print("Failed to load data. Exiting.")
        return
    
    df_clean = clean_data(df)
    
    # Print summary statistics
    print_summary_statistics(df_clean)
    
    # Create visualizations
    print("Creating visualizations...\n")
    plot_publications_over_time(df_clean)
    plot_top_journals(df_clean, n=15)
    create_title_wordcloud(df_clean)
    plot_sources_distribution(df_clean, n=10)
    plot_abstract_statistics(df_clean)
    
    print("\n✓ Analysis complete! Check the 'visualizations' folder for results.")

if __name__ == "__main__":
    main()
# src/streamlit_app.py - Interactive Streamlit dashboard for CORD-19 data

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
from utils import load_data, clean_data, get_top_journals, get_publications_by_year, extract_title_words

# Page configuration
st.set_page_config(
    page_title="CORD-19 Data Explorer",
    page_icon="📊",
    layout="wide"
)

# Custom styling
sns.set_style("whitegrid")

# Cache data loading for performance
@st.cache_data
def get_data():
    df = load_data(sample_size=50000)
    if df is not None:
        df = clean_data(df)
    return df

def main():
    # Header
    st.title("🦠 COVID-19 Research Data Explorer")
    st.markdown("Interactive analysis of CORD-19 research papers")
    st.markdown("---")
    
    # Load data
    with st.spinner("Loading data..."):
        df = get_data()
    
    if df is None:
        st.error("❌ Failed to load data. Please ensure metadata.csv is in the data folder.")
        return
    
    # Sidebar - Navigation
    st.sidebar.title("📋 Navigation")
    page = st.sidebar.radio(
        "Select a section:",
        ["Overview", "Time Series Analysis", "Journal Analysis", "Word Analysis", "Data Explorer"]
    )
    
    # ============================================================
    # PAGE 1: OVERVIEW
    # ============================================================
    if page == "Overview":
        st.header("📊 Dataset Overview")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Papers", f"{len(df):,}")
        with col2:
            st.metric("Unique Journals", df['journal'].nunique() if 'journal' in df.columns else "N/A")
        with col3:
            st.metric("Data Sources", df['source_x'].nunique() if 'source_x' in df.columns else "N/A")
        with col4:
            if 'year' in df.columns:
                st.metric("Year Range", f"{int(df['year'].min())} - {int(df['year'].max())}")
        
        st.markdown("---")
        
        # Show first rows
        st.subheader("Sample of Data")
        sample_cols = ['title', 'journal', 'publish_time', 'source_x']
        available_cols = [col for col in sample_cols if col in df.columns]
        st.dataframe(df[available_cols].head(10), use_container_width=True)
        
        # Data info
        st.subheader("Column Information")
        col_info = pd.DataFrame({
            'Column': df.columns,
            'Data Type': df.dtypes.astype(str),
            'Non-Null Count': df.count(),
            'Missing Values': df.isnull().sum()
        })
        st.dataframe(col_info, use_container_width=True)
    
    # ============================================================
    # PAGE 2: TIME SERIES ANALYSIS
    # ============================================================
    elif page == "Time Series Analysis":
        st.header("📈 Publication Trends Over Time")
        
        if 'year' in df.columns:
            pub_by_year = get_publications_by_year(df)
            
            col1, col2 = st.columns([3, 1])
            
            with col1:
                fig, ax = plt.subplots(figsize=(14, 6))
                pub_by_year.plot(kind='bar', ax=ax, color='steelblue', edgecolor='black')
                ax.set_title('COVID-19 Research Publications by Year', fontsize=14, fontweight='bold')
                ax.set_xlabel('Year')
                ax.set_ylabel('Number of Publications')
                plt.xticks(rotation=45)
                st.pyplot(fig)
            
            with col2:
                st.subheader("Statistics")
                st.write(f"Peak Year: {pub_by_year.idxmax()} ({pub_by_year.max()} papers)")
                st.write(f"Average/Year: {pub_by_year.mean():.0f}")
            
            # Monthly breakdown for selected year
            st.markdown("---")
            st.subheader("Monthly Breakdown")
            selected_year = st.selectbox("Select year for monthly view:", 
                                        sorted(df['year'].dropna().unique(), reverse=True))
            
            year_data = df[df['year'] == selected_year]
            if 'month' in df.columns:
                monthly = year_data['month'].value_counts().sort_index()
                
                fig, ax = plt.subplots(figsize=(12, 5))
                monthly.plot(kind='bar', ax=ax, color='coral', edgecolor='black')
                ax.set_title(f'Monthly Publications in {int(selected_year)}', fontsize=12, fontweight='bold')
                ax.set_xlabel('Month')
                ax.set_ylabel('Number of Publications')
                plt.xticks(rotation=0)
                st.pyplot(fig)
        else:
            st.warning("⚠️ 'year' column not found in data")
    
    # ============================================================
    # PAGE 3: JOURNAL ANALYSIS
    # ============================================================
    elif page == "Journal Analysis":
        st.header("📚 Journal Publication Analysis")
        
        if 'journal' in df.columns:
            col1, col2 = st.columns([3, 1])
            
            with col1:
                n_journals = st.slider("Number of journals to display:", 5, 30, 15)
                top_journals = get_top_journals(df, n=n_journals)
                
                fig, ax = plt.subplots(figsize=(12, 8))
                top_journals.plot(kind='barh', ax=ax, color='lightgreen', edgecolor='black')
                ax.set_title(f'Top {n_journals} Journals Publishing COVID-19 Research', 
                            fontsize=14, fontweight='bold')
                ax.set_xlabel('Number of Publications')
                plt.tight_layout()
                st.pyplot(fig)
            
            with col2:
                st.subheader("Top Journal")
                top = df['journal'].value_counts().index[0]
                count = df['journal'].value_counts().values[0]
                st.write(f"**{top}**")
                st.write(f"{count} papers")
            
            # Journal search
            st.markdown("---")
            st.subheader("Search Journal")
            search_journal = st.text_input("Enter journal name:")
            if search_journal:
                matching = df[df['journal'].str.contains(search_journal, case=False, na=False)]
                st.write(f"Found {len(matching)} papers in journals matching '{search_journal}'")
                st.dataframe(matching[['title', 'journal', 'publish_time']].head(10), use_container_width=True)
        else:
            st.warning("⚠️ 'journal' column not found in data")
    
    # ============================================================
    # PAGE 4: WORD ANALYSIS
    # ============================================================
    elif page == "Word Analysis":
        st.header("🔤 Word Analysis")
        
        col1, col2 = st.columns(2)
        
        if 'title' in df.columns:
            with col1:
                st.subheader("Title Word Cloud")
                try:
                    all_titles = ' '.join(df['title'].fillna('').astype(str))
                    wordcloud = WordCloud(width=600, height=400, background_color='white').generate(all_titles)
                    
                    fig, ax = plt.subplots(figsize=(8, 6))
                    ax.imshow(wordcloud, interpolation='bilinear')
                    ax.axis('off')
                    st.pyplot(fig)
                except Exception as e:
                    st.error(f"Error creating wordcloud: {e}")
            
            with col2:
                st.subheader("Most Frequent Title Words")
                n_words = st.slider("Number of words to show:", 10, 50, 30)
                top_words = extract_title_words(df, n_words=n_words)
                
                if top_words is not None:
                    fig, ax = plt.subplots(figsize=(10, 6))
                    ax.barh(top_words['word'].head(n_words), top_words['frequency'].head(n_words), 
                           color='steelblue', edgecolor='black')
                    ax.set_xlabel('Frequency')
                    ax.set_title('Most Frequent Words in Titles')
                    ax.invert_yaxis()
                    st.pyplot(fig)
        else:
            st.warning("⚠️ 'title' column not found in data")
    
    # ============================================================
    # PAGE 5: DATA EXPLORER
    # ============================================================
    elif page == "Data Explorer":
        st.header("🔍 Data Explorer")
        
        st.subheader("Filter & Search Papers")
        
        # Search by title
        title_search = st.text_input("Search by title keywords:")
        
        filtered_df = df.copy()
        
        if title_search:
            filtered_df = filtered_df[filtered_df['title'].str.contains(title_search, case=False, na=False)]
        
        # Filter by journal
        if 'journal' in df.columns:
            selected_journals = st.multiselect(
                "Filter by journal:",
                df['journal'].dropna().unique()[:50],
                default=None
            )
            if selected_journals:
                filtered_df = filtered_df[filtered_df['journal'].isin(selected_journals)]
        
        # Filter by source
        if 'source_x' in df.columns:
            selected_sources = st.multiselect(
                "Filter by source:",
                df['source_x'].dropna().unique(),
                default=None
            )
            if selected_sources:
                filtered_df = filtered_df[filtered_df['source_x'].isin(selected_sources)]
        
        # Filter by year
        if 'year' in df.columns:
            year_range = st.slider(
                "Filter by year range:",
                int(df['year'].min()),
                int(df['year'].max()),
                (int(df['year'].min()), int(df['year'].max()))
            )
            filtered_df = filtered_df[(filtered_df['year'] >= year_range[0]) & 
                                      (filtered_df['year'] <= year_range[1])]
        
        st.write(f"**Showing {len(filtered_df)} papers** (out of {len(df)} total)")
        
        # Display results
        display_cols = [col for col in ['title', 'journal', 'publish_time', 'source_x', 'authors'] 
                       if col in filtered_df.columns]
        st.dataframe(filtered_df[display_cols], use_container_width=True)
        
        # Download option
        csv = filtered_df.to_csv(index=False)
        st.download_button(
            label="Download filtered data as CSV",
            data=csv,
            file_name="cord19_filtered.csv",
            mime="text/csv"
        )

if __name__ == "__main__":
    main()
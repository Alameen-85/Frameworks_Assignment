# CORD-19 Data Analysis Project

A comprehensive data analysis and interactive dashboard for COVID-19 research papers using the CORD-19 dataset.

## 📋 Project Overview

This project guides you through:
- Loading and exploring real-world research data
- Data cleaning and preparation
- Creating meaningful visualizations
- Building an interactive Streamlit web application
- Presenting data insights effectively

## 🛠️ Requirements

- Python 3.7+
- pandas
- matplotlib
- seaborn
- streamlit
- wordcloud
- numpy
- jupyter (optional)

## 📦 Installation

### Quick Setup (All in One)

```bash
# Clone or navigate to your project directory
cd Frameworks_Assignment

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install all dependencies
pip install pandas matplotlib seaborn streamlit wordcloud jupyter numpy
```

### Step-by-Step Setup

```bash
# 1. Create project structure
mkdir -p data notebooks src visualizations

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate  # Windows

# 3. Install packages
pip install -r requirements.txt
```

### Create requirements.txt

```bash
cat > requirements.txt << 'EOF'
pandas>=1.3.0
matplotlib>=3.4.0
seaborn>=0.11.0
streamlit>=1.0.0
wordcloud>=1.8.0
numpy>=1.21.0
jupyter>=1.0.0
kaggle>=1.5.0
EOF
```

## 📥 Download Dataset

### Option 1: Using Kaggle API (Recommended)

```bash
# Install Kaggle CLI
pip install kaggle

# Set up Kaggle credentials
# 1. Go to https://www.kaggle.com/settings/account
# 2. Click "Create New Token"
# 3. Place kaggle.json in ~/.kaggle/

# Download dataset
kaggle datasets download -d allen-institute-for-ai/CORD-19-research-challenge -p data/
unzip data/CORD-19-research-challenge.zip -d data/
rm data/CORD-19-research-challenge.zip
```

### Option 2: Manual Download

1. Visit: https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge
2. Download `metadata.csv`
3. Place it in the `data/` folder

### Option 3: For Quick Testing (Download Sample)

The code supports working with samples of the data:

```python
# In any script, use:
df = load_data(sample_size=10000)  # Uses 10,000 random rows
```

## 🚀 Usage

### 1. Run Data Analysis

```bash
# Navigate to src folder
cd src

# Run analysis script
python analysis.py
```

This will:
- Load and clean the data
- Print summary statistics
- Generate visualizations in the `visualizations/` folder

### 2. Launch Interactive Dashboard

```bash
# From project root
streamlit run src/streamlit_app.py
```

Then open your browser to: `http://localhost:8501`

### 3. Jupyter Exploration (Optional)

```bash
jupyter notebook notebooks/exploration.ipynb
```

## 📊 Project Structure

```
Frameworks_Assignment/
├── data/
│   ├── metadata.csv              # Dataset file
│   └── cleaned_metadata.csv      # Cleaned version (generated)
├── src/
│   ├── utils.py                  # Utility functions
│   ├── analysis.py               # Main analysis script
│   └── streamlit_app.py          # Interactive dashboard
├── notebooks/
│   └── exploration.ipynb         # Jupyter notebook
├── visualizations/               # Generated charts
│   ├── publications_over_time.png
│   ├── top_journals.png
│   ├── title_wordcloud.png
│   ├── sources_distribution.png
│   └── abstract_stats.png
├── README.md
├── requirements.txt
└── .gitignore
```

## 🔧 Script Details

### utils.py - Utility Functions

- `load_data()` - Load CSV with optional sampling
- `explore_data()` - Print data exploration report
- `clean_data()` - Clean and prepare dataset
- `get_top_journals()` - Get top publishing journals
- `get_top_sources()` - Get top data sources
- `get_publications_by_year()` - Publication counts by year
- `extract_title_words()` - Extract frequent words from titles

### analysis.py - Analysis Script

Generates visualizations:
- Publications over time
- Top publishing journals
- Word cloud of titles
- Source distribution
- Abstract statistics

### streamlit_app.py - Interactive Dashboard

Pages:
1. **Overview** - Dataset summary and statistics
2. **Time Series Analysis** - Publication trends
3. **Journal Analysis** - Top journals and search
4. **Word Analysis** - Word frequency and cloud
5. **Data Explorer** - Filter and search papers

## 📈 Key Visualizations

1. **Publications Over Time** - Bar chart of papers per year
2. **Top Journals** - Horizontal bar chart of publishing journals
3. **Title Word Cloud** - Visual representation of frequent title words
4. **Sources Distribution** - Papers per data source
5. **Abstract Statistics** - Histogram and box plot of abstract lengths

## 💡 Tips for Success

### Working with Large Files

```python
# Use sampling for faster processing
df = load_data(sample_size=50000)

# Or work with specific time period
df = df[df['year'] >= 2020]
```

### Debugging

```python
# Check what columns are available
print(df.columns.tolist())

# Check data types
print(df.dtypes)

# See first few rows
print(df.head())
```

### Performance Optimization

```bash
# Run streamlit with specific options
streamlit run src/streamlit_app.py --logger.level=error

# Cache data in Streamlit with @st.cache_data decorator
```

## 🔄 Git Workflow

```bash
# Initialize repository
git init
git config user.name "Your Name"
git config user.email "your@email.com"

# Add files
git add .
git commit -m "Initial CORD-19 analysis project"

# Connect to GitHub
git remote add origin https://github.com/yourusername/Frameworks_Assignment.git
git branch -M main
git push -u origin main
```

## 📝 Assignment Checklist

- [ ] Download metadata.csv dataset
- [ ] Set up virtual environment
- [ ] Install all dependencies
- [ ] Run data exploration (utils.py)
- [ ] Run analysis script (analysis.py)
- [ ] Review generated visualizations
- [ ] Launch Streamlit app (streamlit_app.py)
- [ ] Test all dashboard features
- [ ] Create GitHub repository
- [ ] Push code to GitHub
- [ ] Submit GitHub URL

## 🆘 Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'streamlit'"
```bash
pip install streamlit
```

### Issue: "FileNotFoundError: metadata.csv"
```bash
# Check file location
ls -l data/metadata.csv

# Download from Kaggle
kaggle datasets download -d allen-institute-for-ai/CORD-19-research-challenge -p data/
```

### Issue: Streamlit not loading data
```python
# Try using sample
df = load_data(sample_size=10000)

# Check file path
import os
print(os.path.exists('data/metadata.csv'))
```

### Issue: Slow performance
```python
# Reduce data size
df = load_data(sample_size=5000)

# Or use year filter
df = df[df['year'].isin([2020, 2021])]
```

## 📚 Resources

- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Matplotlib Documentation](https://matplotlib.org/)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [WordCloud Documentation](https://github.com/amueller/word_cloud)
- [CORD-19 Dataset](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge)

## 📄 License

This project is for educational purposes.

## 👤 Author

Your Name / Your ID

---

**Last Updated**: November 2024  
**Status**: Complete and Ready for Submission

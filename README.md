# 🎬 Netflix Data Analysis: Cleaning, Analysis & Visualization

<div align="center">

**A comprehensive data analysis project exploring Netflix content from 2008-2021**

[📊 Dataset](#-dataset) • [🚀 Features](#-features) • [💻 Installation](#-installation) • [📈 Visualizations](#-visualizations)

</div>

---

## 📖 About

This project performs comprehensive data cleaning, exploratory data analysis (EDA), and visualization on Netflix's content dataset. The dataset contains information about movies and TV shows added to Netflix from 2008 to 2021, with content release years ranging from 1925 to 2021.

### 🎯 Project Goals

- ✅ **Data Cleaning**: Handle missing values, duplicates, and data type conversions
- ✅ **Data Analysis**: Explore content trends, genres, ratings, and geographical distribution
- ✅ **Visualization**: Create insightful charts and graphs to understand Netflix's content library
- ✅ **Feature Engineering**: Extract temporal features and split complex columns

---

## 📊 Dataset

| Feature | Description |
|---------|-------------|
| **Rows** | 8,790 entries |
| **Columns** | 10 original features |
| **Time Period** | 2008-2021 (date added) |
| **Content Range** | 1925-2021 (release year) |
| **Content Types** | Movies & TV Shows |

### 📋 Dataset Columns

- `show_id` - Unique identifier for each show
- `type` - Content type (Movie/TV Show)
- `title` - Title of the content
- `director` - Director name(s)
- `country` - Country of origin
- `date_added` - Date added to Netflix
- `release_year` - Original release year
- `rating` - Content rating
- `duration` - Duration (minutes for movies, seasons for TV shows)
- `listed_in` - Genres/categories

---

## 🚀 Features

### 🧹 Data Cleaning
- ✨ Null value treatment (2,588 directors, 287 countries with "Not Given")
- 🔍 Duplicate detection and removal
- 📅 Date conversion and temporal feature extraction
- 🔧 Column splitting (duration, genres)
- 🏷️ Missing value flag creation

### 📈 Analysis & Insights
- 📊 Content type distribution (Movies vs TV Shows)
- ⭐ Rating frequency analysis
- 🌍 Top countries by content volume
- 📅 Monthly and yearly release trends
- 🎭 Genre popularity analysis
- 👨‍🎬 Top directors analysis
- ⏱️ Duration distribution patterns

### 🎨 Visualizations
- 📉 Bar charts and pie charts
- 📈 Time series plots
- 📊 Distribution histograms
- 🎯 Genre analysis charts
- 📍 Geographic content analysis

---

## 💻 Installation

### Prerequisites

Make sure you have Python 3.8+ installed on your system.

### Step 1: Clone the Repository

```bash
git clone <your-repo-url>
cd "Project 5"
```

### Step 2: Install Dependencies

```bash
pip install pandas numpy matplotlib seaborn wordcloud
```

Or install from requirements (if available):

```bash
pip install -r requirements.txt
```

### Step 3: Run the Analysis

```bash
python netflix_analysis.py
```

---

## 📈 Visualizations

The project generates **12 comprehensive visualizations**:

| # | Visualization | Description |
|---|--------------|-------------|
| 1️⃣ | Content Type Distribution | Movies vs TV Shows comparison |
| 2️⃣ | Rating Distribution | Bar chart of all ratings |
| 3️⃣ | Rating Pie Chart | Top 8 ratings breakdown |
| 4️⃣ | Top 10 Countries | Countries with most content |
| 5️⃣ | Monthly Releases | Release trends by month |
| 6️⃣ | Yearly Releases | Release trends by year |
| 7️⃣ | Top Movie Genres | Most popular movie genres |
| 8️⃣ | Top TV Show Genres | Most popular TV show genres |
| 9️⃣ | Top 15 Directors | Directors with most titles |
| 🔟 | Word Cloud | Movie titles visualization |
| 1️⃣1️⃣ | Most Common Genres | Overall genre popularity |
| 1️⃣2️⃣ | Release Year Distribution | Historical content distribution |
| 1️⃣3️⃣ | Movie Duration Distribution | Duration patterns analysis |

### 📸 Sample Visualizations

<div align="center">

![Content Type](1_content_type_distribution.png)
*Content Type Distribution*

![Rating](2_rating_distribution.png)
*Rating Distribution*

![Top Countries](4_top_countries.png)
*Top 10 Countries*

</div>

---

## 🛠️ Technologies Used

<div align="center">

| Technology | Purpose | Version |
|------------|---------|---------|
| 🐍 **Python** | Programming Language | 3.8+ |
| 📊 **Pandas** | Data Manipulation & Analysis | Latest |
| 🔢 **NumPy** | Numerical Computing | Latest |
| 📈 **Matplotlib** | Data Visualization | Latest |
| 🎨 **Seaborn** | Statistical Visualization | Latest |
| ☁️ **WordCloud** | Text Visualization | Latest |

</div>

---

## 📊 Key Insights

### 📈 Content Statistics
- **Total Entries**: 8,790
- **Movies**: 6,126 (69.7%)
- **TV Shows**: 2,664 (30.3%)
- **Unique Directors**: 4,527
- **Unique Countries**: 85

### 🌍 Top Countries
1. 🇺🇸 United States (3,240 titles)
2. 🇮🇳 India (1,057 titles)
3. 🇬🇧 United Kingdom (638 titles)
4. 🇵🇰 Pakistan (421 titles)

### ⭐ Most Common Ratings
- TV-MA (3,205 titles)
- TV-14 (2,157 titles)
- TV-PG (861 titles)
- R (799 titles)

### 📅 Trends
- **Peak Addition Year**: 2019-2021
- **Content Range**: 1925-2021
- **Monthly Pattern**: Consistent releases throughout the year

---

## 🎯 Usage Example

```python
# Load the cleaned dataset
import pandas as pd

df = pd.read_csv('netflix_cleaned.csv')

# View basic statistics
print(df.describe())

# Filter movies
movies = df[df['type'] == 'Movie']
print(f"Total Movies: {len(movies)}")

# Filter by country
us_content = df[df['country'] == 'United States']
print(f"US Content: {len(us_content)}")
```

---

## 📝 Data Cleaning Steps

1. **Duplicate Removal** ✅
   - Checked for and removed duplicate entries

2. **Null Value Treatment** ✅
   - Replaced "Not Given" with NaN
   - Created missing value flags

3. **Date Conversion** ✅
   - Converted `date_added` to datetime format
   - Extracted year, month, and day features

4. **Column Splitting** ✅
   - Split `duration` into numeric and unit
   - Split `listed_in` into genre lists

5. **Data Type Optimization** ✅
   - Optimized data types for better performance

---

## 🎨 Visualization Features

- **High-Quality Output**: All visualizations saved as PNG (300 DPI)
- **Professional Styling**: Clean, modern design with Seaborn
- **Comprehensive Coverage**: 12+ different analysis perspectives
- **Color-Coded Charts**: Meaningful color palettes for better readability

---

## 📌 Notes

- The cleaned dataset contains **18 columns** (original 10 + 8 engineered features)
- Only original and cleaned datasets are saved (no intermediate files)
- All visualizations are automatically generated and saved
- The script handles missing dependencies gracefully

---

</div>
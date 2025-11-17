import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
try:
    from wordcloud import WordCloud  # type: ignore
    HAS_WORDCLOUD = True
except ImportError:
    HAS_WORDCLOUD = False
    print("Warning: wordcloud not installed. Word cloud visualization will be skipped.")
import warnings
warnings.filterwarnings('ignore')

# Set style for better visualizations
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

print("="*80)
print("NETFLIX DATA: CLEANING, ANALYSIS AND VISUALIZATION")
print("="*80)

# ============================================================================
# STEP 1: LOAD THE DATASET
# ============================================================================
print("\n[STEP 1] Loading the dataset...")
data = pd.read_csv('netflix1.csv')
print(f"Dataset shape: {data.shape}")
print(f"Columns: {list(data.columns)}")

# ============================================================================
# STEP 2: DATA CLEANING
# ============================================================================
print("\n" + "="*80)
print("[STEP 2] DATA CLEANING")
print("="*80)

# Create a copy for cleaning
df = data.copy()

# 2.1 Check for duplicates
print("\n[2.1] Checking for duplicates...")
duplicates = df.duplicated().sum()
print(f"Found {duplicates} duplicate rows")
if duplicates > 0:
    df = df.drop_duplicates()
    print(f"[OK] Removed {duplicates} duplicate rows")
else:
    print("[OK] No duplicates found")

# 2.2 Check for nulls and "Not Given" values
print("\n[2.2] Checking for nulls and 'Not Given' values...")
print("Null values:")
print(df.isnull().sum())
print("\n'Not Given' values:")
print("Director:", (df['director'] == 'Not Given').sum())
print("Country:", (df['country'] == 'Not Given').sum())

# Handle "Not Given" - replace with NaN for proper handling
df['director'] = df['director'].replace('Not Given', np.nan)
df['country'] = df['country'].replace('Not Given', np.nan)

# 2.3 Convert date_added to datetime
print("\n[2.3] Converting date_added to datetime...")
df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')
print(f"[OK] Converted date_added to datetime")
print(f"  Missing dates: {df['date_added'].isnull().sum()}")

# 2.4 Extract year, month, day from date_added
print("\n[2.4] Extracting year, month, day from date_added...")
df['year_added'] = df['date_added'].dt.year
df['month_added'] = df['date_added'].dt.month
df['day_added'] = df['date_added'].dt.day
print("[OK] Extracted temporal features")

# 2.5 Split duration column into numeric value and unit
print("\n[2.5] Processing duration column...")
# For movies: extract minutes, for TV shows: extract seasons
df['duration_numeric'] = df['duration'].str.extract(r'(\d+)').astype(float)
df['duration_unit'] = df['duration'].str.extract(r'([a-zA-Z]+)')
print("[OK] Split duration into numeric and unit")

# 2.6 Split listed_in (genres) - create a list column
print("\n[2.6] Processing genres (listed_in)...")
df['genres_list'] = df['listed_in'].str.split(', ')
print("[OK] Created genres list column")

# 2.7 Handle missing values in critical columns
print("\n[2.7] Handling missing values...")
# For director and country, we'll keep NaN as they might be useful for analysis
# But we can create a flag for missing values
df['director_missing'] = df['director'].isnull()
df['country_missing'] = df['country'].isnull()
print("[OK] Created missing value flags")

# 2.8 Data type optimization
print("\n[2.8] Optimizing data types...")
df['release_year'] = df['release_year'].astype(int)
print("[OK] Optimized data types")

print(f"\n[OK] Cleaning complete! Final shape: {df.shape}")

# Save cleaned dataset
print("\n[Saving] Cleaned dataset...")
df.to_csv('netflix_cleaned.csv', index=False)
print("[OK] Cleaned dataset saved as 'netflix_cleaned.csv'")

# ============================================================================
# STEP 3: EXPLORATORY DATA ANALYSIS (EDA)
# ============================================================================
print("\n" + "="*80)
print("[STEP 3] EXPLORATORY DATA ANALYSIS")
print("="*80)

# 3.1 Content Type Distribution
print("\n[3.1] Content Type Distribution...")
type_counts = df['type'].value_counts()
print(type_counts)

fig, axes = plt.subplots(1, 2, figsize=(14, 6))
sns.countplot(data=df, x='type', ax=axes[0], palette='Set2')
axes[0].set_title('Distribution of Content by Type', fontsize=14, fontweight='bold')
axes[0].set_xlabel('Type')
axes[0].set_ylabel('Count')

plt.pie(type_counts.values, labels=type_counts.index, autopct='%1.1f%%', 
        colors=['#FF6B6B', '#4ECDC4'], startangle=90)
axes[1].set_title('Total Content on Netflix', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('1_content_type_distribution.png', dpi=300, bbox_inches='tight')
print("[OK] Saved: 1_content_type_distribution.png")
plt.close()

# 3.2 Rating Distribution
print("\n[3.2] Rating Distribution...")
ratings = df['rating'].value_counts().reset_index()
ratings.columns = ['rating', 'count']
ratings = ratings.sort_values(by='count', ascending=False)

plt.figure(figsize=(12, 6))
sns.barplot(data=ratings, x='rating', y='count', palette='viridis')
plt.title('Rating Frequency on Netflix', fontsize=16, fontweight='bold')
plt.xlabel('Rating Types', fontsize=12)
plt.ylabel('Rating Frequency', fontsize=12)
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('2_rating_distribution.png', dpi=300, bbox_inches='tight')
print("[OK] Saved: 2_rating_distribution.png")
plt.close()

# Pie chart for top 8 ratings
plt.figure(figsize=(10, 8))
plt.pie(ratings['count'][:8], labels=ratings['rating'][:8], autopct='%1.1f%%',
        startangle=90, colors=sns.color_palette('Set3', 8))
plt.title('Top 8 Ratings on Netflix', fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig('3_rating_pie_chart.png', dpi=300, bbox_inches='tight')
print("[OK] Saved: 3_rating_pie_chart.png")
plt.close()

# 3.3 Top 10 Countries
print("\n[3.3] Top 10 Countries Analysis...")
# Exclude NaN values
country_counts = df['country'].value_counts().head(10).reset_index()
country_counts.columns = ['country', 'count']

plt.figure(figsize=(12, 6))
sns.barplot(data=country_counts, x='country', y='count', palette='coolwarm')
plt.title('Top 10 Countries with Most Content on Netflix', fontsize=16, fontweight='bold')
plt.xlabel('Country', fontsize=12)
plt.ylabel('Frequency', fontsize=12)
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('4_top_countries.png', dpi=300, bbox_inches='tight')
print("[OK] Saved: 4_top_countries.png")
plt.close()

# 3.4 Monthly Releases
print("\n[3.4] Monthly Releases Analysis...")
monthly_movie = df[df['type'] == 'Movie']['month_added'].value_counts().sort_index()
monthly_tv = df[df['type'] == 'TV Show']['month_added'].value_counts().sort_index()

plt.figure(figsize=(12, 6))
plt.plot(monthly_movie.index, monthly_movie.values, marker='o', label='Movies', linewidth=2)
plt.plot(monthly_tv.index, monthly_tv.values, marker='s', label='TV Shows', linewidth=2)
plt.xlabel('Months', fontsize=12)
plt.ylabel('Frequency of Releases', fontsize=12)
plt.xticks(range(1, 13), ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 
                          'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'])
plt.legend(fontsize=11)
plt.grid(True, alpha=0.3)
plt.title('Monthly Releases of Movies and TV Shows on Netflix', fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig('5_monthly_releases.png', dpi=300, bbox_inches='tight')
print("[OK] Saved: 5_monthly_releases.png")
plt.close()

# 3.5 Yearly Releases
print("\n[3.5] Yearly Releases Analysis...")
yearly_movie = df[df['type'] == 'Movie']['year_added'].value_counts().sort_index()
yearly_tv = df[df['type'] == 'TV Show']['year_added'].value_counts().sort_index()

plt.figure(figsize=(14, 6))
plt.plot(yearly_movie.index, yearly_movie.values, marker='o', label='Movies', 
         linewidth=2, markersize=8)
plt.plot(yearly_tv.index, yearly_tv.values, marker='s', label='TV Shows', 
         linewidth=2, markersize=8)
plt.xlabel('Years', fontsize=12)
plt.ylabel('Frequency of Releases', fontsize=12)
plt.legend(fontsize=11)
plt.grid(True, alpha=0.3)
plt.title('Yearly Releases of Movies and TV Shows on Netflix', fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig('6_yearly_releases.png', dpi=300, bbox_inches='tight')
print("[OK] Saved: 6_yearly_releases.png")
plt.close()

# 3.6 Top 10 Movie Genres
print("\n[3.6] Top 10 Movie Genres...")
movie_genres = df[df['type'] == 'Movie'].groupby('listed_in').size().sort_values(ascending=False).head(10)

plt.figure(figsize=(12, 6))
sns.barplot(x=movie_genres.values, y=movie_genres.index, palette='mako')
plt.title('Top 10 Popular Genres for Movies on Netflix', fontsize=16, fontweight='bold')
plt.xlabel('Movies Frequency', fontsize=12)
plt.ylabel('Genres', fontsize=12)
plt.tight_layout()
plt.savefig('7_top_movie_genres.png', dpi=300, bbox_inches='tight')
print("[OK] Saved: 7_top_movie_genres.png")
plt.close()

# 3.7 Top 10 TV Show Genres
print("\n[3.7] Top 10 TV Show Genres...")
tv_genres = df[df['type'] == 'TV Show'].groupby('listed_in').size().sort_values(ascending=False).head(10)

plt.figure(figsize=(12, 6))
sns.barplot(x=tv_genres.values, y=tv_genres.index, palette='rocket')
plt.title('Top 10 Popular Genres for TV Shows on Netflix', fontsize=16, fontweight='bold')
plt.xlabel('TV Shows Frequency', fontsize=12)
plt.ylabel('Genres', fontsize=12)
plt.tight_layout()
plt.savefig('8_top_tv_genres.png', dpi=300, bbox_inches='tight')
print("[OK] Saved: 8_top_tv_genres.png")
plt.close()

# 3.8 Top 15 Directors
print("\n[3.8] Top 15 Directors...")
# Exclude NaN values
directors = df['director'].value_counts().head(15).reset_index()
directors.columns = ['director', 'count']

plt.figure(figsize=(14, 8))
sns.barplot(data=directors, x='director', y='count', palette='Blues_d')
plt.title('Top 15 Directors with Most Titles on Netflix', fontsize=16, fontweight='bold')
plt.xlabel('Director', fontsize=12)
plt.ylabel('Number of Titles', fontsize=12)
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('9_top_directors.png', dpi=300, bbox_inches='tight')
print("[OK] Saved: 9_top_directors.png")
plt.close()

# 3.9 Word Cloud of Movie Titles
if HAS_WORDCLOUD:
    print("\n[3.9] Generating Word Cloud of Movie Titles...")
    movie_titles = df[df['type'] == 'Movie']['title'].dropna()
    if len(movie_titles) > 0:
        text = ' '.join(movie_titles)
        wordcloud = WordCloud(width=1200, height=600, background_color='black',
                             colormap='viridis', max_words=200).generate(text)
        
        plt.figure(figsize=(15, 8))
        plt.imshow(wordcloud, interpolation='bilinear')
        plt.axis('off')
        plt.title('Word Cloud of Movie Titles on Netflix', fontsize=16, fontweight='bold', 
                  pad=20, color='white')
        plt.tight_layout()
        plt.savefig('10_wordcloud_movies.png', dpi=300, bbox_inches='tight', facecolor='black')
        print("[OK] Saved: 10_wordcloud_movies.png")
        plt.close()
else:
    print("\n[3.9] Skipping Word Cloud (wordcloud library not available)")

# 3.10 Most Common Genres (All Content)
print("\n[3.10] Most Common Genres (All Content)...")
# Split genres and count
all_genres = []
for genre_list in df['genres_list'].dropna():
    all_genres.extend(genre_list)

genre_counts = pd.Series(all_genres).value_counts().head(15)

plt.figure(figsize=(12, 8))
sns.barplot(x=genre_counts.values, y=genre_counts.index, palette='Set3')
plt.title('Top 15 Most Common Genres on Netflix', fontsize=16, fontweight='bold')
plt.xlabel('Count', fontsize=12)
plt.ylabel('Genre', fontsize=12)
plt.tight_layout()
plt.savefig('11_most_common_genres.png', dpi=300, bbox_inches='tight')
print("[OK] Saved: 11_most_common_genres.png")
plt.close()

# 3.11 Release Year Distribution
print("\n[3.11] Release Year Distribution...")
plt.figure(figsize=(14, 6))
sns.histplot(data=df, x='release_year', bins=50, kde=True, color='skyblue')
plt.title('Distribution of Content Release Years on Netflix', fontsize=16, fontweight='bold')
plt.xlabel('Release Year', fontsize=12)
plt.ylabel('Frequency', fontsize=12)
plt.tight_layout()
plt.savefig('12_release_year_distribution.png', dpi=300, bbox_inches='tight')
print("[OK] Saved: 12_release_year_distribution.png")
plt.close()

# 3.12 Duration Analysis
print("\n[3.12] Duration Analysis...")
# Movies duration
movie_duration = df[(df['type'] == 'Movie') & (df['duration_numeric'].notna())]['duration_numeric']

plt.figure(figsize=(14, 6))
plt.hist(movie_duration, bins=50, color='coral', edgecolor='black', alpha=0.7)
plt.title('Distribution of Movie Durations (in minutes)', fontsize=16, fontweight='bold')
plt.xlabel('Duration (minutes)', fontsize=12)
plt.ylabel('Frequency', fontsize=12)
plt.tight_layout()
plt.savefig('13_movie_duration_distribution.png', dpi=300, bbox_inches='tight')
print("[OK] Saved: 13_movie_duration_distribution.png")
plt.close()

# ============================================================================
# STEP 4: SUMMARY STATISTICS
# ============================================================================
print("\n" + "="*80)
print("[STEP 4] SUMMARY STATISTICS")
print("="*80)

print("\nDataset Summary:")
print(f"Total entries: {len(df)}")
print(f"Movies: {len(df[df['type'] == 'Movie'])}")
print(f"TV Shows: {len(df[df['type'] == 'TV Show'])}")
print(f"Unique directors: {df['director'].nunique()}")
print(f"Unique countries: {df['country'].nunique()}")
print(f"Date range: {df['date_added'].min()} to {df['date_added'].max()}")
print(f"Release year range: {df['release_year'].min()} to {df['release_year'].max()}")

print("\n" + "="*80)
print("[OK] ALL TASKS COMPLETED SUCCESSFULLY!")
print("="*80)
print("\nFiles created:")
print("  - netflix_cleaned.csv (cleaned dataset)")
print("  - 13 visualization PNG files")
print("="*80)


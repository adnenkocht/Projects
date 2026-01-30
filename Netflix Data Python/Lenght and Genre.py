import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# Load data
netflix_df = pd.read_csv("netflix_data.csv")

# Filter for movies only
movies_df = netflix_df[netflix_df['type'] == 'Movie'].copy()

# Create duration categories
movies_df['length_category'] = pd.cut(movies_df['duration'], 
                                       bins=[0, 60, 90, 120, 300],
                                       labels=['Short\n(<60 min)', 'Medium\n(60-90 min)', 
                                              'Long\n(90-120 min)', 'Very Long\n(>120 min)'])

# Count by length and genre
by_length = movies_df['length_category'].value_counts().sort_index()
by_genre = movies_df['genre'].value_counts().head(10)  # Top 10 genres

# ==============================================================================
# 1. REVIEWS/MOVIES BY LENGTH
# ==============================================================================
fig, ax = plt.subplots(figsize=(10, 6))
bars1 = ax.bar(by_length.index, by_length.values, 
               color=['#FF6B6B', '#4ECDC4', '#95E1D3', '#FFA07A'], 
               edgecolor='black', linewidth=2, alpha=0.8)
plt.bar_label(bars1, fontsize=12, fontweight='bold')
plt.title('Number of Movies by Duration Length', fontsize=16, fontweight='bold')
plt.xlabel('Duration Category', fontsize=12)
plt.ylabel('Number of Movies', fontsize=12)
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.show()

# ==============================================================================
# 2. REVIEWS/MOVIES BY GENRE (Top 10)
# ==============================================================================
fig, ax = plt.subplots(figsize=(12, 6))
bars2 = ax.barh(by_genre.index, by_genre.values, 
                color='#E50914', edgecolor='black', linewidth=1.5, alpha=0.8)
plt.bar_label(bars2, fontsize=11, fontweight='bold', padding=3)
plt.title('Top 10 Movie Genres', fontsize=16, fontweight='bold')
plt.xlabel('Number of Movies', fontsize=12)
plt.grid(axis='x', alpha=0.3)
plt.tight_layout()
plt.show()

# ==============================================================================
# 3. GENRES AND LENGTHS AT THE SAME TIME (Grouped)
# ==============================================================================
# Get top 8 genres for clarity
top_genres = movies_df['genre'].value_counts().head(8).index
movies_filtered = movies_df[movies_df['genre'].isin(top_genres)]

# Create grouped data
grouped_data = movies_filtered.groupby(['genre', 'length_category']).size().unstack(fill_value=0)

# Plot grouped bar chart
fig, ax = plt.subplots(figsize=(14, 7))
x = np.arange(len(grouped_data.index))
width = 0.2
colors_length = ['#FF6B6B', '#4ECDC4', '#95E1D3', '#FFA07A']

for i, length_cat in enumerate(grouped_data.columns):
    offset = (i - 1.5) * width
    bars = ax.bar(x + offset, grouped_data[length_cat], width, 
                  label=length_cat, color=colors_length[i], 
                  edgecolor='black', alpha=0.8)

plt.xlabel('Genre', fontsize=12, fontweight='bold')
plt.ylabel('Number of Movies', fontsize=12, fontweight='bold')
plt.title('Movies by Genre and Duration Length', fontsize=16, fontweight='bold')
plt.xticks(x, grouped_data.index, rotation=45, ha='right')
plt.legend(title='Duration', fontsize=10, title_fontsize=11)
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.show()

# ==============================================================================
# SUMMARY STATISTICS
# ==============================================================================
print("\n" + "="*60)
print("NETFLIX MOVIES ANALYSIS - REVIEWS BY LENGTH AND GENRE")
print("="*60)
print(f"\nTotal Movies: {len(movies_df)}")
print(f"\nMovies by Length:")
print(by_length)
print(f"\nTop 5 Genres:")
print(by_genre.head(5))
print(f"\nAverage Movie Duration: {movies_df['duration'].mean():.1f} minutes")
print(f"Median Movie Duration: {movies_df['duration'].median():.1f} minutes")
print("="*60)

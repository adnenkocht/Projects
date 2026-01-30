import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
netflix_df = pd.read_csv("netflix_data.csv")
short_movies = netflix_df[
    (netflix_df["type"] == "Movie") &
    (netflix_df["duration"] < 60)
]
print(f"Number of short movies in the dataset: {len(short_movies)}")

# Create visualization
all_movies = netflix_df[netflix_df["type"] == "Movie"]
long_movies = all_movies[all_movies["duration"] >= 60]

categories = ['Short Movies\n(<60 min)', 'Long Movies\n(≥60 min)']
counts = [len(short_movies), len(long_movies)]
colors = ['#FF6B6B', '#4ECDC4']

plt.figure(figsize=(10, 6))
bars = plt.bar(categories, counts, color=colors, edgecolor='black', linewidth=2, alpha=0.8)
plt.bar_label(bars, fontsize=14, fontweight='bold')

plt.title('Netflix Movies: Short vs Long', fontsize=16, fontweight='bold')
plt.ylabel('Number of Movies', fontsize=12)
plt.ylim(0, max(counts) * 1.15)
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.show()
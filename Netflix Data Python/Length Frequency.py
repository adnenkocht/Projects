import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
netflix_df = pd.read_csv("netflix_data.csv")

movies_90s = netflix_df[
    (netflix_df["type"] == "Movie") &
    (netflix_df["release_year"] >= 1990) &
    (netflix_df["release_year"] <= 1999)
]
duration = round(movies_90s["duration"].mean())
print(f"Average duration of movies released in the 1990s: {duration} minutes")

# Create a prettier histogram
plt.figure(figsize=(12, 6))
plt.hist(movies_90s["duration"], bins=30, color='#E50914', edgecolor='black', alpha=0.7)
plt.axvline(duration, color='gold', linestyle='--', linewidth=2, label=f'Average: {duration} min')
plt.title('Distribution of Movie Durations in the 1990s', fontsize=16, fontweight='bold')
plt.xlabel('Duration (minutes)', fontsize=12)
plt.ylabel('Number of Movies', fontsize=12)
plt.legend(fontsize=11)
plt.grid(axis='both', alpha=0.3)
plt.tight_layout()
plt.show()
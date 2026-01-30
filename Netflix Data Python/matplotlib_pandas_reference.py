"""
MATPLOTLIB & PANDAS REFERENCE GUIDE
Functions used in your visualizations and similar ones at the same level
"""

import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
data=pd.read_csv("netflix_data.csv")
# ==============================================================================
# FIGURE & AXES SETUP
# ==============================================================================

plt.figure(figsize=(10, 6))              # Create new figure (width, height in inches)
plt.subplots(2, 2, figsize=(12, 8))     # Create multiple subplots at once
plt.xlim(0, 100)                        # Set x-axis limits
plt.ylim(0, 100)                        # Set y-axis limits

# ==============================================================================
# PLOT TYPES (SIMILAR LEVEL TO bar() AND hist())
# ==============================================================================

# Line plots
plt.plot([1, 2, 3], [1, 4, 9], color='blue', linewidth=2, label='Line')
plt.scatter([1, 2, 3], [1, 4, 9], s=100, color='red', alpha=0.6)  # Scatter plot

# Bar & Histogram (you used these)
plt.bar(['A', 'B', 'C'], [10, 24, 36])  # Bar chart
plt.barh(['A', 'B', 'C'], [10, 24, 36]) # Horizontal bar chart
plt.hist(data, bins=30, color='skyblue', edgecolor='black')  # Histogram

# Pie chart
plt.pie([30, 25, 45], labels=['A', 'B', 'C'], autopct='%1.1f%%')

# Box plot
plt.boxplot(data)

# Area plot
plt.fill_between([1, 2, 3], [1, 4, 9], alpha=0.3)

# ==============================================================================
# LINES & REFERENCES (you used axvline)
# ==============================================================================

plt.axvline(x=5, color='red', linestyle='--', linewidth=2)      # Vertical line
plt.axhline(y=5, color='blue', linestyle='--', linewidth=2)     # Horizontal line
plt.axhspan(ymin=5, ymax=10, alpha=0.2, color='green')          # Horizontal span
plt.axvspan(xmin=5, xmax=10, alpha=0.2, color='yellow')         # Vertical span

# ==============================================================================
# LABELS & TEXT (you used title, xlabel, ylabel)
# ==============================================================================

plt.title('Title', fontsize=16, fontweight='bold')               # Main title
plt.xlabel('X Axis', fontsize=12)                                # X-axis label
plt.ylabel('Y Axis', fontsize=12)                                # Y-axis label
plt.suptitle('Super Title', fontsize=18)                         # Overall title (for subplots)
plt.text(x=5, y=10, s='Text here', fontsize=12)                 # Add text at coordinates
plt.annotate('Point', xy=(5, 10), xytext=(6, 11),               # Annotate with arrow
             arrowprops=dict(arrowstyle='->', color='red'))

# ==============================================================================
# LEGEND & BAR LABELS (you used legend and bar_label)
# ==============================================================================

plt.legend(fontsize=11, loc='upper left')       # Legend (you used this)
bars = plt.bar(['A', 'B'], [10, 20])
plt.bar_label(bars, fontsize=12, fontweight='bold')  # Labels on bars (you used this)

# ==============================================================================
# STYLING & FORMATTING
# ==============================================================================

plt.grid(axis='y', alpha=0.3)               # Grid lines (you used this)
plt.grid(axis='both', alpha=0.3)            # Both axes
plt.grid(True, linestyle='--', linewidth=0.5)

plt.style.use('seaborn-v0_8-darkgrid')      # Apply style theme
plt.tight_layout()                          # Auto-adjust spacing (you used this)

# Color options
colors = ['#E50914', '#4ECDC4', '#FF6B6B']  # Hex colors (you used these)
colors = plt.cm.viridis(np.linspace(0, 1, 10))  # Color map

# ==============================================================================
# DISPLAY & SAVE
# ==============================================================================

plt.show()                                  # Display plot (you used this)
plt.savefig('plot.png', dpi=300, bbox_inches='tight')  # Save to file
plt.clf()                                   # Clear current figure
plt.close()                                 # Close figure window

# ==============================================================================
# PANDAS DATA OPERATIONS (used for filtering)
# ==============================================================================

# Reading data
df = pd.read_csv('netflix_data.csv')        # Read CSV (you used this)
df = pd.read_excel('file.xlsx')
df = pd.read_json('file.json')

# Filtering (you used this pattern)
filtered = df[(df['type'] == 'Movie') & (df['duration'] < 60)]
filtered = df[df['duration'] > 100]
filtered = df[df['year'].isin([2020, 2021, 2022])]

# Column operations
mean_val = df['column'].mean()               # Mean (you used this)
median_val = df['column'].median()           # Median
sum_val = df['column'].sum()                 # Sum
count_val = len(df)                          # Count rows (you used this)
mode_val = df['column'].mode()[0]            # Most frequent value
std_val = df['column'].std()                 # Standard deviation
min_val = df['column'].min()                 # Minimum
max_val = df['column'].max()                 # Maximum

# Grouping & aggregation
grouped = df.groupby('type')['duration'].mean()
grouped = df.groupby(['type', 'year']).size()
pivot = df.pivot_table(values='duration', index='type', aggfunc='mean')

# Sorting
sorted_df = df.sort_values('duration', ascending=False)

# ==============================================================================
# COMMON PARAMETERS YOU'LL REUSE
# ==============================================================================

"""
COLOR:
- Named: 'red', 'blue', 'green', 'skyblue', 'gold', 'black'
- Hex: '#E50914', '#4ECDC4', '#FF6B6B'
- RGB: (1.0, 0.5, 0.2)

TRANSPARENCY (alpha):
- 0.0 = fully transparent
- 0.5 = 50% transparent
- 1.0 = fully opaque

LINESTYLE:
- '-' = solid
- '--' = dashed (you used this)
- ':' = dotted
- '-.' = dash-dot

FONTWEIGHT:
- 'normal'
- 'bold' (you used this)
- 'heavy'

FONT SIZE:
- Small plots: 10-12
- Medium plots: 12-14
- Large titles: 16+

LOCATION (loc):
- 'upper left', 'upper right', 'lower left', 'lower right'
- 'center', 'best'

AXIS:
- 'x', 'y', 'both'
"""

# ==============================================================================
# QUICK TEMPLATE FOR YOUR NEXT VISUALIZATION
# ==============================================================================

"""
# TEMPLATE:
import matplotlib.pyplot as plt
import pandas as pd

# Load data
df = pd.read_csv('data.csv')

# Filter/process data
filtered_data = df[df['condition'] == True]

# Create figure
plt.figure(figsize=(12, 6))

# Plot
plt.bar(filtered_data['category'], filtered_data['value'], 
        color='#E50914', edgecolor='black', alpha=0.7)

# Add labels and styling
plt.title('Title Here', fontsize=16, fontweight='bold')
plt.xlabel('X Label', fontsize=12)
plt.ylabel('Y Label', fontsize=12)
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()

# Display
plt.show()
"""

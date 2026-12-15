"""Generate Matplotlib graphs for Lab 9 README visualization."""

import numpy as np
import matplotlib.pyplot as plt
import os

# Absolute path for figures directory
figures_dir = r"C:\Users\javai\Desktop\lab9\outputs\figures"
os.makedirs(figures_dir, exist_ok=True)

# Generate Dataset 1: Simple distribution
data1 = [10, 20, 30, 40, 50]
plt.figure(figsize=(8, 4))
plt.hist(data1, bins=5, edgecolor='black', alpha=0.7, color='skyblue')
plt.title('Dataset 1: Simple Numerical Dataset [10, 20, 30, 40, 50]')
plt.xlabel('Value')
plt.ylabel('Frequency')
plt.tight_layout()
plt.savefig(os.path.join(figures_dir, 'dataset1_distribution.png'), dpi=150)
plt.close()

# Generate Dataset 2: With repeated values
data2 = [5, 10, 10, 15, 20, 20, 20, 30]
plt.figure(figsize=(8, 4))
plt.hist(data2, bins=6, edgecolor='black', alpha=0.7, color='lightgreen')
plt.title('Dataset 2: Repeated Values [5, 10, 10, 15, 20, 20, 20, 30]')
plt.xlabel('Value')
plt.ylabel('Frequency')
plt.tight_layout()
plt.savefig(os.path.join(figures_dir, 'dataset2_distribution.png'), dpi=150)
plt.close()

# Generate Dataset 3: Negative and positive values
data3 = [-10, -5, 0, 5, 10, 15, 20]
plt.figure(figsize=(8, 4))
plt.hist(data3, bins=7, edgecolor='black', alpha=0.7, color='orange')
plt.title('Dataset 3: Negative and Positive Values [-10, -5, 0, 5, 10, 15, 20]')
plt.xlabel('Value')
plt.ylabel('Frequency')
plt.tight_layout()
plt.savefig(os.path.join(figures_dir, 'dataset3_distribution.png'), dpi=150)
plt.close()

# Generate comparison box plot data
# Build custom box plot using quartiles
data_sets = [
    [10, 20, 30, 40, 50],
    [5, 10, 10, 15, 20, 20, 20, 30],
    [-10, -5, 0, 5, 10, 15, 20],
]
plt.figure(figsize=(10, 6))
positions = [1, 2, 3]
for i, ds in enumerate(data_sets):
    ds_sorted = sorted(ds)
    n = len(ds_sorted)
    q1 = np.percentile(ds_sorted, 25)
    median = np.median(ds_sorted)
    q3 = np.percentile(ds_sorted, 75)
    iqr = q3 - q1
    lower_whisker = min(ds_sorted)
    upper_whisker = max(ds_sorted)
    plt.scatter([positions[i]] * len(ds_sorted), ds_sorted, alpha=0.6, color=['skyblue', 'lightgreen', 'orange'][i])
    plt.plot([positions[i], positions[i]], [lower_whisker, q1], 'k-', linewidth=1.5)
    plt.plot([positions[i], positions[i]], [q3, upper_whisker], 'k-', linewidth=1.5)
    plt.plot([positions[i] - 0.2, positions[i] + 0.2], [median, median], 'k-', linewidth=2)
plt.title('Comparison of Datasets: Box Plot')
plt.ylabel('Value')
plt.xticks(positions, ['Simple', 'Repeated', 'Neg/Pos'])
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig(os.path.join(figures_dir, 'dataset_comparison_boxplot.png'), dpi=150)
plt.close()

# Generate mean vs median comparison
data_sets_names = ['Simple', 'Repeated', 'Neg/Pos']
means = [np.mean([10, 20, 30, 40, 50]), np.mean([5, 10, 10, 15, 20, 20, 20, 30]), np.mean([-10, -5, 0, 5, 10, 15, 20])]
medians = [np.median([10, 20, 30, 40, 50]), np.median([5, 10, 10, 15, 20, 20, 20, 30]), np.median([-10, -5, 0, 5, 10, 15, 20])]

plt.figure(figsize=(8, 5))
x_pos = [1, 2, 3]
plt.bar(x_pos, means, alpha=0.7, color='skyblue', label='Mean')
plt.bar([p + 0.35 for p in x_pos], medians, alpha=0.7, color='orange', label='Median')
plt.xlabel('Dataset')
plt.ylabel('Value')
plt.title('Mean vs Median Comparison')
plt.xticks([1, 2, 3], data_sets_names)
plt.legend()
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig(os.path.join(figures_dir, 'mean_median_comparison.png'), dpi=150)
plt.close()

# Generate standard deviation visualization
data1 = [10, 20, 30, 40, 50]
pop_std1 = np.std(data1, ddof=0)
sample_std1 = np.std(data1, ddof=1)

plt.figure(figsize=(6, 4))
plt.bar(['Population', 'Sample'], [pop_std1, sample_std1], alpha=0.7, color=['lightblue', 'lightgreen'])
plt.title('Std Dev: Population vs Sample')
plt.ylabel('Standard Deviation')
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig(os.path.join(figures_dir, 'population_vs_sample_std.png'), dpi=150)
plt.close()

# Generate multimodal dataset visualization
data4 = [1, 1, 2, 2, 3, 3, 4]
plt.figure(figsize=(8, 4))
plt.hist(data4, bins=range(1, 6), edgecolor='black', alpha=0.7, color='purple')
plt.title('Dataset with Multiple Modes [1, 1, 2, 2, 3, 3, 4]')
plt.xlabel('Value')
plt.ylabel('Frequency')
plt.tight_layout()
plt.savefig(os.path.join(figures_dir, 'multimodal_distribution.png'), dpi=150)
plt.close()

print('All graphs generated successfully in', figures_dir)
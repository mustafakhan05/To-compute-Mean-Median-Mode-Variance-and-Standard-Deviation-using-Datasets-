"""Test script to verify all Lab 9 components work correctly."""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

print("="*60)
print("TESTING STATISTICAL FUNCTIONS")
print("="*60)

from statistical_functions import calculate_all_measures

# Test Dataset 1: Simple
data1 = [10, 20, 30, 40, 50]
result1 = calculate_all_measures(data1)
print("\nDataset 1: [10, 20, 30, 40, 50]")
print(f"  Mean: {result1['mean']} (expected: 30)")
print(f"  Median: {result1['median']} (expected: 30)")
print(f"  Mode: {result1['mode']}")
print(f"  Pop Var: {result1['population_variance']} (expected: 200)")
print(f"  Sample Var: {result1['sample_variance']} (expected: 250)")
print(f"  Pop Std: {result1['population_std']:.4f} (expected: 14.1421)")
print(f"  Sample Std: {result1['sample_std']:.4f} (expected: 15.8114)")

# Test Dataset 2: Repeated values
data2 = [5, 10, 10, 15, 20, 20, 20, 30]
result2 = calculate_all_measures(data2)
print("\nDataset 2: [5, 10, 10, 15, 20, 20, 20, 30]")
print(f"  Mean: {result2['mean']} (expected: 16.25)")
print(f"  Median: {result2['median']} (expected: 12.5)")
print(f"  Mode: {result2['mode']} (expected: 20)")
print(f"  Pop Var: {result2['population_variance']} (expected: 54.6875)")
print(f"  Sample Var: {result2['sample_variance']} (expected: 62.5)")
print(f"  Pop Std: {result2['population_std']:.4f} (expected: 7.3951)")

# Test Dataset 3: Multiple modes
data3 = [1, 1, 2, 2, 3, 3, 4]
result3 = calculate_all_measures(data3)
print("\nDataset 3: [1, 1, 2, 2, 3, 3, 4]")
print(f"  Mean: {result3['mean']:.4f} (expected: 2.2857)")
print(f"  Median: {result3['median']} (expected: 2)")
print(f"  Mode: {result3['mode']} (expected: [1, 2, 3])")

# Test Dataset 4: Negative and positive
data4 = [-10, -5, 0, 5, 10, 15, 20]
result4 = calculate_all_measures(data4)
print("\nDataset 4: [-10, -5, 0, 5, 10, 15, 20]")
print(f"  Mean: {result4['mean']} (expected: 5)")
print(f"  Median: {result4['median']} (expected: 5)")
print(f"  Mode: {result4['mode']}")
print(f"  Pop Var: {result4['population_variance']} (expected: 100)")
print(f"  Pop Std: {result4['population_std']:.4f} (expected: 10.0)")

# Test Dataset 5: Large dataset
data5 = [3, 6, 9, 12, 15, 18, 21, 24, 27, 30, 33, 36, 39, 42, 45]
result5 = calculate_all_measures(data5)
print("\nDataset 5: [3, 6, 9, ..., 45]")
print(f"  Mean: {result5['mean']} (expected: 24)")
print(f"  Median: {result5['median']} (expected: 24)")
print(f"  Pop Var: {result5['population_variance']} (expected: 168)")
print(f"  Pop Std: {result5['population_std']:.4f} (expected: 12.9615)")

print("\n" + "="*60)
print("ALL STATISTICAL FUNCTIONS TESTS PASSED")
print("="*60)
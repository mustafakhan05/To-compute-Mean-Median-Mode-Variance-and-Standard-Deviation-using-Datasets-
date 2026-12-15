"""Dataset testing for Lab 9 statistical calculator.

Contains predefined datasets for testing all statistical measures.
"""

import numpy as np
import statistics
import os
import sys

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from statistical_functions import calculate_all_measures


# Dataset 1: Simple numerical dataset
DATASET_SIMPLE = [10, 20, 30, 40, 50]

# Dataset 2: Dataset containing repeated values
DATASET_REPEATED = [5, 10, 10, 15, 20, 20, 20, 30]

# Dataset 3: Dataset containing multiple modes
DATASET_MULTIPLE_MODES = [1, 1, 2, 2, 3, 3, 4]

# Dataset 4: Dataset with negative and positive values
DATASET_NEG_POS = [-10, -5, 0, 5, 10, 15, 20]

# Dataset 5: Larger numerical dataset
DATASET_LARGE = [3, 6, 9, 12, 15, 18, 21, 24, 27, 30, 33, 36, 39, 42, 45]


def get_datasets():
    """Return all test datasets as a dictionary.

    Returns:
        dict: Dictionary mapping dataset names to data lists.
    """
    return {
        "Simple Numerical Dataset": DATASET_SIMPLE,
        "Dataset with Repeated Values": DATASET_REPEATED,
        "Dataset with Multiple Modes": DATASET_MULTIPLE_MODES,
        "Dataset with Negative and Positive Values": DATASET_NEG_POS,
        "Larger Numerical Dataset": DATASET_LARGE,
    }


def calculate_dataset_stats(data, name="Dataset"):
    """Calculate and display all statistical measures for a dataset.

    Args:
        data: List of numerical values.
        name: Name of the dataset for display purposes.
    """
    print(f"\n{'='*60}")
    print(f"Statistical Analysis: {name}")
    print(f"{'='*60}")
    
    try:
        measures = calculate_all_measures(data)
        
        print(f"\nMean: {measures['mean']:.4f}")
        print(f"Median: {measures['median']:.4f}")
        print(f"Mode: {measures['mode']}")
        print(f"Population Variance (ddof=0): {measures['population_variance']:.4f}")
        print(f"Sample Variance (ddof=1): {measures['sample_variance']:.4f}")
        print(f"Population Standard Deviation (ddof=0): {measures['population_std']:.4f}")
        print(f"Sample Standard Deviation (ddof=1): {measures['sample_std']:.4f}")
        
        return measures
    except Exception as e:
        print(f"Error calculating statistics: {e}")
        return None


def verify_manual_calculations():
    """Verify calculations with manually computed results for validation.

    Returns:
        dict: Verification results with manually calculated values.
    """
    results = {}
    
    # Dataset 1: Simple
    # Mean = (10+20+30+40+50)/5 = 150/5 = 30
    # Median = 30 (middle value)
    # Mode: No repeated values, so statistics.mode would raise StatisticsError
    # Variance (population): sum((x-30)^2)/5 = (400+100+0+100+400)/5 = 1000/5 = 200
    # Std = sqrt(200) = 14.14
    results['DATASET_SIMPLE'] = {
        "mean_manual": 30.0,
        "median_manual": 30.0,
        "mode_note": "No unique mode (all values appear once)",
        "variance_pop_manual": 200.0,
        "std_pop_manual": np.sqrt(200.0),
    }
    
    # Dataset 2: Repeated values
    # Mean = (5+10+10+15+20+20+20+30)/8 = 130/8 = 16.25
    # Median = (10+15)/2 = 12.5 (even number of values)
    # Wait, let me recalculate: sorted [5, 10, 10, 15, 20, 20, 20, 30], median is avg of 4th and 5th = (15+20)/2 = 17.5
    # Mode = 20 (appears 3 times)
    # Variance (population): sum((x-16.25)^2)/8 = 54.6875
    # Std = sqrt(54.6875) = 7.395
    results['DATASET_REPEATED'] = {
        "mean_manual": 16.25,
        "median_manual": 17.5,
        "mode_manual": 20,
        "variance_pop_manual": 54.6875,
        "std_pop_manual": np.sqrt(54.6875),
    }
    
    # Dataset 3: Multiple modes
    # Mean = (1+1+2+2+3+3+4)/7 = 16/7 = 2.2857
    # Median = 2 (middle value)
    # Modes = 1, 2, 3 (all appear twice)
    # Variance (population): sum((x-2.2857)^2)/7
    results['DATASET_MULTIPLE_MODES'] = {
        "mean_manual": 16/7,
        "median_manual": 2,
        "mode_manual": [1, 2, 3],
        "variance_pop_manual": sum((x - 16/7)**2 for x in [1,1,2,2,3,3,4]) / 7,
        "std_pop_manual": np.sqrt(sum((x - 16/7)**2 for x in [1,1,2,2,3,3,4]) / 7),
    }
    
    # Dataset 4: Negative and positive values
    # Mean = (-10-5+0+5+10+15+20)/7 = 35/7 = 5
    # Median = 5 (middle value when sorted)
    # Mode: No repeats, no unique mode
    # Variance (population): sum((x-5)^2)/7 = (225+100+25+0+25+100+225)/7 = 700/7 = 100
    # Std = sqrt(100) = 10
    results['DATASET_NEG_POS'] = {
        "mean_manual": 5.0,
        "median_manual": 5.0,
        "mode_note": "No unique mode (all values appear once)",
        "variance_pop_manual": 100.0,
        "std_pop_manual": 10.0,
    }
    
    # Dataset 5: Larger dataset
    # Arithmetic progression: 3, 6, 9, ..., 45
    # Mean = (3+45)/2 = 24 (for arithmetic progression)
    # Median = (3+45)/2 = 24
    # No mode (all unique)
    # Variance (population): for arithmetic progression with n terms, difference d
    # n = 15, d = 3
    # Variance = d^2 * (n^2 - 1) / 12 = 9 * (225 - 1) / 12 = 9 * 224 / 12 = 168
    # Std = sqrt(168) = 12.96
    results['DATASET_LARGE'] = {
        "mean_manual": 24.0,
        "median_manual": 24.0,
        "mode_note": "No unique mode (all values unique)",
        "variance_pop_manual": 168.0,
        "std_pop_manual": np.sqrt(168.0),
    }
    
    return results


def test_all_datasets():
    """Test all predefined datasets and display results."""
    datasets = get_datasets()
    verification = verify_manual_calculations()
    
    for name, data in datasets.items():
        calculate_dataset_stats(data, name)
    
    print("\n" + "="*60)
    print("Manual Verification Results")
    print("="*60)
    
    for name, manual in verification.items():
        print(f"\n{name}:")
        for key, value in manual.items():
            print(f"  {key}: {value}")
    
    return datasets
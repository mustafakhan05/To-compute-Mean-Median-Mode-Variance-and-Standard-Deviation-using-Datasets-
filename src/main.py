"""Main program for Lab 9: Statistical Measures Calculator.

Allows users to enter their own numerical dataset and calculates
mean, median, mode, variance, and standard deviation.
"""

import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np

from statistical_functions import calculate_all_measures
from input_validation import get_dataset_from_user


def display_results(measures):
    """Display the calculated statistical measures in a formatted way.

    Args:
        measures: Dictionary of statistical measures from calculate_all_measures.
    """
    print("\n" + "="*60)
    print("STATISTICAL MEASURES RESULTS")
    print("="*60)
    
    print(f"\nMean (Average):       {measures['mean']:.4f}")
    print(f"Median:               {measures['median']:.4f}")
    print(f"Mode:                 {measures['mode']}")
    print(f"\nVariance:")
    print(f"  Population (ddof=0): {measures['population_variance']:.4f}")
    print(f"  Sample (ddof=1):     {measures['sample_variance']:.4f}")
    print(f"\nStandard Deviation:")
    print(f"  Population (ddof=0): {measures['population_std']:.4f}")
    print(f"  Sample (ddof=1):     {measures['sample_std']:.4f}")
    
    print("\n" + "="*60)
    print("INTERPRETATION")
    print("="*60)
    
    # Interpretation
    print(f"The mean is {measures['mean']:.2f}, which represents the average value")
    print(f"of the dataset.")
    print(f"The median is {measures['median']:.2f}, which is the middle value")
    print(f"when the data is ordered.")
    
    mode_str = str(measures['mode'])
    if isinstance(measures['mode'], list):
        print(f"The dataset has multiple modes: {mode_str} (each appears frequently)")
    else:
        print(f"The mode is {mode_str}, which is the most frequently occurring value.")
    
    print(f"The population variance (ddof=0) is {measures['population_variance']:.2f},")
    print(f"which measures the spread of the entire population.")
    print(f"The sample variance (ddof=1) is {measures['sample_variance']:.2f},")
    print(f"which estimates the variance from a sample of the population.")
    
    print(f"The population standard deviation (ddof=0) is {measures['population_std']:.2f},")
    print(f"showing the average distance of data points from the mean.")
    print(f"The sample standard deviation (ddof=1) is {measures['sample_std']:.2f}.")


def main():
    """Main function to run the statistical calculator."""
    print("="*60)
    print("STATISTICAL MEASURES CALCULATOR - Lab 9")
    print("="*60)
    print("Compute mean, median, mode, variance, and standard deviation.")
    print("="*60)
    
    # Get dataset from user
    try:
        success, data, error = get_dataset_from_user()
    except EOFError:
        print("\nNo input provided. Using default test dataset...")
        success, data, error = False, [], "No input provided"
    
    if not success:
        print(f"\nError: {error}")
        print("Using default test dataset instead...")
        data = [10, 20, 30, 40, 50]
    
    # Calculate all measures
    try:
        measures = calculate_all_measures(data)
        
        # Display results
        display_results(measures)
        
        # Show dataset info
        print(f"\nDataset: {data}")
        print(f"Dataset size: {len(data)}")
        
    except ValueError as e:
        print(f"\nError calculating statistics: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
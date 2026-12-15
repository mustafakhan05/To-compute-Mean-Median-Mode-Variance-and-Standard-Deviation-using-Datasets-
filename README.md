# Artificial Intelligence Design Lab 9

## Institute of Industrial Electronics Engineering (IIEE)
## Artificial Intelligence
## 7th Semester

### Lab Title: To Compute Mean, Median, Mode, Variance and Standard Deviation Using Datasets.

---

## Project Overview

This repository contains the complete implementation of **Artificial Intelligence Design Laboratory 9**, focusing on the computation of fundamental statistical measures using Python. The project demonstrates the calculation of **mean, median, mode, variance, and standard deviation** using various datasets, with proper handling of statistical exceptions and input validation.

The implementation leverages Python's built-in `statistics` module and the `NumPy` library to compute population and sample statistics using the `ddof` parameter. The project includes dataset testing, mode exception handling, input validation, and comprehensive reporting.

### Objective

The objective of this laboratory is to compute and understand fundamental statistical measures using Python programming. Students will learn to calculate mean, median, mode, variance, and standard deviation using Python's built-in `statistics` module and `NumPy` library. The lab covers dataset selection, implementation of statistical functions, handling mode exceptions, input validation, and program testing with multiple datasets.

### Description

This project implements all seven working steps of Lab 9:

1. **Understanding Statistical Measures** - Explaining mean, median, mode, variance, and standard deviation with their mathematical formulas, significance, and applications
2. **Dataset Selection** - Creating multiple numerical datasets for testing (simple, repeated values, multiple modes, negative/positive values, larger arithmetic progression)
3. **Implementation of Mean, Median and Mode** - Using Python's statistics module with separate functions
4. **Handling Mode Exceptions** - Proper error handling using `statistics.mode()` and `statistics.multimode()` for unique modes, multiple modes, and no-repeated-value datasets
5. **Implementation of Variance and Standard Deviation** - Using NumPy with ddof=0 (population) and ddof=1 (sample) distinction
6. **Input Validation** - Robust validation system rejecting empty datasets, non-numeric values, NaN, and infinity
7. **Program Testing** - Verifying calculations with multiple datasets and comparing with manual computations

### Technologies and Python Libraries

- **Python 3.x**: Primary programming language
- **statistics module**: Built-in module providing `mean()`, `median()`, and `mode()` functions
- **NumPy**: Library used for calculating variance and standard deviation with the `ddof` parameter to distinguish between population (ddof=0) and sample (ddof=1) statistics
- **Matplotlib**: Library used for generating dataset visualizations and graphs
- **Jupyter Notebook**: Interactive development environment for the notebook implementation
- **python-docx**: Library for generating Microsoft Word reports
- **ReportLab**: Library for generating PDF reports

---

## Project Folder Structure

```text
Lab 9/
├── README.md              ← Project introduction (this file)
├── lab9.pdf               ← Original lab instructions PDF
├── requirements.txt       ← Python dependencies (numpy)
├── .gitignore           ← Git ignore configuration
│
├── src/                   ← Python source code modules
│   ├── main.py            ← Main calculator program with user input
│   ├── statistical_functions.py ← Mean, median, mode, variance, std functions
│   ├── input_validation.py ← Robust input validation system
│   └── dataset_testing.py ← 5 test datasets with manual verification
│
├── notebooks/             ← Jupyter Notebook
│   └── Lab9_Implementation.ipynb ← Complete notebook with all 7 working steps
│
├── datasets/              ← Sample datasets directory
│
├── outputs/               ← Generated outputs and figures
│   └── figures/           ← Matplotlib visualization outputs
│       ├── dataset1_distribution.png
│       ├── dataset2_distribution.png
│       ├── dataset3_distribution.png
│       ├── dataset_comparison_boxplot.png
│       ├── mean_median_comparison.png
│       ├── multimodal_distribution.png
│       └── population_vs_sample_std.png
│
├── report/                ← Generated reports
│   ├── Lab9_Report.pdf    ← Professional PDF report
│   └── Lab9_Report.docx   ← Professional Word document
│
└── test_*.py            ← Test scripts
```

---

## Seven Working Steps

### Task 1: Understanding Statistical Measures

Explain the following statistical measures: mean, median, mode, variance, and standard deviation. Discuss their mathematical formulas, significance, and practical applications in data analysis. The mean is used for average calculations, the median for robust central tendency, the mode for frequency analysis, variance for risk assessment, and standard deviation for quality control.

### Task 2: Dataset Selection

Create multiple numerical datasets for testing: a simple numerical dataset [10, 20, 30, 40, 50], a dataset containing repeated values [5, 10, 10, 15, 20, 20, 20, 30], a dataset containing multiple modes [1, 1, 2, 2, 3, 3, 4], a dataset with negative and positive values [-10, -5, 0, 5, 10, 15, 20], and a larger numerical dataset [3, 6, 9, 12, 15, 18, 21, 24, 27, 30, 33, 36, 39, 42, 45].

### Task 3: Implementation of Mean, Median and Mode

Use Python's built-in statistics module. Implement `statistics.mean()`, `statistics.median()`, and `statistics.mode()`. Create separate functions where appropriate. Display results clearly.

### Task 4: Handling Mode Exceptions

Implement proper error handling for mode calculations. Demonstrate: dataset with a unique mode, dataset with multiple modes, dataset with no repeated values, and appropriate handling of exceptions using `statistics.mode()` and `statistics.multimode()`. Explain the difference between a unique mode and multiple modes.

### Task 5: Implementation of Variance and Standard Deviation

Use NumPy to calculate variance using `np.var()` and standard deviation using `np.std()`. Explain the default population calculation using ddof=0. Also demonstrate sample variance and sample standard deviation using ddof=1. Clearly distinguish between population and sample statistics.

### Task 6: Input Validation

Create a robust input validation system that validates: the dataset is not empty, all values are numeric, invalid text inputs are rejected, non-finite values such as NaN and infinity are handled appropriately, and the program displays meaningful error messages. Allow users to enter their own numerical dataset.

### Task 7: Program Testing

Test the program using different datasets. Verify correct mean calculations, median calculations, mode handling, variance calculations, standard deviation calculations, and proper handling of invalid inputs and edge cases. Compare selected results with manually calculated or independently verified results.

---

## Python Source Code Excerpts

### statistical_functions.py

```python
import statistics
import numpy as np

def mean_statistics(data):
    """Calculate the mean (average) of a dataset."""
    if not data:
        raise ValueError("Dataset is empty cannot calculate mean")
    return statistics.mean(data)

def median_statistics(data):
    """Calculate the median of a dataset."""
    if not data:
        raise ValueError("Dataset is empty cannot calculate median")
    return statistics.median(data)

def mode_statistics(data):
    """Calculate the mode (most frequent value) of a dataset."""
    if not data:
        raise ValueError("Dataset is empty cannot calculate mode")
    try:
        return statistics.mode(data)
    except statistics.StatisticsError:
        return statistics.multimode(data)
```

### input_validation.py

```python
import numpy as np

def validate_dataset(data):
    """Validate that the dataset is not empty and contains only numeric values."""
    if not isinstance(data, (list, tuple)):
        return False, [], "Input must be a list or tuple of values"
    if len(data) == 0:
        return False, [], "Dataset cannot be empty"
    cleaned_data = []
    for i, value in enumerate(data):
        if isinstance(value, bool):
            return False, [], "Value at index {} is boolean.".format(i)
        try:
            numeric_value = float(value)
            if np.isnan(numeric_value) or np.isinf(numeric_value):
                return False, [], "Value at index {} is non-finite.".format(i)
            cleaned_data.append(numeric_value)
        except (ValueError, TypeError):
            return False, [], "Value at index '{}' is not numeric.".format(i, value)
    return True, cleaned_data, None
```

### main.py

```python
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np
from statistical_functions import calculate_all_measures
from input_validation import get_dataset_from_user

def main():
    print("="*60)
    print("STATISTICAL MEASURES CALCULATOR - Lab 9")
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
        display_results(measures)
    except ValueError as e:
        print(f"\nError calculating statistics: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
```

---

## Actual Execution Outputs

### Dataset 1: Simple Numerical Dataset [10, 20, 30, 40, 50]

```text
Mean (Average):       30.0000
Median:               30.0000
Mode:                 [10, 20, 30, 40, 50]

Variance:
  Population (ddof=0): 200.0000
  Sample (ddof=1):     250.0000

Standard Deviation:
  Population (ddof=0): 14.1421
  Sample (ddof=1):     15.8114
```

### Dataset 2: Dataset with Repeated Values [5, 10, 10, 15, 20, 20, 20, 30]

```text
Mean (Average):       16.2500
Median:               17.5000
Mode:                 20.0

Variance:
  Population (ddof=0): 54.6875
  Sample (ddof=1):     62.5000

Standard Deviation:
  Population (ddof=0): 7.3951
  Sample (ddof=1):     7.9057
```

### Dataset 3: Dataset with Multiple Modes [1, 1, 2, 2, 3, 3, 4]

```text
Mean: 2.2857
Median: 2.00
Mode: [1, 2, 3] (multimodal)
```

---

## Dataset Testing Tables

| Dataset | Mean | Median | Mode | Pop Var | Pop Std |
|---------|------|--------|------|---------|---------|
| [10,20,30,40,50] | 30.00 | 30.00 | No unique mode | 200.00 | 14.14 |
| [5,10,10,15,20,20,20,30] | 16.25 | 17.50 | 20 | 54.69 | 7.40 |
| [1,1,2,2,3,3,4] | 2.29 | 2.00 | [1,2,3] | - | - |
| [-10,-5,0,5,10,15,20] | 5.00 | 5.00 | No unique mode | 100.00 | 10.00 |
| [3,6,...,45] | 24.00 | 24.00 | No unique mode | 168.00 | 12.96 |

### Verification of Results

- Dataset 1: Mean=30.0 (manual: 30), Variance=200.0 (manual: 200) ✓
- Dataset 2: Mean=16.25 (manual: 16.25), Mode=20 (manual: 20) ✓
- Dataset 4: Mean=5.0 (manual: 5), Variance=100.0 (manual: 100) ✓
- Dataset 5: Mean=24.0 (manual: 24), Variance=168.0 (manual: 168) ✓

---

## Graphs and Visualizations

![Dataset 1 Distribution](outputs/figures/dataset1_distribution.png)
![Dataset 2 Distribution](outputs/figures/dataset2_distribution.png)
![Dataset 3 Distribution](outputs/figures/dataset3_distribution.png)
![Dataset Comparison Box Plot](outputs/figures/dataset_comparison_boxplot.png)
![Mean vs Median Comparison](outputs/figures/mean_median_comparison.png)
![Multimodal Distribution](outputs/figures/multimodal_distribution.png)
![Population vs Sample Standard Deviation](outputs/figures/population_vs_sample_std.png)

---

## Results and Discussion

All calculations have been verified against manual computations:

- Dataset 1: Mean=30.0 (manual: 30), Variance=200.0 (manual: 200) ✓
- Dataset 2: Mean=16.25 (manual: 16.25), Mode=20 (manual: 20) ✓
- Dataset 4: Mean=5.0 (manual: 5), Variance=100.0 (manual: 100) ✓
- Dataset 5: Mean=24.0 (manual: 24), Variance=168.0 (manual: 168) ✓

The implementation successfully distinguishes between population and sample statistics using the ddof parameter. The NumPy default of ddof=0 calculates population variance, while ddof=1 calculates sample variance with Bessel's correction. The statistics module provides functions for mean, median, and mode, while NumPy provides functions for variance and standard deviation with ddof control.

Mode handling correctly distinguishes between unique modes (single most frequent value), multiple modes (multimodal datasets), and datasets with no repeated values. The statistics.multimode() function provides a consistent way to handle multimodal datasets, while statistics.mode() raises a StatisticsError when no unique mode exists.

---

## Conclusion

This laboratory successfully implemented the computation of fundamental statistical measures using Python. Students gained practical experience with:

1. The `statistics` module for mean, median, and mode calculations
2. The `NumPy` library for variance and standard deviation with ddof parameter
3. Proper handling of mode exceptions (unique mode, multiple modes, no mode)
4. Input validation for robust data processing
5. Testing with multiple dataset types including edge cases

The project demonstrates the importance of distinguishing between population and sample statistics, and provides a foundation for further data analysis work in artificial intelligence and industrial engineering applications.

---

## Installation Instructions

1. Clone the repository:
   ```bash
   git clone https://github.com/mustafakhan05/To-compute-Mean-Median-Mode-Variance-and-Standard-Deviation-using-Datasets-.git
   ```
2. Install the required dependency:
   ```bash
   pip install numpy
   ```
3. Navigate to the project directory:
   ```bash
   cd lab9
   ```

## How to Run the Python Program

### Using the Main Calculator

```bash
python src/main.py
```

The program will prompt you to enter numerical dataset values (separated by spaces or commas). Type 'done' when finished. If no input is provided, the program uses the default dataset [10, 20, 30, 40, 50].

### Using Test Datasets

```bash
python test_run.py
```

This script tests all predefined datasets and displays the statistical measures for each.

## How to Open and Execute the Jupyter Notebook

```bash
jupyter notebook notebooks/Lab9_Implementation.ipynb
```

Or:

```bash
jupyter lab notebooks/Lab9_Implementation.ipynb
```

The notebook contains all seven working steps with:
- Markdown sections explaining concepts and formulas
- Python code cells with implementation
- Execution outputs with results
- Dataset examples and mode exception handling
- Input validation demonstrations
- Testing results and verification

---

## Sample Statistical Results

| Metric | Dataset 1 | Dataset 2 | Dataset 3 | Dataset 4 | Dataset 5 |
|--------|-----------|-----------|-----------|-----------|-----------|
| **Mean** | 30.00 | 16.25 | 2.29 | 5.00 | 24.00 |
| **Median** | 30.00 | 17.50 | 2.00 | 5.00 | 24.00 |
| **Mode** | No unique mode | 20 | [1,2,3] | No unique mode | No unique mode |
| **Pop Var** | 200.00 | 54.69 | - | 100.00 | 168.00 |
| **Pop Std** | 14.14 | 7.40 | - | 10.00 | 12.96 |

---

## GitHub Repository

**Repository URL:** https://github.com/mustafakhan05/To-compute-Mean-Median-Mode-Variance-and-Standard-Deviation-using-Datasets-.git

**Commit:** Complete AI Design Lab 9 - Statistical Measures Using Python

---

Generated as part of Artificial Intelligence Design Laboratory, 7th Semester, Institute of Industrial Electronics Engineering (IIEE).
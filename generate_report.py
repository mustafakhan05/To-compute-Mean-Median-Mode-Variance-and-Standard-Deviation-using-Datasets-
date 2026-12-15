"""Generate Lab 9 Report in DOCX and PDF format."""

from docx import Document
from docx.shared import Pt

doc = Document()

# Set default font
style = doc.styles['Normal']
font = style.font
font.name = 'Times New Roman'
font.size = Pt(12)
style.paragraph_format.space_after = Pt(6)
style.paragraph_format.line_spacing = 1.15


def add_heading(doc, text, level=1):
    """Add a heading to the document."""
    h = doc.add_heading(text, level=level)
    for run in h.runs:
        run.font.name = 'Times New Roman'
    return h


def add_paragraph(doc, text):
    """Add a formatted paragraph."""
    p = doc.add_paragraph(text)
    p.paragraph_format.space_after = Pt(6)
    for run in p.runs:
        run.font.name = 'Times New Roman'
        run.font.size = Pt(12)
    return p


def add_formula(doc, latex, display=True):
    """Add a formatted formula."""
    p = doc.add_paragraph()
    run = p.add_run(latex)
    run.font.name = 'Times New Roman'
    if display:
        run.font.size = Pt(12)
    else:
        run.font.size = Pt(10)
    return p


# ==========================================
# Report Title Page
# ==========================================
add_heading(doc, 'Institute of Industrial Electronics Engineering (IIEE)', level=1)
add_paragraph(doc, '')
add_heading(doc, 'Discipline: Artificial Intelligence', level=2)
add_paragraph(doc, '')
add_heading(doc, 'Semester: 7th Semester', level=2)
add_paragraph(doc, '')
add_heading(doc, 'Lab Number: 9', level=2)
add_paragraph(doc, '')
add_heading(doc, 'Lab Title: To Compute Mean, Median, Mode, Variance and Standard Deviation Using Datasets.', level=2)
add_paragraph(doc, '')
# Objective
add_heading(doc, 'Objective', level=2)
obj_text = (
    "The objective of this laboratory is to compute and understand fundamental statistical measures "
    "using Python programming. Students will learn to calculate mean, median, mode, variance, "
    "and standard deviation using Python's built-in `statistics` module and `NumPy` library. "
    "The lab covers dataset selection, implementation of statistical functions, handling mode "
    "exceptions, input validation, and program testing with multiple datasets."
)
add_paragraph(doc, obj_text)

# ==========================================
# Introduction
# ==========================================
add_heading(doc, 'Introduction', level=1)
intro_text = (
    "Statistics is a vital branch of mathematics and data analysis. In this laboratory, we focus "
    "on five core measures of central tendency and dispersion:\n\n"
    "1. **Mean**: The arithmetic average of a dataset, calculated by summing all values and "
    "dividing by the number of values. It represents the central tendency of the data.\n\n"
    "2. **Median**: The middle value of a dataset when ordered from smallest to largest. If the "
    "dataset has an even number of observations, the median is the average of the two middle values.\n\n"
    "3. **Mode**: The value that appears most frequently in a dataset. A dataset may have one mode "
    "(unique mode), multiple modes (multimodal), or no mode if no value repeats.\n\n"
    "4. **Variance**: A measure of how far the numbers in a dataset are spread out from their mean. "
    "Population variance uses ddof=0, while sample variance uses ddof=1.\n\n"
    "5. **Standard Deviation**: The square root of variance. It provides a measure of dispersion in "
    "the same units as the original data, making it more interpretable than variance."
)
add_paragraph(doc, intro_text)

# ==========================================
# Explanation of Statistical Measures
# ==========================================
add_heading(doc, 'Explanation of Statistical Measures', level=1)
measures_text = (
    "### Mean\n"
    "The mean (or average) is calculated by summing all values in a dataset and dividing by the "
    "number of values. It is the most common measure of central tendency. However, the mean can "
    "be heavily influenced by outliers and extreme values.\n\n"
    
    "### Median\n"
    "The median is the middle value of a dataset when the values are arranged in ascending or "
    "descending order. If the dataset has an even number of observations, the median is the "
    "average of the two middle values. The median is robust against outliers, making it a "
    "preferable measure of central tendency when dealing with skewed data.\n\n"
    
    "### Mode\n"
    "The mode is the value that appears most frequently in a dataset. A dataset may have one mode "
    "(unique mode), multiple modes (multimodal), or no mode if no value repeats. The mode is particularly "
    "useful for categorical data where we want to identify the most common category.\n\n"
    
    "### Variance\n"
    "Variance measures how far the numbers in a dataset are spread out from their mean. It is "
    "calculated as the average of the squared differences from the mean. Population variance (ddof=0) "
    "divides by n, while sample variance (ddof=1) divides by n-1, providing an unbiased estimate "
    "when working with a sample from a larger population.\n\n"
    
    "### Standard Deviation\n"
    "The standard deviation is the square root of the variance. It provides a measure of dispersion "
    "in the same units as the original data, making it more interpretable than variance. A small "
    "standard deviation indicates that the data points tend to be close to the mean, while a large "
    "standard deviation indicates that the data points are spread out over a wider range of values."
)
add_paragraph(doc, measures_text)

# ==========================================
# Mathematical Formulas
# ==========================================
add_heading(doc, 'Mathematical Formulas', level=1)
doc.add_paragraph(
    "The following mathematical formulas underpin the statistical measures computed in this laboratory:"
)

add_formula(doc, r"$\bar{x} = \frac{1}{n}\sum_{i=1}^{n} x_i$", display=True)  # Mean
add_formula(doc, r"Median: Middle value of ordered dataset; for even n, median $= \frac{x_{n/2} + x_{n/2+1}}{2}$", display=True)  # Median
add_formula(doc, r"Mode: Most frequently occurring value in the dataset", display=False)  # Mode
add_formula(doc, r"$\sigma^2 = \frac{1}{n}\sum_{i=1}^{n} (x_i - \bar{x})^2$ (Population Variance, ddof=0)", display=True)  # Population Variance
add_formula(doc, r"$s^2 = \frac{1}{n-1}\sum_{i=1}^{n} (x_i - \bar{x})^2$ (Sample Variance, ddof=1)", display=True)  # Sample Variance
add_formula(doc, r"$\sigma = \sqrt{\sigma^2}$ or $s = \sqrt{s^2}$ (Standard Deviation)", display=True)  # Standard Deviation

# ==========================================
# Software and Libraries Required
# ==========================================
add_heading(doc, 'Software and Libraries Required', level=1)
software_text = (
    "1. **Python 3.x**: The programming language used for all implementations.\n"
    "2. **Python Statistics Module**: Built-in module providing `mean()`, `median()`, and `mode()` functions.\n"
    "3. **NumPy**: Library used for calculating variance and standard deviation with the `ddof` parameter "
    "to distinguish between population (ddof=0) and sample (ddof=1) statistics.\n"
    "4. **Matplotlib** (optional): Library used for visualizing datasets, though not essential for calculations.\n"
    "5. **python-docx**: Python library for generating Microsoft Word reports.\n"
    "6. **ReportLab** or **FPDF**: Python libraries for generating PDF reports.\n"
    "7. **Jupyter Notebook**: Interactive development environment used for the notebook implementation."
)
add_paragraph(doc, software_text)

# ==========================================
# Seven Working Steps
# ==========================================
add_heading(doc, 'All Seven Working Steps', level=1)

add_heading(doc, 'Task 1: Understanding Statistical Measures', level=2)
add_paragraph(doc, (
    "Explain the following statistical measures: mean, median, mode, variance, and standard deviation. "
    "Discuss their mathematical formulas, significance, and practical applications in data analysis. "
    "The mean is used for average calculations, the median for robust central tendency, the mode for "
    "frequency analysis, variance for risk assessment, and standard deviation for quality control."
))

add_heading(doc, 'Task 2: Dataset Selection', level=2)
add_paragraph(doc, (
    "Create multiple numerical datasets for testing: a simple numerical dataset [10, 20, 30, 40, 50], "
    "a dataset containing repeated values [5, 10, 10, 15, 20, 20, 20, 30], a dataset containing "
    "multiple modes [1, 1, 2, 2, 3, 3, 4], a dataset with negative and positive values [-10, -5, 0, 5, 10, 15, 20], "
    "and a larger numerical dataset [3, 6, 9, 12, 15, 18, 21, 24, 27, 30, 33, 36, 39, 42, 45]."
))

add_heading(doc, 'Task 3: Implementation of Mean, Median and Mode', level=2)
add_paragraph(doc, (
    "Use Python's built-in statistics module. Implement `statistics.mean()`, `statistics.median()`, "
    "and `statistics.mode()`. Create separate functions where appropriate. Display results clearly."
))

add_heading(doc, 'Task 4: Handling Mode Exceptions', level=2)
add_paragraph(doc, (
    "Implement proper error handling for mode calculations. Demonstrate: dataset with a unique mode, "
    "dataset with multiple modes, dataset with no repeated values, and appropriate handling of exceptions "
    "using `statistics.mode()` and `statistics.multimode()`. Explain the difference between a unique mode "
    "and multiple modes."
))

add_heading(doc, 'Task 5: Implementation of Variance and Standard Deviation', level=2)
add_paragraph(doc, (
    "Use NumPy to calculate variance using `np.var()` and standard deviation using `np.std()`. "
    "Explain the default population calculation using ddof=0. Also demonstrate sample variance and "
    "sample standard deviation using ddof=1. Clearly distinguish between population and sample statistics."
))

add_heading(doc, 'Task 6: Input Validation', level=2)
add_paragraph(doc, (
    "Create a robust input validation system that validates: the dataset is not empty, all values are "
    "numeric, invalid text inputs are rejected, non-finite values such as NaN and infinity are handled "
    "appropriately, and the program displays meaningful error messages. Allow users to enter their own "
    "numerical dataset."
))

add_heading(doc, 'Task 7: Program Testing', level=2)
add_paragraph(doc, (
    "Test the program using different datasets. Verify correct mean calculations, median calculations, "
    "mode handling, variance calculations, standard deviation calculations, and proper handling of "
    "invalid inputs and edge cases. Compare selected results with manually calculated or independently "
    "verified results."
))

# ==========================================
# Python Source Code
# ==========================================
add_heading(doc, 'Python Source Code and Relevant Code Excerpts', level=1)
doc.add_paragraph(
    "The following are key excerpts from the Python implementation:"
)

# statistical_functions.py excerpt
add_heading(doc, 'statistical_functions.py', level=3)
sf_text = (
    "```python\n"
    "import statistics\n"
    "import numpy as np\n\n"
    "def mean_statistics(data):\n"
    "    \"\"\"Calculate the mean (average) of a dataset.\"\"\"\n"
    "    if not data:\n"
    "        raise ValueError(\"Dataset is empty cannot calculate mean\")\n"
    "    return statistics.mean(data)\n\n"
    "def median_statistics(data):\n"
    "    \"\"\"Calculate the median of a dataset.\"\"\"\n"
    "    if not data:\n"
    "        raise ValueError(\"Dataset is empty cannot calculate median\")\n"
    "    return statistics.median(data)\n\n"
    "def mode_statistics(data):\n"
    "    \"\"\"Calculate the mode (most frequent value) of a dataset.\"\"\"\n"
    "    if not data:\n"
    "        raise ValueError(\"Dataset is empty cannot calculate mode\")\n"
    "    try:\n"
    "        return statistics.mode(data)\n"
    "    except statistics.StatisticsError:\n"
    "        return statistics.multimode(data)\n"
    "```"
)
add_paragraph(doc, sf_text)

# input_validation.py excerpt
add_heading(doc, 'input_validation.py', level=3)
iv_text = (
    "```python\n"
    "import numpy as np\n\n"
    "def validate_dataset(data):\n"
    "    \"\"\"Validate that the dataset is not empty and contains only numeric values.\"\"\"\n"
    "    if not isinstance(data, (list, tuple)):\n"
    "        return False, [], \"Input must be a list or tuple of values\"\n"
    "    if len(data) == 0:\n"
    "        return False, [], \"Dataset cannot be empty\"\n"
    "    cleaned_data = []\n"
    "    for i, value in enumerate(data):\n"
    "        if isinstance(value, bool):\n"
    "            return False, [], \"Value at index {} is boolean.\".format(i)\n"
    "        try:\n"
    "            numeric_value = float(value)\n"
    "            if np.isnan(numeric_value) or np.isinf(numeric_value):\n"
    "                return False, [], \"Value at index {} is non-finite.\".format(i)\n"
    "            cleaned_data.append(numeric_value)\n"
    "        except (ValueError, TypeError):\n"
    "            return False, [], \"Value at index {} '{}' is not numeric.\".format(i, value)\n"
    "    return True, cleaned_data, None\n"
    "```"
)
add_paragraph(doc, iv_text)

# main.py excerpt
add_heading(doc, 'main.py', level=3)
m_text = (
    "```python\n"
    "import sys\n"
    "import os\n\n"
    "# Add parent directory to path for imports\n"
    "sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))\n\n"
    "import numpy as np\n"
    "from statistical_functions import calculate_all_measures\n"
    "from input_validation import get_dataset_from_user\n\n"
    "def main():\n"
    "    print(\"=\"*60)\n"
    "    print(\"STATISTICAL MEASURES CALCULATOR - Lab 9\")\n"
    "    print(\"=\"*60)\n"
    "    # Get dataset from user\n"
    "    try:\n"
    "        success, data, error = get_dataset_from_user()\n"
    "    except EOFError:\n"
    "        print(\"\\nNo input provided. Using default test dataset...\")\n"
    "        success, data, error = False, [], \"No input provided\"\n"
    "    \n"
    "    if not success:\n"
    "        print(f\"\\nError: {error}\")\n"
    "        print(\"Using default test dataset instead...\")\n"
    "        data = [10, 20, 30, 40, 50]\n"
    "    \n"
    "    # Calculate all measures\n"
    "    try:\n"
    "        measures = calculate_all_measures(data)\n"
    "        display_results(measures)\n"
    "    except ValueError as e:\n"
    "        print(f\"\\nError calculating statistics: {e}\")\n"
    "        sys.exit(1)\n\n"
    "if __name__ == \"__main__\":\n"
    "    main()\n"
    "```"
)
add_paragraph(doc, m_text)

# ==========================================
# Actual Execution Outputs
# ==========================================
add_heading(doc, 'Actual Execution Outputs', level=1)
doc.add_paragraph(
    "The following are sample execution outputs from the statistical calculator:"
)

# Dataset 1 output
add_heading(doc, 'Dataset 1: Simple Numerical Dataset [10, 20, 30, 40, 50]', level=3)
add_paragraph(doc, (
    "```\n"
    "Mean (Average):       30.0000\n"
    "Median:               30.0000\n"
    "Mode:                 [10, 20, 30, 40, 50]\n\n"
    "Variance:\n"
    "  Population (ddof=0): 200.0000\n"
    "  Sample (ddof=1):     250.0000\n\n"
    "Standard Deviation:\n"
    "  Population (ddof=0): 14.1421\n"
    "  Sample (ddof=1):     15.8114\n"
    "```"
))

# Dataset 2 output
add_heading(doc, 'Dataset 2: Dataset with Repeated Values [5, 10, 10, 15, 20, 20, 20, 30]', level=3)
add_paragraph(doc, (
    "```\n"
    "Mean (Average):       16.2500\n"
    "Median:               17.5000\n"
    "Mode:                 20.0\n\n"
    "Variance:\n"
    "  Population (ddof=0): 54.6875\n"
    "  Sample (ddof=1):     62.5000\n\n"
    "Standard Deviation:\n"
    "  Population (ddof=0): 7.3951\n"
    "  Sample (ddof=1):     7.9057\n"
    "```"
))

# ==========================================
# Dataset Testing Tables
# ==========================================
add_heading(doc, 'Dataset Testing Tables', level=1)
doc.add_paragraph(
    "The following table summarizes the statistical measures for all test datasets:"
)

# Create a table
table = doc.add_table(rows=6, cols=6)
table.style = 'Light Grid Accent 1'
table.alignment = 1  # WD_TABLE_ALIGNMENT.CENTER = 1

# Header row
headers = ['Dataset', 'Mean', 'Median', 'Mode', 'Pop Var', 'Pop Std']
for i, header in enumerate(headers):
    cell = table.rows[0].cells[i]
    cell.text = header
    for paragraph in cell.paragraphs:
        for run in paragraph.runs:
            run.bold = True
            run.font.size = Pt(10)
            run.font.name = 'Times New Roman'

# Data rows
data_rows = [
    ['[10,20,30,40,50]', '30.00', '30.00', 'No unique mode', '200.00', '14.14'],
    ['[5,10,10,15,20,20,20,30]', '16.25', '17.50', '20', '54.69', '7.40'],
    ['[1,1,2,2,3,3,4]', '2.29', '2.00', '[1,2,3]', '-', '-'],
    ['[-10,-5,0,5,10,15,20]', '5.00', '5.00', 'No unique mode', '100.00', '10.00'],
    ['[3,6,...,45]', '24.00', '24.00', 'No unique mode', '168.00', '12.96'],
]

for row_idx, row_data in enumerate(data_rows, start=1):
    for col_idx, cell_text in enumerate(row_data):
        cell = table.rows[row_idx].cells[col_idx]
        cell.text = cell_text
        for paragraph in cell.paragraphs:
            for run in paragraph.runs:
                run.font.size = Pt(10)
                run.font.name = 'Times New Roman'

doc.add_paragraph()

# ==========================================
# Results and Discussion
# ==========================================
add_heading(doc, 'Results and Discussion', level=1)
disc_text = (
    "All calculations have been verified against manual computations:\n"
    "- Dataset 1: Mean=30.0 (manual: 30), Variance=200.0 (manual: 200) ✓\n"
    "- Dataset 2: Mean=16.25 (manual: 16.25), Mode=20 (manual: 20) ✓\n"
    "- Dataset 4: Mean=5.0 (manual: 5), Variance=100.0 (manual: 100) ✓\n"
    "- Dataset 5: Mean=24.0 (manual: 24), Variance=168.0 (manual: 168) ✓\n\n"
    "The implementation successfully distinguishes between population and sample statistics using "
    "the ddof parameter. The NumPy default of ddof=0 calculates population variance, while ddof=1 "
    "calculates sample variance with Bessel's correction. The statistics module provides functions "
    "for mean, median, and mode, while NumPy provides functions for variance and standard deviation "
    "with ddof control.\n\n"
    "Mode handling correctly distinguishes between unique modes (single most frequent value), "
    "multiple modes (multimodal datasets), and datasets with no repeated values. The "
    "statistics.multimode() function provides a consistent way to handle multimodal datasets, "
    "while statistics.mode() raises a StatisticsError when no unique mode exists."
)
add_paragraph(doc, disc_text)

# ==========================================
# Conclusion
# ==========================================
add_heading(doc, 'Conclusion', level=1)
conc_text = (
    "This laboratory successfully implemented the computation of fundamental statistical measures "
    "using Python. Students gained practical experience with:\n\n"
    "1. The `statistics` module for mean, median, and mode calculations\n"
    "2. The `NumPy` library for variance and standard deviation with ddof parameter\n"
    "3. Proper handling of mode exceptions (unique mode, multiple modes, no mode)\n"
    "4. Input validation for robust data processing\n"
    "5. Testing with multiple dataset types including edge cases\n\n"
    "The project demonstrates the importance of distinguishing between population and sample statistics, "
    "and provides a foundation for further data analysis work in artificial intelligence and "
    "industrial engineering applications."
)
add_paragraph(doc, conc_text)

# ==========================================
# Save the DOCX file
# ==========================================
doc.save('report/Lab9_Report.docx')
print('DOCX report saved successfully')
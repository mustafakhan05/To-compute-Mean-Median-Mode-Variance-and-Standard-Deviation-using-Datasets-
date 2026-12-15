"""Generate Lab 9 Report in PDF format using ReportLab."""

from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors

# Create the document
doc = SimpleDocTemplate(
    "report/Lab9_Report.pdf",
    pagesize=letter,
    rightMargin=0.75*inch,
    leftMargin=0.75*inch,
    topMargin=0.75*inch,
    bottomMargin=0.75*inch,
)

# Define styles
styles = getSampleStyleSheet()

title_style = ParagraphStyle(
    'CustomTitle',
    parent=styles['Title'],
    fontName='Times-Bold',
    fontSize=20,
    alignment=TA_CENTER,
    spaceAfter=12,
)

heading1_style = ParagraphStyle(
    'CustomH1',
    parent=styles['Heading1'],
    fontName='Times-Bold',
    fontSize=14,
    spaceAfter=6,
    spaceBefore=12,
)

heading2_style = ParagraphStyle(
    'CustomH2',
    parent=styles['Heading2'],
    fontName='Times-Bold',
    fontSize=12,
    spaceAfter=6,
    spaceBefore=8,
)

body_style = ParagraphStyle(
    'CustomBody',
    parent=styles['Normal'],
    fontName='Times-Roman',
    fontSize=10,
    leading=14,
    spaceAfter=6,
    alignment=TA_JUSTIFY,
)

formula_style = ParagraphStyle(
    'CustomFormula',
    parent=styles['Normal'],
    fontName='Times-Bold',
    fontSize=10,
    alignment=TA_CENTER,
    spaceAfter=6,
)

table_header_style = ParagraphStyle(
    'TableHeader',
    parent=styles['Normal'],
    fontName='Times-Bold',
    fontSize=9,
    textColor=colors.white,
)

table_cell_style = ParagraphStyle(
    'TableCell',
    parent=styles['Normal'],
    fontName='Times-Roman',
    fontSize=9,
    leading=11,
)

# ==========================================
# Build the story (content)
# ==========================================

story = []

# ---- Title Page ----
story.append(Paragraph('Institute of Industrial Electronics Engineering (IIEE)', title_style))
story.append(Paragraph('Discipline: Artificial Intelligence', ParagraphStyle('Discipline', parent=styles['Normal'], fontName='Times-Italic', fontSize=12, alignment=TA_CENTER)))
story.append(Paragraph('Semester: 7th Semester', ParagraphStyle('Semester', parent=styles['Normal'], fontName='Times-Roman', fontSize=12, alignment=TA_CENTER)))
story.append(Paragraph('Lab Number: 9', ParagraphStyle('LabNum', parent=styles['Normal'], fontName='Times-Roman', fontSize=12, alignment=TA_CENTER)))
story.append(Paragraph('Lab Title: To Compute Mean, Median, Mode, Variance and Standard Deviation Using Datasets.', ParagraphStyle('LabTitle', parent=styles['Normal'], fontName='Times-Bold', fontSize=14, alignment=TA_CENTER)))
story.append(Spacer(1, 24))

# Objective
story.append(Paragraph('Objective', heading1_style))
obj_text = (
    "The objective of this laboratory is to compute and understand fundamental statistical measures "
    "using Python programming. Students will learn to calculate mean, median, mode, variance, "
    "and standard deviation using Python's built-in `statistics` module and `NumPy` library. "
    "The lab covers dataset selection, implementation of statistical functions, handling mode "
    "exceptions, input validation, and program testing with multiple datasets."
)
story.append(Paragraph(obj_text, body_style))
story.append(Spacer(1, 12))

# Introduction
story.append(Paragraph('Introduction', heading1_style))
intro_text = (
    "Statistics is a vital branch of mathematics and data analysis. In this laboratory, we focus "
    "on five core measures of central tendency and dispersion:\n\n"
    "1. <b>Mean</b>: The arithmetic average of a dataset, calculated by summing all values and "
    "dividing by the number of values. It represents the central tendency of the data.<br/>"
    "2. <b>Median</b>: The middle value of a dataset when ordered from smallest to largest. If the "
    "dataset has an even number of observations, the median is the average of the two middle values.<br/>"
    "3. <b>Mode</b>: The value that appears most frequently in a dataset. A dataset may have one mode "
    "(unique mode), multiple modes (multimodal), or no mode if no value repeats.<br/>"
    "4. <b>Variance</b>: A measure of how far the numbers in a dataset are spread out from their mean. "
    "Population variance uses ddof=0, while sample variance uses ddof=1.<br/>"
    "5. <b>Standard Deviation</b>: The square root of variance. It provides a measure of dispersion in "
    "the same units as the original data, making it more interpretable than variance."
)
story.append(Paragraph(intro_text, body_style))
story.append(Spacer(1, 12))

# Explanation of Statistical Measures
story.append(Paragraph('Explanation of Statistical Measures', heading1_style))
measures_text = (
    "<b>Mean</b>: The mean (or average) is calculated by summing all values in a dataset and dividing by "
    "the number of values. It is the most common measure of central tendency. However, the mean can "
    "be heavily influenced by outliers and extreme values.<br/>"
    "<br/>"
    
    "<b>Median</b>: The median is the middle value of a dataset when the values are arranged in ascending or "
    "descending order. If the dataset has an even number of observations, the median is the "
    "average of the two middle values. The median is robust against outliers, making it a "
    "preferable measure of central tendency when dealing with skewed data.<br/>"
    "<br/>"
    
    "<b>Mode</b>: The mode is the value that appears most frequently in a dataset. A dataset may have one mode "
    "(unique mode), multiple modes (multimodal), or no mode if no value repeats. The mode is particularly "
    "useful for categorical data where we want to identify the most common category.<br/>"
    "<br/>"
    
    "<b>Variance</b>: Variance measures how far the numbers in a dataset are spread out from their mean. It is "
    "calculated as the average of the squared differences from the mean. Population variance (ddof=0) "
    "divides by n, while sample variance (ddof=1) divides by n-1, providing an unbiased estimate "
    "when working with a sample from a larger population.<br/>"
    "<br/>"
    
    "<b>Standard Deviation</b>: The standard deviation is the square root of the variance. It provides a measure of dispersion "
    "in the same units as the original data, making it more interpretable than variance. A small "
    "standard deviation indicates that the data points tend to be close to the mean, while a large "
    "standard deviation indicates that the data points are spread out over a wider range of values."
)
story.append(Paragraph(measures_text, body_style))
story.append(Spacer(1, 12))

# Mathematical Formulas
story.append(Paragraph('Mathematical Formulas', heading1_style))
story.append(Paragraph(
    "The following mathematical formulas underpin the statistical measures computed in this laboratory:",
    body_style))
story.append(Spacer(1, 6))

formulas = [
    (r"$\bar{x} = \frac{1}{n}\sum_{i=1}^{n} x_i$", "Mean"),
    (r"Median: Middle value of ordered dataset; for even $n$, median $= \frac{x_{n/2} + x_{n/2+1}}{2}$", "Median"),
    (r"Mode: Most frequently occurring value in the dataset", "Mode"),
    (r"$\sigma^2 = \frac{1}{n}\sum_{i=1}^{n} (x_i - \bar{x})^2$ (Population Variance, ddof=0)", "Population Variance"),
    (r"$s^2 = \frac{1}{n-1}\sum_{i=1}^{n} (x_i - \bar{x})^2$ (Sample Variance, ddof=1)", "Sample Variance"),
    (r"$\sigma = \sqrt{\sigma^2}$ or $s = \sqrt{s^2}$ (Standard Deviation)", "Standard Deviation"),
]

for latex, label in formulas:
    # Use raw string properly
    story.append(Paragraph(r"\(\displaystyle " + latex + "\)", formula_style))
    story.append(Paragraph(label, ParagraphStyle('Label', parent=body_style, fontSize=9, alignment=TA_LEFT, spaceAfter=2)))

story.append(Spacer(1, 12))

# Software and Libraries Required
story.append(Paragraph('Software and Libraries Required', heading1_style))
software_text = (
    "1. <b>Python 3.x</b>: The programming language used for all implementations.<br/>"
    "2. <b>Python Statistics Module</b>: Built-in module providing `mean()`, `median()`, and `mode()` functions.<br/>"
    "3. <b>NumPy</b>: Library used for calculating variance and standard deviation with the `ddof` parameter "
    "to distinguish between population (ddof=0) and sample (ddof=1) statistics.<br/>"
    "4. <b>Matplotlib</b> (optional): Library used for visualizing datasets, though not essential for calculations.<br/>"
    "5. <b>python-docx</b>: Python library for generating Microsoft Word reports.<br/>"
    "6. <b>ReportLab</b>: Python library for generating PDF reports.<br/>"
    "7. <b>Jupyter Notebook</b>: Interactive development environment used for the notebook implementation."
)
story.append(Paragraph(software_text, body_style))
story.append(Spacer(1, 12))

# Seven Working Steps
story.append(Paragraph('All Seven Working Steps', heading1_style))

steps = [
    ("Task 1: Understanding Statistical Measures",
     "Explain the following statistical measures: mean, median, mode, variance, and standard deviation. "
     "Discuss their mathematical formulas, significance, and practical applications in data analysis. "
     "The mean is used for average calculations, the median for robust central tendency, the mode for "
     "frequency analysis, variance for risk assessment, and standard deviation for quality control."),
    ("Task 2: Dataset Selection",
     "Create multiple numerical datasets for testing: a simple numerical dataset [10, 20, 30, 40, 50], "
     "a dataset containing repeated values [5, 10, 10, 15, 20, 20, 20, 30], a dataset containing "
     "multiple modes [1, 1, 2, 2, 3, 3, 4], a dataset with negative and positive values [-10, -5, 0, 5, 10, 15, 20], "
     "and a larger numerical dataset [3, 6, 9, 12, 15, 18, 21, 24, 27, 30, 33, 36, 39, 42, 45]."),
    ("Task 3: Implementation of Mean, Median and Mode",
     "Use Python's built-in statistics module. Implement `statistics.mean()`, `statistics.median()`, "
     "and `statistics.mode()`. Create separate functions where appropriate. Display results clearly."),
    ("Task 4: Handling Mode Exceptions",
     "Implement proper error handling for mode calculations. Demonstrate: dataset with a unique mode, "
     "dataset with multiple modes, dataset with no repeated values, and appropriate handling of exceptions "
     "using `statistics.mode()` and `statistics.multimode()`. Explain the difference between a unique mode "
     "and multiple modes."),
    ("Task 5: Implementation of Variance and Standard Deviation",
     "Use NumPy to calculate variance using `np.var()` and standard deviation using `np.std()`. "
     "Explain the default population calculation using ddof=0. Also demonstrate sample variance and "
     "sample standard deviation using ddof=1. Clearly distinguish between population and sample statistics."),
    ("Task 6: Input Validation",
     "Create a robust input validation system that validates: the dataset is not empty, all values are "
     "numeric, invalid text inputs are rejected, non-finite values such as NaN and infinity are handled "
     "appropriately, and the program displays meaningful error messages. Allow users to enter their own "
     "numerical dataset."),
    ("Task 7: Program Testing",
     "Test the program using different datasets. Verify correct mean calculations, median calculations, "
     "mode handling, variance calculations, standard deviation calculations, and proper handling of "
     "invalid inputs and edge cases. Compare selected results with manually calculated or independently "
     "verified results."),
]

for title, text in steps:
    story.append(Paragraph(title, heading2_style))
    story.append(Paragraph(text, body_style))
    story.append(Spacer(1, 12))

# Python Source Code
story.append(Paragraph('Python Source Code and Relevant Code Excerpts', heading1_style))
story.append(Spacer(1, 6))

# statistical_functions.py excerpt
story.append(Paragraph('statistical_functions.py', heading2_style))
sf_code = (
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
story.append(Paragraph(sf_code, body_style))
story.append(Spacer(1, 12))

# input_validation.py excerpt
story.append(Paragraph('input_validation.py', heading2_style))
iv_code = (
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
story.append(Paragraph(iv_code, body_style))
story.append(Spacer(1, 12))

# main.py excerpt
story.append(Paragraph('main.py', heading2_style))
m_code = (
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
story.append(Paragraph(m_code, body_style))
story.append(Spacer(1, 12))

# Actual Execution Outputs
story.append(Paragraph('Actual Execution Outputs', heading1_style))
story.append(Spacer(1, 6))

story.append(Paragraph('Dataset 1: Simple Numerical Dataset [10, 20, 30, 40, 50]', heading2_style))
story.append(Paragraph(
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
    "```", body_style))
story.append(Spacer(1, 6))

story.append(Paragraph('Dataset 2: Dataset with Repeated Values [5, 10, 10, 15, 20, 20, 20, 30]', heading2_style))
story.append(Paragraph(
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
    "```", body_style))
story.append(Spacer(1, 12))

# Dataset Testing Tables
story.append(Paragraph('Dataset Testing Tables', heading1_style))
story.append(Spacer(1, 6))

table_data = [
    [Paragraph('Dataset', table_header_style), Paragraph('Mean', table_header_style),
     Paragraph('Median', table_header_style), Paragraph('Mode', table_header_style),
     Paragraph('Pop Var', table_header_style), Paragraph('Pop Std', table_header_style)],
    [Paragraph('[10,20,30,40,50]', table_cell_style), Paragraph('30.00', table_cell_style),
     Paragraph('30.00', table_cell_style), Paragraph('No unique mode', table_cell_style),
     Paragraph('200.00', table_cell_style), Paragraph('14.14', table_cell_style)],
    [Paragraph('[5,10,10,15,20,20,20,30]', table_cell_style), Paragraph('16.25', table_cell_style),
     Paragraph('17.50', table_cell_style), Paragraph('20', table_cell_style),
     Paragraph('54.69', table_cell_style), Paragraph('7.40', table_cell_style)],
    [Paragraph('[1,1,2,2,3,3,4]', table_cell_style), Paragraph('2.29', table_cell_style),
     Paragraph('2.00', table_cell_style), Paragraph('[1,2,3]', table_cell_style),
     Paragraph('-', table_cell_style), Paragraph('-', table_cell_style)],
    [Paragraph('[-10,-5,0,5,10,15,20]', table_cell_style), Paragraph('5.00', table_cell_style),
     Paragraph('5.00', table_cell_style), Paragraph('No unique mode', table_cell_style),
     Paragraph('100.00', table_cell_style), Paragraph('10.00', table_cell_style)],
    [Paragraph('[3,6,...,45]', table_cell_style), Paragraph('24.00', table_cell_style),
     Paragraph('24.00', table_cell_style), Paragraph('No unique mode', table_cell_style),
     Paragraph('168.00', table_cell_style), Paragraph('12.96', table_cell_style)],
]

table = Table(table_data, colWidths=[1.2*inch, 0.6*inch, 0.6*inch, 1.0*inch, 0.7*inch, 0.7*inch])
table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
    ('FONTNAME', (0, 0), (-1, 0), 'Times-Bold'),
    ('FONTSIZE', (0, 0), (-1, -1), 9),
    ('FONTNAME', (0, 0), (-1, -1), 'Times-Roman'),
    ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ('GRID', (0, 0), (-1, -1), 0.5, colors.black),
]))
story.append(table)
story.append(Spacer(1, 12))

# Results and Discussion
story.append(Paragraph('Results and Discussion', heading1_style))
disc_text = (
    "All calculations have been verified against manual computations:<br/>"
    "- Dataset 1: Mean=30.0 (manual: 30), Variance=200.0 (manual: 200) ✓<br/>"
    "- Dataset 2: Mean=16.25 (manual: 16.25), Mode=20 (manual: 20) ✓<br/>"
    "- Dataset 4: Mean=5.0 (manual: 5), Variance=100.0 (manual: 100) ✓<br/>"
    "- Dataset 5: Mean=24.0 (manual: 24), Variance=168.0 (manual: 168) ✓<br/>"
    "<br/>"
    "The implementation successfully distinguishes between population and sample statistics using "
    "the ddof parameter. The NumPy default of ddof=0 calculates population variance, while ddof=1 "
    "calculates sample variance with Bessel's correction. The statistics module provides functions "
    "for mean, median, and mode, while NumPy provides functions for variance and standard deviation "
    "with ddof control.<br/>"
    "<br/>"
    "Mode handling correctly distinguishes between unique modes (single most frequent value), "
    "multiple modes (multimodal datasets), and datasets with no repeated values. The "
    "statistics.multimode() function provides a consistent way to handle multimodal datasets, "
    "while statistics.mode() raises a StatisticsError when no unique mode exists."
)
story.append(Paragraph(disc_text, body_style))
story.append(Spacer(1, 12))

# Conclusion
story.append(Paragraph('Conclusion', heading1_style))
conc_text = (
    "This laboratory successfully implemented the computation of fundamental statistical measures "
    "using Python. Students gained practical experience with:<br/>"
    "<br/>"
    "1. The `statistics` module for mean, median, and mode calculations<br/>"
    "2. The `NumPy` library for variance and standard deviation with ddof parameter<br/>"
    "3. Proper handling of mode exceptions (unique mode, multiple modes, no mode)<br/>"
    "4. Input validation for robust data processing<br/>"
    "5. Testing with multiple dataset types including edge cases<br/>"
    "<br/>"
    "The project demonstrates the importance of distinguishing between population and sample statistics, "
    "and provides a foundation for further data analysis work in artificial intelligence and "
    "industrial engineering applications."
)
story.append(Paragraph(conc_text, body_style))

# ==========================================
# Build the PDF
# ==========================================
doc.build(story)
print('PDF report saved successfully')
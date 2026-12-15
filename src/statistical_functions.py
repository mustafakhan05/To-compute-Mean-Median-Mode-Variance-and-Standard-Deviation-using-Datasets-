"""Statistical functions for Lab 9: Mean, Median, Mode, Variance, and Standard Deviation."""


import statistics
import numpy as np


def mean_statistics(data):
    """Calculate the mean (average) of a dataset.

    Args:
        data: List or tuple of numerical values.

    Returns:
        float: The mean value.

    Raises:
        statistics.StatisticsError: If dataset is empty.
    """
    if not data:
        raise ValueError("Dataset is empty cannot calculate mean")
    return statistics.mean(data)


def median_statistics(data):
    """Calculate the median of a dataset.

    Args:
        data: List or tuple of numerical values.

    Returns:
        float: The median value.

    Raises:
        statistics.StatisticsError: If dataset is empty.
    """
    if not data:
        raise ValueError("Dataset is empty cannot calculate median")
    return statistics.median(data)


def mode_statistics(data):
    """Calculate the mode (most frequent value) of a dataset.

    Args:
        data: List or tuple of numerical values.

    Returns:
        The mode value. Can be multiple values if multiple modes exist.

    Raises:
        statistics.StatisticsError: If dataset has no unique mode.
    """
    if not data:
        raise ValueError("Dataset is empty cannot calculate mode")
    try:
        return statistics.mode(data)
    except statistics.StatisticsError:
        return statistics.multimode(data)


def variance_population(data, ddof=0):
    """Calculate the population variance of a dataset.

    Args:
        data: List or tuple of numerical values.
        ddof: Delta degrees of freedom. Use 0 for population variance, 1 for sample variance.

    Returns:
        float: The variance value.

    Raises:
        ValueError: If dataset is empty.
    """
    if not data:
        raise ValueError("Dataset is empty cannot calculate variance")
    return np.var(data, ddof=ddof)


def standard_deviation_population(data, ddof=0):
    """Calculate the population standard deviation of a dataset.

    Args:
        data: List or tuple of numerical values.
        ddof: Delta degrees of freedom. Use 0 for population standard deviation, 1 for sample.

    Returns:
        float: The standard deviation value.

    Raises:
        ValueError: If dataset is empty.
    """
    if not data:
        raise ValueError("Dataset is empty cannot calculate standard deviation")
    return np.std(data, ddof=ddof)


def variance_sample(data):
    """Calculate the sample variance of a dataset using ddof=1.

    Args:
        data: List or tuple of numerical values.

    Returns:
        float: The sample variance value.

    Raises:
        ValueError: If dataset is empty or has only one value.
    """
    if not data:
        raise ValueError("Dataset is empty cannot calculate sample variance")
    if len(data) < 2:
        raise ValueError("Dataset must have at least 2 values for sample variance")
    return np.var(data, ddof=1)


def standard_deviation_sample(data):
    """Calculate the sample standard deviation of a dataset using ddof=1.

    Args:
        data: List or tuple of numerical values.

    Returns:
        float: The sample standard deviation value.

    Raises:
        ValueError: If dataset is empty or has only one value.
    """
    if not data:
        raise ValueError("Dataset is empty cannot calculate sample standard deviation")
    if len(data) < 2:
        raise ValueError("Dataset must have at least 2 values for sample standard deviation")
    return np.std(data, ddof=1)


def calculate_all_measures(data):
    """Calculate all statistical measures for a dataset.

    Args:
        data: List or tuple of numerical values.

    Returns:
        dict: Dictionary containing mean, median, mode, population variance,
              sample variance, population standard deviation, sample standard deviation.
    """
    if not data:
        raise ValueError("Dataset is empty")

    unique_modes = statistics.multimode(data)
    mode_val = statistics.mode(data) if len(unique_modes) == 1 else unique_modes

    return {
        "mean": mean_statistics(data),
        "median": median_statistics(data),
        "mode": mode_val,
        "population_variance": variance_population(data, ddof=0),
        "sample_variance": variance_sample(data),
        "population_std": standard_deviation_population(data, ddof=0),
        "sample_std": standard_deviation_sample(data),
    }
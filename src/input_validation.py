"""Input validation for Lab 9 statistical calculator."""

import numpy as np


def validate_dataset(data):
    """Validate that the dataset is not empty and contains only numeric values.

    Args:
        data: List or tuple of values to validate.

    Returns:
        tuple: (is_valid: bool, cleaned_data: list, error_message: str or None)

    Raises:
        TypeError: If data is not a list or tuple.
    """
    if not isinstance(data, (list, tuple)):
        return False, [], "Input must be a list or tuple of values"

    if len(data) == 0:
        return False, [], "Dataset cannot be empty"

    cleaned_data = []
    for i, value in enumerate(data):
        if isinstance(value, bool):
            return False, [], f"Value at index {i} is boolean. Please use numeric values only."
        try:
            numeric_value = float(value)
            if np.isnan(numeric_value) or np.isinf(numeric_value):
                return False, [], f"Value at index {i} is non-finite (NaN or infinity). Please use valid numeric values."
            cleaned_data.append(numeric_value)
        except (ValueError, TypeError):
            return False, [], f"Value at index {i} '{value}' is not numeric. Please enter valid numbers."

    return True, cleaned_data, None


def validate_numeric_input(user_input):
    """Validate a single numeric input from user.

    Args:
        user_input: Raw input string from user.

    Returns:
        tuple: (is_valid: bool, numeric_value: float or None, error_message: str or None)
    """
    if user_input is None or user_input.strip() == "":
        return False, None, "Input cannot be empty"

    # Try to convert to float
    try:
        value = float(user_input.strip())
    except ValueError:
        return False, None, f"'{user_input}' is not a valid number. Please enter a numeric value."

    # Check for NaN or infinity
    if np.isnan(value) or np.isinf(value):
        return False, None, "Number cannot be NaN or infinity. Please enter a finite numeric value."

    return True, value, None


def get_dataset_from_user():
    """Interactive dataset input from user with validation.

    Returns:
        tuple: (success: bool, data: list or None, error_message: str or None)
    """
    print("Enter numerical dataset values (separated by spaces or commas):")
    print("Type 'done' when finished.")
    
    data = []
    
    while True:
        user_input = input("> ").strip()
        
        # Check for 'done' command
        if user_input.lower() == 'done':
            if len(data) == 0:
                return False, [], "No data entered. Please provide at least one number."
            else:
                break
        
        # Parse the input - split by spaces and commas
        import re
        parts = re.split(r'[,\s]+', user_input)
        
        new_data_added = False
        for part in parts:
            part = part.strip()
            if part == '':
                continue
            is_valid, value, error = validate_numeric_input(part)
            if not is_valid:
                return False, [], error
            data.append(value)
            new_data_added = True
        
        if new_data_added:
            # Final dataset validation
            is_valid, cleaned_data, error = validate_dataset(data)
            if not is_valid:
                return False, [], error
            return True, cleaned_data, None
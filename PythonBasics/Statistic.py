#use of statistics module
import statistics as stats
import pandas as pd
import numpy as np

def calculate_mean(data):
    """Function to calculate the mean of a list of numbers."""
    if not data:
        return "Error: Data list is empty."
    return stats.mean(data)
# Example usage
data = [1, 2, 3, 4, 5]
mean_result = calculate_mean(data)
print(f"Mean of {data} is {mean_result}")  # Output: Mean of [1, 2, 3, 4, 5] is 3   
def calculate_median(data):
    """Function to calculate the median of a list of numbers."""
    if not data:
        return "Error: Data list is empty."

    return stats.median(data)
# Example usage
data = [1, 2, 3, 4, 5]

median_result = calculate_median(data)
print(f"Median of {data} is {median_result}")  # Output: Median of [1, 2, 3, 4, 5] is 3
def calculate_mode(data):
    """Function to calculate the mode of a list of numbers."""
    if not data:
        return "Error: Data list is empty."
    try:
        return stats.mode(data)
    except stats.StatisticsError as e:
        return f"Error: {str(e)}"
# Example usage
data = [1, 2, 2, 3, 4]
mode_result = calculate_mode(data)
print(f"Mode of {data} is {mode_result}")  # Output: Mode of [1, 2, 2, 3, 4] is 2
def calculate_variance(data):
    """Function to calculate the variance of a list of numbers."""
    if not data:
        return "Error: Data list is empty."

    return stats.variance(data)
# Example usage
data = [1, 2, 3, 4, 5]
variance_result = calculate_variance(data)
print(f"Variance of {data} is {variance_result}")  # Output: Variance of [1, 2, 3, 4, 5] is 2.5
def calculate_standard_deviation(data):
    """Function to calculate the standard deviation of a list of numbers."""
    if not data:
        return "Error: Data list is empty."
    return stats.stdev(data)







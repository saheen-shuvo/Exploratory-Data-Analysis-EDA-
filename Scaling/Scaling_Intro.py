# Scaling is the process of transforming the range of values in a dataset to a common scale. This is often done to ensure that all features contribute equally to the model and to prevent features with larger scales from dominating those with smaller scales.

# There are several scaling techniques available, including:
# 1. Min-Max Scaling: This technique scales the data to a fixed range, usually [0, 1]. It is calculated using the formula:
# X_scaled = (X - X_min) / (X_max - X_min)

# 2. Standardization (Z-score normalization): This technique scales the data to have a mean of 0 and a standard deviation of 1. It is calculated using the formula:
# X_scaled = (X - mean) / standard_deviation


# 3. Robust Scaling: This technique scales the data using statistics that are robust to outliers, such as the median and interquartile range. It is calculated using the formula:
# X_scaled = (X - median) / IQR
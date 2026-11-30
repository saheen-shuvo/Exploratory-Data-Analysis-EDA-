# Outliers Handling using IQR (Inter Quartile Range) method

# import necessary libraries
import numpy as np
import pandas as pd

df = pd.read_csv('titanic.csv')  # Load your dataset

# Select features for outlier detection
X_train = df[['Age', 'Fare']]

# Calculate Q1 (25th percentile) and Q3 (75th percentile) for Age
Q1_age = np.percentile(X_train['Age'], 25)
Q3_age = np.percentile(X_train['Age'], 75)

# Calculate IQR for Age
IQR_age = Q3_age - Q1_age

# Define the lower and upper bounds for Age
lower_bound_age = Q1_age - 1.5 * IQR_age
upper_bound_age = Q3_age + 1.5 * IQR_age

# Identify outliers for Age
outliers_age = X_train[(X_train['Age'] < lower_bound_age) | (X_train['Age'] > upper_bound_age)]


# Calculate Q1 (25th percentile) and Q3 (75th percentile) for Fare
Q1_fare = np.percentile(X_train['Fare'], 25)
# Calculate Q3 (75th percentile) for Fare
Q3_fare = np.percentile(X_train['Fare'], 75)

# Calculate IQR for Fare
IQR_fare = Q3_fare - Q1_fare

# Define the lower and upper bounds for Fare
lower_bound_fare = Q1_fare - 1.5 * IQR_fare
# Define the upper bound for Fare
upper_bound_fare = Q3_fare + 1.5 * IQR_fare

# Identify outliers for Fare
outliers_fare = X_train[(X_train['Fare'] < lower_bound_fare) | (X_train['Fare'] > upper_bound_fare)]


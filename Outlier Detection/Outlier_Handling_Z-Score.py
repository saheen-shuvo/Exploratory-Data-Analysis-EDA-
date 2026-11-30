# Outlier Detection using Z-Score Method

# import necessary libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('titanic.csv')  # Load your dataset

X_train = df[['Age', 'Fare']]  # Select features for outlier detection

mean_of_age = np.mean(X_train['Age'])  # Calculate mean of Age
std_of_age = np.std(X_train['Age'])  # Calculate standard deviation of Age

mean_of_fare = np.mean(X_train['Fare'])  # Calculate mean of Fare
std_of_fare = np.std(X_train['Fare'])  # Calculate standard deviation of Fare

# Calculate Z-scores for Age
X_train['Z_Score_Age'] = (X_train['Age'] - mean_of_age) / std_of_age

# Calculate Z-scores for Fare
X_train['Z_Score_Fare'] = (X_train['Fare'] - mean_of_fare) / std_of_fare

# Outlier detection using Z-score method
threshold = 3  # Define a threshold for Z-score

# Identify outliers
outliers_age = X_train[abs(X_train['Z_Score_Age']) > threshold]
outliers_fare = X_train[abs(X_train['Z_Score_Fare']) > threshold]
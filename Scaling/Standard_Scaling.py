# Standard Scaling is a technique used to standardize the features of a dataset by removing the mean and scaling to unit variance. This is particularly useful for algorithms that assume the data is normally distributed or when features have different scales.

# The formula for standard scaling is:
# X_scaled = (X - mean) / standard_deviation

from sklearn.preprocessing import StandardScaler
from Encoding.Ordinal_Encoding import X_test, X_train

ss = StandardScaler()

ss.fit(X_train[['Age']])

X_train['Age'] = ss.transform(X_train[['Age']]).ravel()

X_test['Age'] = ss.transform(X_test[['Age']]).ravel()
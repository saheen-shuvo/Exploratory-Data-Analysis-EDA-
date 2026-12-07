# Robust Scaling is a preprocessing technique that scales features using statistics that are robust to outliers. It removes the median and scales the data according to the interquartile range (IQR). This makes it particularly useful for datasets with outliers, as it reduces their influence on the scaling process.

# The formula for Robust Scaling is:
# X_scaled = (X - X_median) / IQR

from sklearn.preprocessing import RobustScaler

from Encoding.Ordinal_Encoding import X_train

rs = RobustScaler()

rs.fit(X_train[['Fare']])

X_train[['Fare']] = rs.transform(X_train[['Fare']]).ravel()
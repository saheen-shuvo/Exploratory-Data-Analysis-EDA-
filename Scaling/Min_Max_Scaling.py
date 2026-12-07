# Min Max Scaling is a normalization technique that transforms features to a fixed range, usually [0, 1]. It is particularly useful when the features have different scales and you want to bring them to a common scale without distorting differences in the ranges of values.

# The formula for Min-Max Scaling is:
# X_scaled = (X - X_min) / (X_max - X_min) 

from sklearn.preprocessing import MinMaxScaler

from Encoding.Ordinal_Encoding import X_train

mms = MinMaxScaler()

mms.fit(X_train[['Fare']])

X_train[['Fare']] = mms.transform(X_train[['Fare']]).ravel()
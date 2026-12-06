# Label Encoding is a technique used to convert categorical data into numerical format. It assigns a unique integer to each category in the dataset. This is particularly useful for machine learning algorithms that require numerical input.

# Label encoding is suitable for ordinal categorical variables, where the order of categories matters. However, it may not be appropriate for nominal categorical variables, as it can introduce unintended ordinal relationships.

# It should be used only for Target variable and not for independent variables. For independent variables, one-hot encoding is preferred to avoid introducing ordinal relationships.

from sklearn.preprocessing import LabelEncoder


le = LabelEncoder()

le.fit(y_train) # type: ignore

y_train_array = le.transform(y_train) # type: ignore
y_test_array = le.transform(y_test) # type: ignore

y_train_encoded = pd.Series(y_train_array, index = y_train.index, name = y_train.name) # type: ignore
y_test_encoded = pd.Series(y_test_array, index = y_test.index, name = y_test.name) # type: ignore
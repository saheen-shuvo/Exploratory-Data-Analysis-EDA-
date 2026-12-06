# One hot Encoding

from turtle import pd

from sklearn.preprocessing import OneHotEncoder

from Encoding.Ordinal_Encoding import X_test, X_train

sex_ohe = OneHotEncoder(sparse_output=False).set_output(transform='pandas')

sex_ohe.fit(X_train[['Sex']])

X_train_encoded = sex_ohe.transform(X_train[['Sex']])
X_test_encoded = sex_ohe.transform(X_test[['Sex']])

X_train = pd.concat([X_train, X_train_encoded], axis=1)
X_test = pd.concat([X_test, X_test_encoded], axis=1)

X_train.drop('Sex', axis=1, inplace=True)
X_test.drop('Sex', axis=1, inplace=True)
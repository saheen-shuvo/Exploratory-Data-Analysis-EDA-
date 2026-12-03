# Ordinal Encoding

import pandas as pd
import numpy as np
from sklearn.preprocessing import OrdinalEncoder

X_train = pd.DataFrame({
    'Pclass': ['third', 'first', 'second', 'third', 'first']
})

X_test = pd.DataFrame({
    'Pclass': ['first', 'third', 'second', 'first', 'third']
})

pclass_encoder = OrdinalEncoder(categories=[['third', 'second', 'first']])

pclass_encoder.fit(X_train[['Pclass']]) 

X_train['EncodedPclass'] = pclass_encoder.transform(X_train[['Pclass']]).ravel()
X_test['EncodedPclass'] = pclass_encoder.transform(X_test[['Pclass']]).ravel()

# Output: Here, we have a training dataset (X_train) and a test dataset (X_test) containing the 'Pclass' feature. We create an instance of the OrdinalEncoder and specify the order of categories for 'Pclass'. We fit the encoder on the training data and then transform both the training and test datasets to obtain the encoded values. The encoded values are added as a new column 'EncodedPclass' in both datasets. where encoded values are assigned based on the order specified in the categories parameter. In this case, 'third' is encoded as 0, 'second' as 1, and 'first' as 2.
# Column Transformer is a class in scikit-learn that allows you to apply different preprocessing steps to different columns of your dataset. It is particularly useful when you have a mix of numerical and categorical features, as it enables you to specify different transformations for each type of feature.

# The ColumnTransformer class takes a list of tuples as input, where each tuple specifies the name of the transformer, the transformer object, and the columns to which it should be applied. It also allows you to specify how to handle any remaining columns that are not explicitly transformed.

from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
import numpy as np
from sklearn.preprocessing import MinMaxScaler, OneHotEncoder, OrdinalEncoder, RobustScaler, StandardScaler
from Encoding.Ordinal_Encoding import  X_test, X_train

imputer_transformer = ColumnTransformer(
    transformers=[
        ('age', SimpleImputer(missing_values=np.nan, strategy='mean'), ['Age']),
        ('fare', SimpleImputer(missing_values=np.nan, strategy='mean'), ['Fare']),
        ('embarked', SimpleImputer(missing_values=np.nan, strategy='most_frequent'), ['Embarked']),
    ],
    remainder='passthrough',
    verbose_feature_names_out=False
)

imputer_transformer.set_output(transform='pandas')

imputer_transformer.fit(X_train)

X_train = imputer_transformer.transform(X_train)

# encoding and scaling the features using ColumnTransformer

X_train['Cabin_Deck'] = X_train['Cabin'].astype(str).str[0]
X_test['Cabin_Deck'] = X_test['Cabin'].astype(str).str[0]

encoder_scaler = ColumnTransformer(
    transformers=[
        ('pclass', OrdinalEncoder(categories=[['third', 'second', 'first']]), ['Pclass']),
        ('embarked_sex', OneHotEncoder(sparse_output=False, drop='first'), ['Embarked', 'Sex', 'Cabin_Deck']),
        ('age_scaler', StandardScaler(), ['Age']),
        ('fare_scaler', MinMaxScaler(), ['Fare', 'Family_Size']),
    ],
    remainder='passthrough',
    verbose_feature_names_out=False
)

encoder_scaler.set_output(transform='pandas')

encoder_scaler.fit(X_train)

X_train = encoder_scaler.transform(X_train)
X_test = encoder_scaler.transform(X_test)

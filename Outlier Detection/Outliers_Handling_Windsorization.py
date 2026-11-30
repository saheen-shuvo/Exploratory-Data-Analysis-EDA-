# Windsorization: A statistical technique used to limit extreme values in the data to reduce the effect of possible outliers. It involves replacing extreme values with a specified percentile value. 

# For example, in a dataset of students' test scores, if most students scored between 70 and 90, but one student scored 30, that score of 30 would be considered an outlier. In Windsorization, we can replace the score of 30 with a specified percentile value, such as the 5th percentile score of the dataset.

import pandas as pd
import numpy as np

df = pd.read_csv('marks.csv')  # Load your dataset

x = 14
x = x / 100
min_range = df['Marks'].quantile(x)  # Calculate the lower percentile value
max_range = df['Marks'].quantile(1 - x)  # Calculate the upper percentile value

# Clipping the values in the 'Marks' column to the specified percentile range
df['Marks'] = np.clip(df['Marks'], min_range, max_range)

import pandas as pd
import requests
import io

url = 'https://www.cbp.gov/sites/default/files/2025-06/nationwide-encounters-fy22-fy25-may-state.csv'
response = requests.get(url, verify=False)
data = response.content
data = pd.read_csv(io.StringIO(data.decode('utf-8')))

# Check for missing values
print(data.isnull().sum())

# Fill or drop missing values as necessary
data.fillna(method='ffill', inplace=True)
# Descriptive statistics for numerical columns
print(data.describe())

# Count unique values in categorical columns
print(data['Component'].value_counts())
title_42_data = data[data['Title of Authority'] == 'Title 42']
title_8_data = data[data['Title of Authority'] == 'Title 8']
# Group by month grouping and count encounters
monthly_title_42 = title_42_data.groupby('Month (abbv)').size()
monthly_title_8 = title_8_data.groupby('Month (abbv)').size()

print(monthly_title_42)
print(monthal_title_8)

import matplotlib.pyplot as plt

# Plotting monthly encounter counts for Title 42 and Title 8
plt.figure(figsize=(10, 6))
plt.plot(monthly_title_42.index, monthly_title_42.values, label='Title 42')
plt.plot(monthly_title_8.index, monthly_title_8.values, label='Title 8')
plt.xlabel('Month Grouping')
plt.ylabel('Encounter Count')
plt.title('Monthly Encounter Counts for Title 42 and Title 8')
plt.legend()
plt.show()

# Calculate correlation matrix
corr_matrix = data.corr()

print(corr_matrix[['Title', 'Demographic']])

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# Prepare features and target variable
X = title_42_data[['Month Grouping', 'Demographic']]
y = title_42_data['Encounter Count']

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train a linear regression model
model = LinearRegression()
model.fit(X_train, y_train)

# Evaluate the model
print('R-squared:', model.score(X_test, y_test))
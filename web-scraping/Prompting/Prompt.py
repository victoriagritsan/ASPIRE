import pandas as pd
import requests
import io
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset (assuming it's in CSV format)
url = 'https://www.cbp.gov/sites/default/files/2025-06/nationwide-encounters-fy22-fy25-may-state.csv'
response = requests.get(url, verify=False)
data = response.content
df = pd.read_csv(io.StringIO(data.decode('utf-8')))

# Convert relevant columns to appropriate data types (e.g., dates, integers)
df['Fiscal Year'] = df['Fiscal Year'].str[:4]
month_dict = {
    'JAN': 1, 'FEB': 2, 'MAR': 3, 'APR': 4, 'MAY': 5, 'JUN': 6,
    'JUL': 7, 'AUG': 8, 'SEP': 9, 'OCT': 10, 'NOV': 11, 'DEC': 12
}
# Applies lambda function to each row, takes columns to get corresponding month, to_datetime: strings to datetime
df['Date'] = pd.to_datetime(df.apply(lambda row: f"{row['Fiscal Year']}-{month_dict[row['Month (abbv)']]}-01", axis=1))

# Sum encounter counts and reset index
df_grouped = df.groupby(['Date'])['Encounter Count'].sum().reset_index()
# Sorts dataframe by Dates column
df_grouped = df_grouped.sort_values(by='Date')

# Plot encounter counts by Fiscal Year
plt.figure(figsize=(10, 6))
sns.lineplot(data=df, x='Date', y='Encounter Count')
plt.title('Encounter Counts Over Fiscal Years')
plt.xlabel('Date')
plt.ylabel('Encounter Count')
plt.savefig('encountercountsplot.png')


# Plot encounter counts by citizenship for Title 42
title42_df = df[df['Title of Authority'] == 'Title 42']
citizenship_counts_title42 = title42_df['Citizenship'].value_counts()

# Plot encounter counts by citizenship for Title 8
title8_df = df[df['Title of Authority'] == 'Title 8']
citizenship_counts_title8 = title8_df['Citizenship'].value_counts()

# Plot encounter counts by citizenship for Title 42
plt.figure(figsize=(10, 6))
citizenship_counts_title42.plot(kind='bar')
plt.title('Encounter Counts by Citizenship for Title 42')
plt.xlabel('Citizenship')
plt.ylabel('Encounter Count')
plt.savefig('citizenship_title42.png')

# Plot encounter counts by citizenship for Title 8
plt.figure(figsize=(10, 6))
citizenship_counts_title8.plot(kind='bar')
plt.title('Encounter Counts by Citizenship for Title 8')
plt.xlabel('Citizenship')
plt.ylabel('Encounter Count')
plt.savefig('citizenship_title8.png')
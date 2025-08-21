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
# Create title 42 and title 8 encounter count columns
df_title42 = df[df['Title of Authority'] == 'Title 42']
df_title42 = df_title42.groupby('Fiscal Year')['Encounter Count'].sum().reset_index()
df_title42.columns = ['Fiscal Year', 'Encounter Count Title 42']

df_title8 = df[df['Title of Authority'] == 'Title 8']
df_title8 = df_title8.groupby('Fiscal Year')['Encounter Count'].sum().reset_index()
df_title8.columns = ['Fiscal Year', 'Encounter Count Title 8']

# Merge df with df_title42 and df_title8
df_merged = pd.merge(df_title42, df_title8, on='Fiscal Year')
df_merged = pd.merge(df_merged, df[['Fiscal Year', 'Date']], on='Fiscal Year')

# Trend analysis using rolling mean to smooth out short-term fluctuations
df_merged['Rolling Mean Title 42'] = df_merged['Encounter Count Title 42'].rolling(window=12).mean()
df_merged['Rolling Mean Title 8'] = df_merged['Encounter Count Title 8'].rolling(window=12).mean()

# Plot rolling mean encounter counts by Fiscal Year
plt.figure(figsize=(10, 6))
sns.lineplot(data=df_merged, x='Fiscal Year', y='Rolling Mean Title 42')
sns.lineplot(data=df_merged, x='Fiscal Year', y='Rolling Mean Title 8')
plt.title('Trend Analysis of Encounter Counts Over Fiscal Years')
plt.xlabel('Fiscal Year')
plt.ylabel('Encounter Count (Rolling Mean)')
plt.legend(['Title 42', 'Title 8'])
plt.savefig('trendanalysisplot.png')
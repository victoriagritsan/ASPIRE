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

title42_df = df[df['Title of Authority'] == 'Title 42']
for fiscal_year in title42_df['Fiscal Year'].unique():
    plt.figure(figsize=(10, 6))
    title42_df[title42_df['Fiscal Year'] == fiscal_year]['Demographic'].value_counts().plot(kind='bar')
    plt.title(f'Encounter Counts by Demographic Category for Title 42 in {fiscal_year}')
    plt.xlabel('Demographic Category')
    plt.ylabel('Encounter Count')
    plt.savefig('demographictitle42plot.png')

# Plot encounter counts by demographic category for Title 8
title8_df = df[df['Title of Authority'] == 'Title 8']
for fiscal_year in title8_df['Fiscal Year'].unique():
    plt.figure(figsize=(10, 6))
    title8_df[title8_df['Fiscal Year'] == fiscal_year]['Demographic'].value_counts().plot(kind='bar')
    plt.title(f'Encounter Counts by Demographic Category for Title 8 in {fiscal_year}')
    plt.xlabel('Demographic Category')
    plt.ylabel('Encounter Count')
    plt.savefig('demographictitle8plot.png')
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
# Pivot the data
df_pivoted = df.pivot_table(index=['Date'], columns='Title of Authority', values='Encounter Count', aggfunc='sum')
# Rename the columns
df_pivoted.columns = ['Encounter Count Title 8', 'Encounter Count Title 42']
# Now you can perform your analysis
correlation_title_42_title_8 = df_pivoted['Encounter Count Title 8'].corr(df_pivoted['Encounter Count Title 42'])
print(correlation_title_42_title_8)

plt.figure(figsize=(10, 6))
plt.scatter(df_pivoted['Encounter Count Title 8'], df_pivoted['Encounter Count Title 42'])
plt.xlabel('Encounter Count Title 8')
plt.ylabel('Encounter Count Title 42')
plt.title('Correlation between Encounter Count Title 8 and Encounter Count Title 42')
plt.savefig('correlationplot.png')
import requests
import pandas as pd
import io
import matplotlib.pyplot as plt
import numpy as np
url = 'https://www.cbp.gov/sites/default/files/2025-06/nationwide-encounters-fy22-fy25-may-state.csv'
response = requests.get(url, verify=False)
data = response.content
df = pd.read_csv(io.StringIO(data.decode('utf-8')))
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
event_dates = {
    # pd.to_datetime('2020-03-20'): 'Into Effect',
    # pd.to_datetime('2020-03-24'): 'Announcement',
    # pd.to_datetime('2020-04-30'): 'All Borders',
    # pd.to_datetime('2021-08-01'): 'End Announcement',
    pd.to_datetime('2022-04-01'): 'CDC Announcement',
    pd.to_datetime('2022-05-01'): 'Maintaining Title',
    pd.to_datetime('2022-05-25'): 'SCOTUS denies',
    pd.to_datetime('2023-05-16'): 'SCOTUS Accepts',
    pd.to_datetime('2023-05-11'): 'Expiration'
}
plt.figure(figsize=(10,6))
plt.plot(df_grouped['Date'], df_grouped['Encounter Count'])
plt.xticks(rotation=90)
# Iterating for the label of each event in the dictionary
for event_date, event_label in event_dates.items():
    # Vertical line at specified date
    plt.axvline(event_date, color='r', linestyle='--')
    # Labels to the plot, specifying coordinates
    plt.annotate(event_label, (event_date, df_grouped['Encounter Count'].max() * 0.9), rotation=90, ha='center')

plt.title('Encounter Counts Over Time')
plt.xlabel('Date')
plt.ylabel('Encounter Count')
plt.show()
plt.savefig('plot.png')

import statsmodels.api as sm
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import requests
import io
from statsmodels.tsa.stattools import adfuller
url = 'https://www.cbp.gov/sites/default/files/2025-06/nationwide-encounters-fy22-fy25-may-state.csv'
response = requests.get(url, verify=False)
data = response.content
df = pd.read_csv(io.StringIO(data.decode('utf-8')))
df['Date'] = df['Fiscal Year'].astype(str) + '-' + df['Month (abbv)'].astype(str)
df['Date'] = df['Date'].str.replace("(FYTD)", "").str.replace(" -", "-")
df['Date'] = pd.to_datetime(df['Date'], format='%Y-%b')
column_to_analyze = 'Encounter Count'
data_to_analyze = df[column_to_analyze]
plt.figure(figsize=(10, 6))
data_to_analyze.plot()
plt.title('Encounter Counts Over Time')
plt.xlabel('Time')
plt.ylabel('Count')
plt.show()

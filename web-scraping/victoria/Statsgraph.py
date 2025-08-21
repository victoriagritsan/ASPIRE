import requests
import pandas as pd
import io
import matplotlib.pyplot as plt
url = 'https://www.cbp.gov/sites/default/files/2025-06/nationwide-encounters-fy22-fy25-may-state.csv'
response = requests.get(url, verify=False)
data = response.content
df = pd.read_csv(io.StringIO(data.decode('utf-8')))
df['Fiscal Year'] = df['Fiscal Year'].str[:4]
month_dict = {
    'JAN': 1, 'FEB': 2, 'MAR': 3, 'APR': 4, 'MAY': 5, 'JUN': 6,
    'JUL': 7, 'AUG': 8, 'SEP': 9, 'OCT': 10, 'NOV': 11, 'DEC': 12
}
df['Date'] = pd.to_datetime(df.apply(lambda row: f"{row['Fiscal Year']}-{month_dict[row['Month (abbv)']]}-01", axis=1))
df_grouped = df.groupby(['Date', 'Title of Authority'])['Encounter Count'].sum().reset_index()
# Decomposition to find trend of seasonality
import statsmodels.tsa.api as smt
from statsmodels.tsa.seasonal import seasonal_decompose
# Decomposition on encounter count, trend and seasonality added, period of 7 time units
decomposition = seasonal_decompose(df_grouped['Encounter Count'], model='additive', period=7)
# Extract trend component from decomposition
trend = decomposition.trend
# Extract seasonality component
seasonal = decomposition.seasonal
# Extract residuals component
residual = decomposition.resid
plt.figure(figsize=(12,6))
# Original time series, 4*1 grid
plt.subplot(411)
plt.plot(df_grouped['Encounter Count'], label='Original')
plt.legend(loc='best')
# New subplot, trend component of time series over time
plt.subplot(412)
plt.plot(trend, label='Trend')
plt.legend(loc='best')
# Periodic fluctuations in the data
plt.subplot(413)
plt.plot(seasonal,label='Seasonality')
plt.legend(loc='best')
# Differences between the observed data and predicted
plt.subplot(414)
plt.plot(residual, label='Residuals')
plt.legend(loc='best')

plt.tight_layout()
plt.show()
plt.savefig('statsplot.png')


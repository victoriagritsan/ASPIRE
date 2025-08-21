# Standard Library
import requests
import json
import io

# Installed Library
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np


class Victoria:

    def __init__(self, urls):
        self.urls = urls

    def main(self):

        urls = self.urls

        # Get Data
        dfs = self.get_data(urls)

        # Data Preprocessing
        dfs = preprocess_data

        # Aggregate Encounter Counts
        encounter_counts = []
        for df in dfs:
            september_2023 = df[(df['Fiscal Year'] == '2023') & (df['Month (abbv)'] == 'SEP')]
            encounter_count_sum = september_2023['Encounter Count'].sum()
            encounter_counts.append(encounter_count_sum)

        # Plot
        self.plot()

        return self

    def get_data(self, url):
        # Hit each URL Endpoint and Create a list of DataFrames
        dfs = [
            pd.read_csv(io.StringIO(requests.get(url, verify=False).content.decode('utf-8')))
            for url in urls
        ]

        return dfs

    def preprocess_data(self, dfs):

        # Data Preprocessing
        common_dates = set()
        for df in dfs:
            # Data Cleaning
            df['Fiscal Year'] = df['Fiscal Year'].str.replace(' FYTD', '').str.replace(' FY term', '')
            df['Fiscal Year'] = df['Fiscal Year'].to_numeric(
                common_dates['Fiscal Year'].replace('[^\d]', '', regex=True))

            # Converts Columns to Strings
            year_months = df[['Fiscal Year', 'Month (abbv)']].astype(str).apply(tuple, axis=1)

            # Find the Common Dates
            common_dates = common_dates.union(year_months) if not common_dates else common_dates.intersection(
                year_months)

        # Create Common Date DF
        common_dates = pd.DataFrame(list(common_dates), columns=['Fiscal Year', 'Month (abbv)'])
        common_dates = common_dates.sort_values(by=['Fiscal Year', 'Month (abbv)'])

        return dfs

    def plot(self):
        # Plot
        plt.figure(figsize=(10, 6))
        plt.bar(range(len(encounter_counts)), encounter_counts)
        plt.title('Total Encounter Count for SEP 2023 by Dataset')
        plt.xlabel('Dataset Index')
        plt.ylabel('Total Encounter Count')
        plt.legend()

def run_cpb_data():
    # URL Endpoints
    cbp_urls = [
        'https://www.cbp.gov/sites/default/files/2024-11/nationwide-encounters-fy22-fy25-oct-state.csv',
        'https://www.cbp.gov/sites/default/files/2024-12/nationwide-encounters-fy22-fy25-nov-state.csv',
        'https://www.cbp.gov/sites/default/files/2025-01/nationwide-encounters-fy22-fy25-dec-state.csv',
        'https://www.cbp.gov/sites/default/files/2025-02/nationwide-encounters-fy22-fy25-jan-state_0.csv',
        'https://www.cbp.gov/sites/default/files/2025-03/nationwide-encounters-fy22-fy25-feb-state.csv',
        'https://www.cbp.gov/sites/default/files/2025-04/nationwide-encounters-fy22-fy25-mar-state.csv',
        'https://www.cbp.gov/sites/default/files/2025-05/nationwide-encounters-fy22-fy25-apr-state.csv',
        'https://www.cbp.gov/sites/default/files/2025-06/nationwide-encounters-fy22-fy25-may-state.csv',
        'https://www.cbp.gov/sites/default/files/2025-07/nationwide-encounters-fy22-fy25-jun-state.csv'
    ]

    vic  = Victoria(urls = cbp_urls)
    vic.main()


run_cpb_data()


import math

import matplotlib
import pandas
import datetime
import mathplotlib
import pandas as pd
import seaborn as sns
from matplotlib import pyplot as plt


def create_visualization(df):

    "visualization one"
    exec = ["Andrew Jassy", "Brian Olsavsky", "Matthew Garman", "Douglas Herrington", "David Zapolsky"]

    plot_df_stacked_bar = df[df['Name'].isin(exec)].copy()

    plot_df_stacked_bar = plot_df_stacked_bar.set_index('Name')[['Salary', 'Stock_Awards_Grant_Value',"All_other_compensation"]]

    plot_df_stacked_bar = plot_df_stacked_bar.sort_values(by='Salary', ascending=False)
    plot_df_stacked_bar = plot_df_stacked_bar.rename(columns={'Salary': 'Salary (USD)', 'Stock_Awards_Grant_Value': 'Stock Awards Grant Value (USD)', 'All_other_compensation': 'All Other Compensation (USD)'}, inplace=True)

    axis = plot_df_stacked_bar.plot.bar(kind = "bar", stacked=True, figsize=(12, 8), colormap = "virdis")
    axis.set_title("Executive Compensation Breakdown (2024)")
    axis.set_xlabel("Executive")
    axis.set_ylabel("Amount (USD)")
    axis.legend(loc='upper left')

    axis.get_yaxis().set_major_formatter(plt.FuncFormatter(lambda x, p: format(int(x), ',')))
    plt.tight_layout()
    plt.savefig("executive_compensation_breakdown.png")
    plt.close()

    "visualization two"
    director_df = df[df['Tenure_Years'] != "N/A"].copy()
    director_df["On_Audit_Committee"] = director_df["Committee_Membership"].str.contains("Audit", na = False)

    plt.style.use('seaborn-whitegrid')

    fig, ax = plt.subplots(figsize=(14, 10))
    scatter = sns.scatterplot(
        x="Tenure_Years",
        y="Unvested_Stock_Value_EOY2024",
        size = "Beneficial_Ownership",
        hue="On_Audit_Committee",
        data=director_df,
        sizes = (50,4000),
        alpha=0.8,
        palette={True: "orange", False: "blue"},
        ax=ax
    )

    for i, row in director_df.iterrows():
        ax.text(row['Tenure_Years'] + 0.3,  row['Unvested_Stock_Value_EOY2024'], row['Name'].split()[-1], fontsize=10)

    ax.set_yscale("log")
    ax.get_yaxis().set_major_formatter(plt.FuncFormatter(lambda x, p: format(int(x), ',')))
    ax.set_title("Director's Stock Value (2024)")
    ax.set_xlabel("Tenure (Years)")
    ax.set_ylabel("Stock Value (USD)")
    plt.tight_layout()
    plt.savefig("director_stock_value.png")
    plt.close()

def create_leader_analysis():
    leadership_data = [
        {'Name':"Jeffrey Bezos",'Role_Type':"Executive",'Title':'Founder and Executive Chair','Director_Since': '1994', 'Committees':[], 'Chair_of':[], 'Other_Boards':"None","Beneficial_Ownership":1021742026,'Unvested_RSUs':0},

        {'Name': "Andrew Jassy", 'Role_Type': "Executive", 'Title': 'President and CEO of Amazon',
         'Director_Since': 'July 2021', 'Committees': [], 'Chair_of': [], 'Other_Boards': "None",
         "Beneficial_Ownership": 2194288, 'Unvested_RSUs': 1250680},

        {'Name': "Keith Alexander", 'Role_Type': "Independent Director", 'Title': 'Director',
         'Director_Since': 'September 2020', 'Committees': ['Security'], 'Chair_of': ['Security'], 'Other_Boards': "None",
         "Beneficial_Ownership": 6465, 'Unvested_RSUs': 5210},

        {'Name': "Edith Cooper", 'Role_Type': "Independent Director", 'Title': 'Director',
         'Director_Since': 'September 2021', 'Committees': ['Leadership Development and Compensation'], 'Chair_of': ['Leadership Development and Compensation'],
         'Other_Boards': "PepsiCo",
         "Beneficial_Ownership": 6180, 'Unvested_RSUs': 6126},

        {'Name': "Jamie Gorelick", 'Role_Type': "Independent Director", 'Title': 'Director',
         'Director_Since': 'February 2016', 'Committees': ['Nominating and Corporate Governance'],
         'Chair_of': 'None',
         'Other_Boards': "VergiSign",
         "Beneficial_Ownership": 56018, 'Unvested_RSUs': 8031},

        {'Name': "Daniel Huttenlocher", 'Role_Type': "Independent Director", 'Title': 'Director',
         'Director_Since': 'September 2016', 'Committees': ['Leadership Development and Compensation', 'Security'],
         'Chair_of': ['Leadership Development and Compensation'],
         'Other_Boards': "Corning Incorporated",
         "Beneficial_Ownership": 24912, 'Unvested_RSUs': 2473},

        {'Name': "Andrew Ng", 'Role_Type': "Independent Director", 'Title': 'Director',
         'Director_Since': 'September 2021', 'Committees': ['Leadership Development and Compensation'],
         'Chair_of': [''],
         'Other_Boards': "Coursera",
         "Beneficial_Ownership": 0, 'Unvested_RSUs': 5962},

        {'Name': "Indra K. Nooyi", 'Role_Type': "Independent Director", 'Title': 'Director',
         'Director_Since': 'September 2021', 'Committees': ['Leadership Development and Compensation'],
         'Chair_of': ['Leadership Development and Compensation'],
         'Other_Boards': "Pepsico",
         "Beneficial_Ownership": 6465, 'Unvested_RSUs': 5210},

        {'Name': "Indra K. Nooyi", 'Role_Type': "Independent Director", 'Title': 'Director',
         'Director_Since': 'September 2021', 'Committees': ['Audit'],
         'Chair_of': ['Audit'],
         'Other_Boards': "Royal Phillips",
         "Beneficial_Ownership": 28580, 'Unvested_RSUs': 2120},

        {'Name': "Jonathan Rubenstein", 'Role_Type': "Independent Director", 'Title': 'Director',
         'Director_Since': 'September 2021', 'Committees': ['Leadership Development and Compensation'],
         'Chair_of': ['Leadership Development and Compensation'],
         'Other_Boards': "Pepsico",
         "Beneficial_Ownership": 6465, 'Unvested_RSUs': 5210},

        {'Name': "Brad Smith", 'Role_Type': "Independent Director", 'Title': 'Director',
         'Director_Since': 'September 2021', 'Committees': ['Nominating and Corporate Governance', 'Security'],
         'Chair_of': ['Nominating and Corporate Governance'],
         'Other_Boards': "Robinhood Markets",
         "Beneficial_Ownership": 17199, 'Unvested_RSUs': 5210},

        {'Name': "Patricia Stonesifer", 'Role_Type': "Independent Director", 'Title': 'Director',
         'Director_Since': 'February 1997', 'Committees': ['Nominating and Corporate Governance'],
         'Chair_of': [],
         'Other_Boards': "None",
         "Beneficial_Ownership": 51166, 'Unvested_RSUs': 2473},

        {'Name': "Wendell Weeks", 'Role_Type': "Independent Director", 'Title': 'Director',
         'Director_Since': 'February 2016', 'Committees': ['Audit'],
         'Chair_of': [],
         'Other_Boards': "Corning Incorporated",
         "Beneficial_Ownership": 44400, 'Unvested_RSUs': 7348},

        {'Name': "Brian Olsavsky", 'Role_Type': "Executive", 'Title': 'SVP and chief Financial Officer',
         "Beneficial_Ownership": 50564},

        {'Name': "Matthew Garman", 'Role_Type': "Executive", 'Title': 'CEO Amazon Web Services',
         "Beneficial_Ownership": 888},

        {'Name': "Douglas Herrington", 'Role_Type': "Executive", 'Title': 'CEO Worldwide Amazon Stores',
         "Beneficial_Ownership": 521057},

        {'Name': "David Zapolsky", 'Role_Type': "Executive", 'Title': 'SVP Chief Global Affairs & Legal Officer',
         "Beneficial_Ownership": 49950},

        {'Name': "Adam Selipsky", 'Role_Type': "Executive", 'Title': 'Former SEO of Amazon Web Services',
         "Beneficial_Ownership": 146007},
    ]

    compensation_data = {
        'Andrew Jassy':{'Salary':365000,'Other_Comp':1231889,'Total_Comp':2194288, "Vested_Value": 38475495, "Unvested_Value": 274386685},

        'Jeffrey Bezos': {'Salary': 81840, 'Other_Comp': 1600000, 'Total_Comp': 1681840, "Vested_Value": 0,
                         "Unvested_Value": 0},

        'Brian Olsavsky': {'Salary': 365000, 'Other_Comp': 6900, 'Total_Comp': 25717606, "Vested_Value": 11032256,
                         "Unvested_Value": 60377225},

        'Matthew Garman': {'Salary': 365000, 'Other_Comp': 6900, 'Total_Comp': 25717606, "Vested_Value": 11032256,
                           "Unvested_Value": 60377225},

        'Brian Olsavsky': {'Salary': 358750, 'Other_Comp': 25525, 'Total_Comp': 33180619, "Vested_Value": 11527695,
                           "Unvested_Value": 76624371},

        'Brian Olsavsky': {'Salary': 358750, 'Other_Comp': 25525, 'Total_Comp': 33180619, "Vested_Value": 11527695,
                           "Unvested_Value": 76624371},

        'Douglas Herrington': {'Salary': 365000, 'Other_Comp': 21435, 'Total_Comp': 34193958, "Vested_Value": 21992827,
                           "Unvested_Value": 99980850},

        'Douglas Herrington': {'Salary': 365000, 'Other_Comp': 21435, 'Total_Comp': 34193958, "Vested_Value": 21992827,
                               "Unvested_Value": 99980850},

        'David Zapolsky': {'Salary': 365000, 'Other_Comp': 6900, 'Total_Comp': 25717606, "Vested_Value": 11032256,
                               "Unvested_Value": 60377225},

        'Adam Selipsky': {'Salary': 181682, 'Other_Comp': 364449, 'Total_Comp': 34284148, "Vested_Value": 11037520,
                           "Unvested_Value": 0},
    }

    processed_records = []
    stock_price_eoy_2024 = 219.39
    reference_date = datetime.datetime(2024, 1, 1)

    for person in leadership_data:
        record = person.copy()

        if 'Director_Since' in record:
            try:
                start_date = datetime.strptime(record['Director_Since'], '%B %Y')
                tenure = (reference_date - start_date).days / 365.25
                record['Tenure_Years'] = round(tenure, 1)
            except(ValueError,TypeError):
                record['Tenure_Years'] = "N/A"
            else:
                record['Tenure_Years'] = 'N/A'

        if 'Committees' in record and record['Committees']:
            committees = []
            for committee in record['Committees']:
                if committee in record.get('Chair_of',[]):
                    committees.append(f"{committee} (Chair)")
                else:
                    committees.append(committee)
                record['Committee_Membership'] = ', '.join(committees)
            else:
                record['Committee_Membership'] = "None"

            record['Other_Current_Public_Boards'] = record.get('Other_Boards', "N/A")

            if record['Name'] in compensation_data:
                comp = compensation_data[record['Name']]
                record['2024_Realized_Compensation'] = comp['Salary'] + comp["Other_Comp"] + comp["Vested_Value"]
                ownership = record['Beneficial_Ownership']
                if ownership > 0:
                    record['Compensation_vs_Ownership_Ratio'] = comp['Total_Comp'] / ownership
                else:
                    record['Compensation_vs_Ownership_Ratio'] = float('inf')
                    record['Unvested_Stock_Value_EOY2024'] = comp['Unvested_Value']
                    record['Salary'] = comp.get('Salary', 0)
                    record['Al_Other_Compensation'] = comp.get('Other_Comp', 0)
                    record['Stock_Awards_Grant_Value'] = comp.get('Total_Comp', 0) - record['Salary'] - record['Al_Other_Compensation']
                    record['Unvested_Stock_Value_EOY2024'] = comp['Unvested_Value']
                    record['Salary'] = comp.get('Salary', 0)
                    record['Al_Other_Compensation'] = comp.get('Other_Comp', 0)
                    record['Stock_Awards_Grant_Value'] = comp.get('Total_Comp', 0) - record['Salary'] - record['Al_Other_Compensation']
            else:
                record['2024_Realized_Compensation'] = 'N/A'
                record['Compensation_vs_Ownership_Ratio'] = 'N/A'
                record['Unvested_Stock_Value_EOY2024'] = record.get('Unvested_RSUs', 0) * stock_price_eoy_2024
                record['Al_Other_Compensation'] = 0
                record['Salary'] = 0
                record['Stock_Awards_Grant_Value'] = 0

            processed_records.append(record)

        df = pandas.DataFrame(processed_records)

        final_columns = ['Name',
                         'Role_Type',
                         'Title',
                         'Tenure_Years',
                         'Committee_Membership',
                         'Other_Current_Public_Boards',
                         '2024_Realized_Compensation',
                         'Compensation_vs_Ownership_Ratio',
                         'Unvested_Stock_Value_EOY2024',
                         'Salary', 'Al_Other_Compensation',
                         'Stock_Awards_Grant_Value',
                         'Beneficial_Ownership',
                         'Unvested_RSUs']

        df = df[final_columns]
        df.to_csv("amazon_leadership_analysis.csv", index=False)

        independent_directors_df = df[df['Role_Type'] == "Independent Director"].copy()
        independent_directors_df['Tenure_Years'] = pd.to_numeric(independent_directors_df['Tenure_Years'],errors = 'coerce')
        avg_tenure = independent_directors_df['Tenure_Years'].mean()
        median_tenure = independent_directors_df['Tenure_Years'].median()

        on_audit_count = independent_directors_df['Committee_Membership'].str.contains("Audit", na = False).sum
        total_independent = len(independent_directors_df)
        audit_percent = (on_audit_count / total_independent)*100 if total_independent > 0 else 0

        max_unvested_rsu = 0
        director_with_max_unvested_rsu = ""

        for person in leadership_data:
            if person.get('Role_Type') == 'Independent Director':
                if person.get('Unvested_RSUs', 0) > max_unvested_rsu:
                    max_unvested_rsu = person['Unvested_RSUs']
                    director_with_max_unvested_rsu = person['Name']
    return df

if __name__ == "__main__":
    main_df = create_leader_analysis()
    create_visualization(main_df)
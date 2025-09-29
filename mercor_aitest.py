import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from datetime import datetime


def perform_leadership_analysis():
    """
    Performs a detailed analysis of Amazon's Board of Directors and NEOs
    based on the 2025 proxy statement.
    """
    # Data extracted from the 2025 Amazon Proxy Statement
    leadership_data = [
        {'name': 'Jeffrey P. Bezos', 'title': 'Founder and Executive Chair', 'role_type': 'Executive',
         'director_since': '1994-07-01', 'committees': 'None', 'other_boards': 'None', 'shares_owned': 1021742026,
         'unvested_rsu_count': 0, 'unvested_value_eoy_2024': 0, 'salary_2024': 81840, 'all_other_comp_2024': 1600000,
         'stock_awards_sct_2024': 0, 'vested_value_2024': 0},
        {'name': 'Andrew R. Jassy', 'title': 'President and CEO', 'role_type': 'Executive',
         'director_since': '2021-07-01', 'committees': 'None', 'other_boards': 'None', 'shares_owned': 2194288,
         'unvested_rsu_count': 1250680, 'unvested_value_eoy_2024': 274386685, 'salary_2024': 365000,
         'all_other_comp_2024': 1231889, 'stock_awards_sct_2024': 0, 'vested_value_2024': 38475495},
        {'name': 'Keith B. Alexander', 'title': 'Director', 'role_type': 'Independent Director',
         'director_since': '2020-09-01', 'committees': 'Security (Chair)', 'other_boards': 'None', 'shares_owned': 6465,
         'unvested_rsu_count': 5210, 'unvested_value_eoy_2024': None, 'salary_2024': None, 'all_other_comp_2024': None,
         'stock_awards_sct_2024': None, 'vested_value_2024': None},
        {'name': 'Edith W. Cooper', 'title': 'Director', 'role_type': 'Independent Director',
         'director_since': '2021-09-01', 'committees': 'Leadership Development and Compensation (Chair)',
         'other_boards': 'PepsiCo, Inc.', 'shares_owned': 6180, 'unvested_rsu_count': 6126,
         'unvested_value_eoy_2024': None, 'salary_2024': None, 'all_other_comp_2024': None,
         'stock_awards_sct_2024': None, 'vested_value_2024': None},
        {'name': 'Jamie S. Gorelick', 'title': 'Lead Independent Director', 'role_type': 'Independent Director',
         'director_since': '2012-02-01', 'committees': 'Nominating and Corporate Governance',
         'other_boards': 'VeriSign, Inc.', 'shares_owned': 56018, 'unvested_rsu_count': 8031,
         'unvested_value_eoy_2024': None, 'salary_2024': None, 'all_other_comp_2024': None,
         'stock_awards_sct_2024': None, 'vested_value_2024': None},
        {'name': 'Daniel P. Huttenlocher', 'title': 'Director', 'role_type': 'Independent Director',
         'director_since': '2016-09-01', 'committees': 'Leadership Development and Compensation, Security',
         'other_boards': 'Corning Incorporated', 'shares_owned': 24912, 'unvested_rsu_count': 2473,
         'unvested_value_eoy_2024': None, 'salary_2024': None, 'all_other_comp_2024': None,
         'stock_awards_sct_2024': None, 'vested_value_2024': None},
        {'name': 'Andrew Y. Ng', 'title': 'Director', 'role_type': 'Independent Director',
         'director_since': '2024-04-01', 'committees': 'Leadership Development and Compensation',
         'other_boards': 'Coursera, Inc.', 'shares_owned': 0, 'unvested_rsu_count': 5952,
         'unvested_value_eoy_2024': None, 'salary_2024': None, 'all_other_comp_2024': None,
         'stock_awards_sct_2024': None, 'vested_value_2024': None},
        {'name': 'Indra K. Nooyi', 'title': 'Director', 'role_type': 'Independent Director',
         'director_since': '2019-02-01', 'committees': 'Audit (Chair)', 'other_boards': 'Royal Philips',
         'shares_owned': 28580, 'unvested_rsu_count': 2120, 'unvested_value_eoy_2024': None, 'salary_2024': None,
         'all_other_comp_2024': None, 'stock_awards_sct_2024': None, 'vested_value_2024': None},
        {'name': 'Jonathan J. Rubinstein', 'title': 'Director', 'role_type': 'Independent Director',
         'director_since': '2010-12-01', 'committees': 'Nominating and Corporate Governance (Chair), Security',
         'other_boards': 'Robinhood Markets, Inc.', 'shares_owned': 88203, 'unvested_rsu_count': 2473,
         'unvested_value_eoy_2024': None, 'salary_2024': None, 'all_other_comp_2024': None,
         'stock_awards_sct_2024': None, 'vested_value_2024': None},
        {'name': 'Brad D. Smith', 'title': 'Director', 'role_type': 'Independent Director',
         'director_since': '2023-09-01', 'committees': 'Audit', 'other_boards': 'Humana Inc., JPMorgan Chase & Co.',
         'shares_owned': 17199, 'unvested_rsu_count': 5210, 'unvested_value_eoy_2024': None, 'salary_2024': None,
         'all_other_comp_2024': None, 'stock_awards_sct_2024': None, 'vested_value_2024': None},
        {'name': 'Patricia Q. Stonesifer', 'title': 'Director', 'role_type': 'Independent Director',
         'director_since': '1997-02-01', 'committees': 'Nominating and Corporate Governance', 'other_boards': 'None',
         'shares_owned': 51166, 'unvested_rsu_count': 2473, 'unvested_value_eoy_2024': None, 'salary_2024': None,
         'all_other_comp_2024': None, 'stock_awards_sct_2024': None, 'vested_value_2024': None},
        {'name': 'Wendell P. Weeks', 'title': 'Director', 'role_type': 'Independent Director',
         'director_since': '2016-02-01', 'committees': 'Audit', 'other_boards': 'Corning Incorporated',
         'shares_owned': 44400, 'unvested_rsu_count': 7348, 'unvested_value_eoy_2024': None, 'salary_2024': None,
         'all_other_comp_2024': None, 'stock_awards_sct_2024': None, 'vested_value_2024': None},
        {'name': 'Brian T. Olsavsky', 'title': 'SVP and Chief Financial Officer', 'role_type': 'Executive',
         'director_since': None, 'committees': 'N/A', 'other_boards': 'N/A', 'shares_owned': 50564,
         'unvested_rsu_count': 275205, 'unvested_value_eoy_2024': 60377225, 'salary_2024': 365000,
         'all_other_comp_2024': 6900, 'stock_awards_sct_2024': 25345706, 'vested_value_2024': 11032256},
        {'name': 'Matthew S. Garman', 'title': 'CEO Amazon Web Services', 'role_type': 'Executive',
         'director_since': None, 'committees': 'N/A', 'other_boards': 'N/A', 'shares_owned': 888,
         'unvested_rsu_count': 349261, 'unvested_value_eoy_2024': 76624371, 'salary_2024': 358750,
         'all_other_comp_2024': 25525, 'stock_awards_sct_2024': 32796343, 'vested_value_2024': 11527695},
        {'name': 'Douglas J. Herrington', 'title': 'CEO Worldwide Amazon Stores', 'role_type': 'Executive',
         'director_since': None, 'committees': 'N/A', 'other_boards': 'N/A', 'shares_owned': 521057,
         'unvested_rsu_count': 455722, 'unvested_value_eoy_2024': 99980850, 'salary_2024': 365000,
         'all_other_comp_2024': 21435, 'stock_awards_sct_2024': 33807522, 'vested_value_2024': 21992827},
        {'name': 'David A. Zapolsky', 'title': 'SVP, Chief Global Affairs & Legal Officer', 'role_type': 'Executive',
         'director_since': None, 'committees': 'N/A', 'other_boards': 'N/A', 'shares_owned': 49950,
         'unvested_rsu_count': 275205, 'unvested_value_eoy_2024': 60377225, 'salary_2024': 365000,
         'all_other_comp_2024': 6900, 'stock_awards_sct_2024': 25345706, 'vested_value_2024': 11032256},
        {'name': 'Adam N. Selipsky', 'title': 'Former CEO Amazon Web Services', 'role_type': 'Executive',
         'director_since': None, 'committees': 'N/A', 'other_boards': 'N/A', 'shares_owned': 146007,
         'unvested_rsu_count': 0, 'unvested_value_eoy_2024': 0, 'salary_2024': 181682, 'all_other_comp_2024': 364449,
         'stock_awards_sct_2024': 33738017, 'vested_value_2024': 11037520},
    ]

    df = pd.DataFrame(leadership_data)

    # --- Column Calculations ---
    # Tenure_Years for Directors
    end_date = datetime(2025, 4, 30)
    df['director_since_dt'] = pd.to_datetime(df['director_since'])
    df['Tenure_Years'] = df['director_since_dt'].apply(
        lambda x: int((end_date - x).days / 365.25) if pd.notnull(x) else 'N/A'
    )

    # 2024_realized_compensation for Executives
    df['2024_realized_compensation'] = df['salary_2024'] + df['all_other_comp_2024'] + df['vested_value_2024']
    df.loc[df['role_type'] != 'Executive', '2024_realized_compensation'] = 'N/A'

    # Compensation_vs_Ownership_Ratio for Executives
    df['shares_owned_numeric'] = pd.to_numeric(df['shares_owned'], errors='coerce').replace(0, np.nan)
    df['realized_comp_numeric'] = pd.to_numeric(df['2024_realized_compensation'], errors='coerce')
    df['Compensation_vs_Ownership_Ratio'] = (df['realized_comp_numeric'] / df['shares_owned_numeric']).round(2)
    df.loc[df['role_type'] != 'Executive', 'Compensation_vs_Ownership_Ratio'] = 'N/A'

    # Unvested_Stock_Value_EOY2024 for Independent Directors
    eoy_stock_price = 219.39
    is_director = df['role_type'] == 'Independent Director'
    df.loc[is_director, 'Unvested_Stock_Value_EOY2024'] = df.loc[is_director, 'unvested_rsu_count'] * eoy_stock_price
    # Ensure NEO values are kept
    df['Unvested_Stock_Value_EOY2024'] = pd.to_numeric(df['unvested_value_eoy_2024'], errors='coerce')
    df.loc[is_director, 'Unvested_Stock_Value_EOY2024'] = df.loc[is_director, 'unvested_rsu_count'] * eoy_stock_price

    # --- Final CSV Formatting ---
    output_columns = [
        'name', 'role_type', 'Committee_Memberships', 'Tenure_Years',
        '2024_realized_compensation', 'Compensation_vs_Ownership_Ratio',
        'Unvested_Stock_Value_EOY2024', 'Other_Current_Public_boards'
    ]
    # Rename columns for final output
    df.rename(columns={'committees': 'Committee_Memberships', 'other_boards': 'Other_Current_Public_boards'}, inplace=True)

    final_df = df[output_columns].copy()
    final_df.set_index('name', inplace=True)

    # Save to CSV
    final_df.to_csv('amazon_leadership_analysis.csv')

    # --- Generate Visualizations ---

    # 1. Stacked Bar Chart for NEO Compensation
    neo_comp_df = df[
        (df['role_type'] == 'Executive') &
        (~df['name'].isin(['Jeffrey P. Bezos', 'Adam N. Selipsky']))
        ][['name', 'salary_2024', 'stock_awards_sct_2024', 'all_other_comp_2024']].set_index('name')

    neo_comp_df.rename(columns={
        'salary_2024': 'Salary',
        'stock_awards_sct_2024': 'Stock Awards (Grant Date Value)',
        'all_other_comp_2024': 'All Other Compensation'
    }, inplace=True)

    fig1, ax1 = plt.subplots(figsize=(12, 8))
    neo_comp_df.plot(kind='bar', stacked=True, ax=ax1, colormap='viridis')
    ax1.set_title('2024 NEO Compensation Breakdown', fontsize=16)
    ax1.set_ylabel('Compensation (in tens of millions USD)', fontsize=12)
    ax1.set_xlabel('Executive', fontsize=12)
    ax1.tick_params(axis='x', rotation=45)
    ax1.get_yaxis().set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x / 1_000_000:.1f}M'))
    plt.tight_layout()
    plt.savefig('neo_compensation_breakdown.png')
    plt.close(fig1)

    # 2. Scatter Plot for Board of Directors
    board_df = df[df['director_since'].notna()].copy()
    board_df['last_name'] = board_df['name'].apply(lambda x: x.split()[-1])
    board_df['is_audit'] = board_df['Committee_Memberships'].str.contains('Audit')

    # Scale size using log to handle the extreme outlier (Bezos)
    board_df['size'] = np.log1p(board_df['shares_owned']) * 50

    fig2, ax2 = plt.subplots(figsize=(14, 9))
    scatter = sns.scatterplot(
        data=board_df,
        x='Tenure_Years',
        y='Unvested_Stock_Value_EOY2024',
        hue='is_audit',
        size='size',
        sizes=(50, 5000),
        palette={True: 'red', False: 'skyblue'},
        ax=ax2,
        legend='auto'
    )

    # Add labels to points
    for i, row in board_df.iterrows():
        ax2.text(row['Tenure_Years'] + 0.3, row['Unvested_Stock_Value_EOY2024'], row['last_name'],
                 fontdict={'size': 9, 'color': 'black'})

    ax2.set_title('Board of Directors: Tenure vs. Unvested Stock Value (EOY 2024)', fontsize=16)
    ax2.set_xlabel('Tenure (Years)', fontsize=12)
    ax2.set_ylabel('Unvested Stock Value ($)', fontsize=12)
    ax2.get_yaxis().set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x / 1_000_000:.1f}M'))

    # Customize legend
    handles, labels = scatter.get_legend_handles_labels()
    legend_labels = ['Not on Audit Committee', 'Audit Committee Member']
    ax2.legend(handles=[handles[1], handles[2]], labels=legend_labels, title='Committee Role', loc='upper left')

    plt.grid(True, which='both', linestyle='--', linewidth=0.5)
    plt.tight_layout()
    plt.savefig('tenure_vs_unvested_stock.png')
    plt.close(fig2)


if __name__ == '__main__':
    perform_leadership_analysis()

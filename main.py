import pandas as pd
import numpy as np

#Read the CSV file into a DataFrame
bank_marketing_df = pd.read_csv('data\\input\\bank_marketing.csv')

#Replace Job's value having . with _
bank_marketing_df['job'] = bank_marketing_df['job'].str.replace('.', '_')

#Replace eductaion 's value having . with _ and unknown with np.NaN
bank_marketing_df['education'] = bank_marketing_df['education'].str.replace('.', '_')
bank_marketing_df['education'] = bank_marketing_df['education'].replace('unknown', np.nan)

#Replace credit_default to boolean for yes to 1 and no to 0
bank_marketing_df['credit_default'] = bank_marketing_df['credit_default'].map({'yes': 1, 'no': 0})

#Replace mortage to boolean for yes to 1 and no to 0
bank_marketing_df['mortgage'] = bank_marketing_df['mortgage'].map({'yes': 1, 'no': 0})

client_df = pd.DataFrame()
client_df = bank_marketing_df[['client_id', 'age', 'job', 'marital', 'education', 'credit_default', 'mortgage']]
client_df.to_csv('data\\output\\client_data.csv', index=False)

#Replace previous_outcome to boolean for success to 1 and failure to 0
bank_marketing_df['previous_outcome'] = bank_marketing_df['previous_outcome'].map({'success': 1, 'failure': 0})

#Replace campaign_outcome to boolean for yes to 1 and no to 0
bank_marketing_df['campaign_outcome'] = bank_marketing_df['campaign_outcome'].map({'yes': 1, 'no': 0})

#Create a new column last_contact_date
# 1. Create the year column
bank_marketing_df['year'] = 2022

month_map = {
    'jan': 1, 'feb': 2, 'mar': 3, 'apr': 4,
    'may': 5, 'jun': 6, 'jul': 7, 'aug': 8,
    'sep': 9, 'oct': 10, 'nov': 11, 'dec': 12
}

bank_marketing_df['month'] = bank_marketing_df['month'].str.lower().map(month_map)
bank_marketing_df['date'] = pd.to_datetime(bank_marketing_df[['year', 'month', 'day']], errors='coerce')

# Optional: Convert explicitly to a YYYY-MM-DD text string
bank_marketing_df['last_contact_date'] = bank_marketing_df['date'].dt.strftime('%Y-%m-%d')

campaign_df = pd.DataFrame()
campaign_df = bank_marketing_df[['client_id', 'number_contacts', 'contact_duration', 'previous_campaign_contacts', 'previous_outcome', 'campaign_outcome', 'last_contact_date']]
campaign_df.to_csv('data\\output\\campaign.csv', index=False)

economics_df = pd.DataFrame()
economics_df = bank_marketing_df[['client_id', 'cons_price_idx', 'euribor_three_months']]
economics_df.to_csv('data\\output\\economics.csv', index=False)
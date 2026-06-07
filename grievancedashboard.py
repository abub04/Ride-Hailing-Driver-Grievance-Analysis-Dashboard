import pandas as pd

print("--- Data Loading ---")

df = pd.read_csv('indian_ride_hailing_services_analysis.csv')

print("\nTotal Rows & Columns:", df.shape)

print("\n--- Missing Values Check ---")

print(df.isnull().sum())

print("\n--- Cleaning Data ---")

df_cleaned = df.dropna() 


df_cleaned.to_csv('cleaned_data.csv', index=False)
print("\nData Cleaned and saved as 'cleaned_data.csv' successfully! 🎉")
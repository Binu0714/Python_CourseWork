import pandas as pd
import numpy as np

# convert ? to NaN
df = pd.read_csv('./data/diabetic_data.csv', na_values='?')

print("---------- Full Schema Audit ----------")

# A. Visual Audit: View the first 5 rows
print("\n--- [Audit: .head()] First 5 Records ---")
print(df.head())

# B. Structural Audit: Check data types and non-null counts
print("\n--- [Audit: .info()] Data Types & Memory Usage ---")
df.info()

# C. Statistical Audit: Summary of numerical features
print("\n--- [Audit: .describe()] Numerical Distribution ---")
print(df.describe())

print(list(df.columns))

# total columns
print(f"\nTotal Features: {len(df.columns)}")

# Identification of IDs reading as integers
id_cols = ['admission_type_id', 'discharge_disposition_id', 'admission_source_id', 'encounter_id', 'patient_nbr']

print("\n--- [Audit: Incorrect Data Types] ---")
for col in id_cols:
    current_type = df[col].dtype
    print(f"Column '{col}' is currently '{current_type}'. (NEEDS CONVERSION TO OBJECT/CATEGORY)")

# List of the 22 medication columns excluding Insulin
oral_med_cohort = [
    'metformin', 'repaglinide', 'nateglinide', 'chlorpropamide', 'glimepiride', 
    'acetohexamide', 'glipizide', 'glyburide', 'tolbutamide', 'pioglitazone', 
    'rosiglitazone', 'acarbose', 'miglitol', 'troglitazone', 'tolazamide', 
    'examide', 'citoglipton', 'glyburide-metformin', 'glipizide-metformin', 
    'glimepiride-pioglitazone', 'metformin-rosiglitazone', 'metformin-pioglitazone'
]

print("\n--- [Audit: Medication Cohort] ---")

print(f"Identified {len(oral_med_cohort)} oral medication columns.")

print("Missing weight values:", df['weight'].isnull().sum())

total_rows = len(df)
print("Total rows in DataFrame:", total_rows)

# count missing weight values
missing_weight_columns = df['weight'].isnull().sum()

missing_weight_percentage = (missing_weight_columns / total_rows) * 100
print(f"Percentage of missing 'weight' values: {missing_weight_percentage:.2f}%")

if missing_weight_percentage > 90:
    df = df.drop(columns=['weight'])
    print("'weight' column dropped due to high percentage of missing values.")
else:
    print("'weight' column retained.")

df.to_csv('./data/diabetic_data_cleaned.csv', index=False)

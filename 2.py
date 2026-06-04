import pandas as pd

df = pd.read_csv("student_dataset_10000_rows.csv")

print("=" * 50)
print("TASK 2 : DATA CLEANING & PREPROCESSING")
print("=" * 50)

print("Before Cleaning:", df.shape)

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Remove duplicates
df = df.drop_duplicates()

# Fill missing values
for col in df.columns:
    if pd.api.types.is_numeric_dtype(df[col]):
        df[col] = df[col].fillna(df[col].mean())
    else:
        df[col] = df[col].fillna("Unknown")

print("\nAfter Cleaning:", df.shape)

print("\nRemaining Missing Values:")
print(df.isnull().sum())

df.to_csv("cleaned_student_dataset.csv", index=False)

print("\nDataset Cleaned Successfully")
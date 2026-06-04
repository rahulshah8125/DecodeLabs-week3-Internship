import pandas as pd

df = pd.read_csv("student_dataset_10000_rows.csv")

print("=" * 50)
print("TASK 3 : EXPLORATORY DATA ANALYSIS (EDA)")
print("=" * 50)

print(df.describe())

print("\nAverage Study Hours:")
print(df["study_hours"].mean())

print("\nAverage Attendance:")
print(df["attendance"].mean())

print("\nAverage Exam Score:")
print(df["exam_score"].mean())

print("\nPlacement Status Count:")
print(df["placement_status"].value_counts())

print("\nHighest Exam Score:")
print(df["exam_score"].max())

print("\nLowest Exam Score:")
print(df["exam_score"].min())
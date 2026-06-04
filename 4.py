import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("student_dataset_10000_rows.csv")

print("=" * 50)
print("TASK 4 : DATA VISUALIZATION")
print("=" * 50)

# Study Hours Distribution
plt.figure(figsize=(8,5))
plt.hist(df["study_hours"], bins=10)
plt.title("Study Hours Distribution")
plt.xlabel("Study Hours")
plt.ylabel("Students")
plt.show()

# Attendance Distribution
plt.figure(figsize=(8,5))
plt.hist(df["attendance"], bins=10)
plt.title("Attendance Distribution")
plt.xlabel("Attendance")
plt.ylabel("Students")
plt.show()

# Placement Status
df["placement_status"].value_counts().plot(kind="pie", autopct="%1.1f%%")
plt.title("Placement Status")
plt.ylabel("")
plt.show()

# Study Hours vs Exam Score
plt.figure(figsize=(8,5))
plt.scatter(df["study_hours"], df["exam_score"])
plt.title("Study Hours vs Exam Score")
plt.xlabel("Study Hours")
plt.ylabel("Exam Score")
plt.show()
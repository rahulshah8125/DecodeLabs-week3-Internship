from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import pandas as pd

df = pd.read_csv("student_dataset_10000_rows.csv")

print("=" * 50)
print("TASK 5 : Predictive Model")
print("=" * 50)


df["placement_status"] = df["placement_status"].map(
    {"Placed":1, "Not Placed":0}
)

X = df.drop("placement_status", axis=1)
y = df["placement_status"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestClassifier()
model.fit(X_train, y_train)

pred = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, pred))
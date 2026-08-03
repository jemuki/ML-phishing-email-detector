import pandas as pd

df = pd.read_csv("datasets/mydata.csv")

print("\nTotal Rows:")
print(len(df))

print("\nLabels:")
print(df["label"].value_counts())

print("\nPhishing Types:")
print(df["phishing_type"].value_counts())

print("\nSeverity:")
print(df["severity"].value_counts())
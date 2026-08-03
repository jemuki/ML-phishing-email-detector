import pandas as pd

df = pd.read_csv("datasets/mydata.csv")

legitimate = df[df["label"] == 0]

print(
    legitimate["text"]
    .sample(10)
    .to_string(index=False)
)
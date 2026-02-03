from sklearn.datasets import fetch_california_housing
import pandas as pd
from sklearn.model_selection import train_test_split

# Load dataset
data = fetch_california_housing(as_frame=True)
df = data.frame

# Rename target column
df.rename(columns={"MedHouseVal": "price"}, inplace=True)

# Split dataset
train_df, batch_df = train_test_split(
    df,
    test_size=0.2,
    random_state=42
)

# Save training data (features + target)
train_df.to_csv("data/train.csv", index=False)

# Save batch input data (features only)
batch_df.drop(columns=["price"]).to_csv(
    "data/batch_input.csv",
    index=False
)

print("✅ Dataset created successfully")


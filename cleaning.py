import pandas as pd

# Load dataset
df = pd.read_csv("webscrap/amazon_laptops_final.csv")

# Drop rows where processor, RAM, or storage are null
df_cleaned = df.dropna(subset=['brand','processor', 'RAM', 'storage'])

# Check shape after cleaning
print("Before cleaning:", df.shape)
print("After cleaning:", df_cleaned.shape)

# Preview cleaned dataset
print(df_cleaned.head())
df_cleaned.to_csv("webscrap/amazon_laptops_cleaned.csv", index=False)

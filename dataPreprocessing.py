import pandas as pd


text_data = pd.read_csv("Policies-Data-Text.csv")
print(text_data[["chunk_id","text"]].head(20))
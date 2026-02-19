import pandas as pd


text_data = pd.read_csv("Policies-Data-Text-V2.csv")
print(text_data[["chunk_id","text"]].head())

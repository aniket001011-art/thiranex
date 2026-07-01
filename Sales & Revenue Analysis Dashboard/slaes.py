import pandas as pd
df = pd.read_csv("sales_data_sample.csv",encoding="latin1")
print(df)
df = df.drop_duplicates()
df = df.dropna()
print("\n",df)

df["TOTAL_SALES"] = df["QUANTITYORDERED"]*df["PRICEEACH"]
df["AVERAGRE_SALES"]= df["SALES"].mean()
df["TOTAL_ORDERS"] = df["QUANTITYORDERED"].nunique()
df["TOTAL_REVENUE"] = df.groupby("PRODUCTLINE")["SALES"].transform(sum)
print(df)
df.to_csv("sales_data.csv")
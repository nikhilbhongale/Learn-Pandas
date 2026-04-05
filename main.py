import pandas as pd

df = pd.read_csv("order.csv")
# print(df)   # Prints the whole dataframe
# print(df.head())    # Prints head of df (1st fice rows)
# print(df.tail())
# print(df.info())
# print(df.describe())
# print(df.columns)
# print(df.index)

# Index based on the columns:

# print(df["Country"])
# print(len(df["Country"]))
# print(set(df["Country"]))
# print(df[["Country", "Product"]])

# Index based on rows (Index location):

# print(df.iloc[0])
# print(list(df.iloc[0]))
# print(df.iloc[10]["Country"])
# print(df.iloc[10, 8])

# Filtering:

# print(df[df["Category"] == "Electronics"])
# print(df[(df["Category"] == "Electronics") & (df["Country"] == "Poland")])
# print(df[(df["Category"] == "Stationery") | (df["Country"] == "Poland")])
# print(df[df["Quantity"] > 5])       # You can use <, >, <=, >=, !=, etc.
# print(df[df["CustomerName"].str.startswith("N")])       # same for endswith
# print(df[df["Country"].isin(["USA", "Pakistan"])])
# print(df[~df["Country"].isin(["USA", "Pakistan"])])

# Updating Data:

# df.loc[df["CustomerName"]=="Chloe Dubois", "Product"]="QA"    # Updated product from Stationery to QA
# print(df[df["CustomerName"]=="Chloe Dubois"])
# df["Country"] = df["Country"].str.upper()
# print(df)
# df.dropna()     # Drop NA values
# df.fillna({"OrderID":0}, inplace=True)      # inplace tru means it modifies the existing database, if false, it returns new.
# df.rename(columns = {"OrderID":"Order ID"}, inplace=True)
# print(df)

# Analyzing Data:

# print(df["Country"].value_counts())
# print(df.groupby("Country")["Price"].sum())
# print(df.sort_values("Price", ascending=False))

# Cleaning Data:

# df = df.drop(39)
# print(df)

# Save file
# df.to_csv("new_file_csv", index=False)
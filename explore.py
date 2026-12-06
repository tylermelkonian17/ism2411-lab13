# Reflection

# 1: A boolean filter filters data based on a condition that evaluates to True or False. It allows you to select rows from a DataFrame that meet specific criteria.
# 2: The difference between df["revenue"] and df[["revenue"]] is that df["revenue"] returns a Series (1-dimensional array) containing the revenue values, while df[["revenue"]] returns a DataFrame (2-dimensional array) with a single column named "revenue".
# 3: I would tell them that pandas is better than excel for this task because it can handle larger datasets more efficiently, allows for more complex data manipulation and analysis, and provides better integration with programming languages like Python for automation and reproducibility.

# Exercise 1: 

import pandas as pd

# Load the CSV file
df = pd.read_csv("Documents/ism2411/unit4/data2/retail_sales.csv")

# Display the first 5 rows
print("First 5 rows:")
print(df.head())

# Display the number of rows and columns
print("\nShape:")
print(df.shape)

# Display all column names
print("\nColumn names:")
print(df.columns.tolist())

# Display the data types
print("\nData types:")
print(df.dtypes)

# Exercise 2:

# Get only the South region rows
south = df[df["region"] == "South"]

# Print the number of South region rows
print("Number of South rows:", len(south))

# Display the first 5 South region rows
print("\nSouth region data:")
print(south.head())

# Exercise 3:

# Sort revenue from highest to lowest and display the top 5
top5 = df.sort_values("revenue", ascending=False).head(5)

# Print the results
print("Top 5 Sales by Revenue:")
print(top5)

# Exercise 4:

# Find South region sales with revenue greater than 1000
big_south = df[(df["region"] == "South") & (df["revenue"] > 1000)]

# Print the number of matching rows
print("Number of big South sales:", len(big_south))

# Print the first 5 matching rows
print("\nBig South sales:")
print(big_south.head())

# Exercise 5:

# Calculate revenue per unit
df["per_unit"] = df["revenue"] / df["quantity"]

# Display the first 5 rows with the new column
print("Data with new per_unit column:")
print(df.head())

# Calculate the average per-unit price
print("\nMean per-unit price:")
print(df["per_unit"].mean())

# Exercise 6:

# Display all distinct regions
print("Unique regions:")
print(df["region"].unique())

# Count how many times each region appears
print("\nRegion value counts:")
print(df["region"].value_counts())

# Exercise 7:

# Create a new DataFrame with only three columns
selected_df = df[["region", "product", "revenue"]]

# Print the new DataFrame
print("Selected columns:")
print(selected_df.head())

# Print the shape of the new DataFrame
print("\nShape of selected DataFrame:")
print(selected_df.shape)

# Exercise 8:

# Save the DataFrame to a new CSV file
df.to_csv("Documents/ism2411/unit4/data2/explored.csv", index=False)

# Confirm the file was saved
print("File saved successfully: Documents/ism2411/unit4/data2/explored.csv")

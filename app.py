import pandas as pd

# Read the dataset
data = pd.read_csv("dataset/messy_data.csv")

print("----- First 5 Rows -----")
print(data.head())

print("\n----- Dataset Information -----")
print(data.info())

print("\n----- Statistical Summary -----")
print(data.describe())

print("\n----- Missing Values -----")
print(data.isnull().sum())

# Fill missing Age with average age
data["Age"] = data["Age"].fillna(data["Age"].mean())

# Fill missing City with "Unknown"
data["City"] = data["City"].fillna("Unknown")

# Fill missing Salary with average salary
data["Salary"] = data["Salary"].fillna(data["Salary"].mean())

print("\n----- Missing Values After Cleaning -----")
print(data.isnull().sum())

# Standardize Name
data["Name"] = data["Name"].str.title()

# Standardize Gender
data["Gender"] = data["Gender"].str.capitalize()

# Remove extra spaces
data["Name"] = data["Name"].str.strip()
data["Gender"] = data["Gender"].str.strip()
data["City"] = data["City"].str.strip()

# Check duplicates again
print("\n----- Duplicate Rows After Cleaning -----")
print(data.duplicated().sum())

data = data.drop_duplicates()

print("\n----- Duplicate Rows After Cleaning -----")
print(data.duplicated().sum())
# Display Gender values before cleaning
print("\n----- Gender Before Standardization -----")
print(data["Gender"])

# Standardize Gender values
data["Gender"] = data["Gender"].str.capitalize()

# Display Gender values after cleaning
print("\n----- Gender After Standardization -----")
print(data["Gender"])

# Remove extra spaces from text columns
data["Name"] = data["Name"].str.strip()
data["Gender"] = data["Gender"].str.strip()
data["City"] = data["City"].str.strip()

print("\n----- Data After Removing Extra Spaces -----")
print(data)

# Remove rows with invalid age
data = data[data["Age"] >= 0]

print("\n----- Data After Removing Invalid Age -----")
print(data)

# Remove rows with invalid age
data = data[data["Age"] >= 0]

# Round salary to 2 decimal places
data["Salary"] = data["Salary"].round(2)


# Save cleaned dataset
data.to_csv("output/cleaned_data.csv", index=False)

print("\n Dataset cleaned successfully!")
print( "Cleaned file saved in: output/cleaned_data.csv")
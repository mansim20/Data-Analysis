import pandas as pd
import re

# Load data
df = pd.read_csv(r"C:\Users\mansi\PycharmProjects\pythonProject3\Laptop_details.csv")

print("Original shape:", df.shape)

# 1. Fix the 3 major mismatches
df.loc[5, 'Product Name'] = 'Asus VivoBook 15 X540NA-GQ008T'
df.loc[56, 'Product Name'] = 'Asus ROG Strix GL553VD-DM535T'
df.loc[57, 'Product Name'] = 'Apple MacBook Air 13.3"'

# 2. Clean prices - extract numbers only
df['Price'] = df['Prices'].str.extract('(\d+\.?\d*)').astype(float)

# 3. Extract review counts
df['Reviews_Count'] = df['Reviews'].str.extract('(\d+)').fillna(0).astype(int)

# 4. Extract brand from product name
def get_brand(name):
    name = str(name).lower()
    if 'asus' in name: return 'Asus'
    elif 'acer' in name: return 'Acer'
    elif 'lenovo' in name: return 'Lenovo'
    elif 'dell' in name: return 'Dell'
    elif 'hp' in name or 'hewlett' in name: return 'HP'
    elif 'msi' in name: return 'MSI'
    elif 'apple' in name: return 'Apple'
    elif 'toshiba' in name: return 'Toshiba'
    else: return 'Other'

df['Brand'] = df['Product Name'].apply(get_brand)

# 5. Keep only useful columns
clean_df = df[['Product Name', 'Brand', 'Price', 'Reviews_Count', 'Description']].copy()

# 6. Remove rows with missing prices
clean_df = clean_df.dropna(subset=['Price'])

print("Cleaned shape:", clean_df.shape)
print("\nSample:")
print(clean_df.head())

# Save cleaned data
clean_df.to_csv('laptops_clean.csv', index=False)
print("\nSaved as 'laptops_clean.csv'")

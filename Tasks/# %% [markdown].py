# %% [markdown]
# # FAO Data Task anylsis
# #Food availbility in Portugal

# %%
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# %%
df = pd.read_csv('FAOSTAT_data.csv')
df

# %%
#view first 5 rows and colunns of the dataset
print (df.head(5))
print(df.info())

# %%
#check for missing values
print(df.isnull().sum())

# %%
#Drop the rows where the main value is missing
df_clean = df.dropna(subset=['Value'])
df_clean

# %%
#Example:Filter for a specific item or year (adjust column names to match your CSV)
df_filtered = df_clean[(df_clean['Item'] == 'Wheat')]
df_filtered

# %%
print(df_clean.columns.tolist())
print(df_clean.dtypes)


# %%
df_clean['Year'] = pd.to_numeric(df_clean['Year'], errors='coerce')

# %%
df_filtered = df_clean[df_clean['Year'] >= 2009]
df_filtered

# %%
# Summary statistics (mean, min, max, quartiles)
print(df_clean.describe())

# %%
top_areas =df.groupby('Item')['Value'].mean().sort_values(ascending=True)

# %%
#Visualize trend
plt.figure(figsize=(10, 5))
sns.barplot(x=top_areas.values, y=top_areas.index, palette='viridis')
plt.title('Top Areas by Value')
plt.xlabel('Total Value')
plt.ylabel('Area')
plt.tight_layout()
plt.show()

# %%




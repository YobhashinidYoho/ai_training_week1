# %%
import sys
print(sys.version)

# %%
import os
path = r"C:\Users\Dell\Desktop\ai_training_week1\employee_analysis\data\WA_Fn-UseC_-HR-Employee-Attrition.csv"
print(os.path.exists(path))
print(os.path.getsize(path))

# %%
import pandas as pd

path = r"C:\Users\Dell\Desktop\ai_training_week1\employee_analysis\data\WA_Fn-UseC_-HR-Employee-Attrition.csv"
df = pd.read_csv(path)

print("loaded:", df.shape)
df.head()

# %%
import pandas as pd
print("pandas ok")

# %%
print("Shape:", df.shape)
df.info()
print(df.describe())
print("\nMissing values:\n", df.isna().sum())
print("\nDuplicate rows:", df.duplicated().sum())

# %% [markdown]
# ## 5 Business Questions
# 1. Which department has the highest employee attrition rate?
# 2. How does Monthly Income differ between employees who left and those who stayed?
# 3. Does working overtime lead to higher attrition?
# 4. Which Jobrole has the lowest Job satisfaction?
# 5. How does distance from home affect employee attrition?



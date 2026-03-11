import pandas as pd
import numpy as np
import os

df = pd.read_csv("https://raw.githubusercontent.com/araj2/customer-database/master/Ecommerce%20Customers.csv")
df = df.iloc[:, 3:]
# print(df.head())
df = df[df['Length of Membership'] > 1]
df = df.drop(columns=['Avg. Session Length'])
df.to_csv(os.path.join("data", "ecommerce_customers.csv"), index=False)
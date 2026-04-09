import pandas as pd

print("---- Pandas Examples ----")

data = {'name': ['A', 'B'], 'age': [20, 25]}
df = pd.DataFrame(data)

print(df.head())
print(df.info())
print(df.describe())

print("Shape:", df.shape)

df['age'] = df['age'] + 1
print(df)

df['salary'] = [1000, 2000]
print(df)

print("Mean age:", df['age'].mean())
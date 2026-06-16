# Series
'''
import pandas as pd

data = [10, 20, 30, 40]

s = pd.Series(data)

print(s)
'''
# Data frames

import pandas as pd

data = {
    "Name" : ['Shreya','Savitra','Netra','Amulya','Namrata'],
    "age" : [17,18,18,17,18]
}
df = pd.DataFrame(data)
print(df)

# basic DataFrames Operations 
print(df.tail(2))
print(df.info())
print(df.describe())

# Filtering data

result = df[df["age"] > 17]
print(result)
df = df.sort_values("age")
print(df)
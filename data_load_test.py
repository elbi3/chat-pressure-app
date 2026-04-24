# https://pandas.pydata.org/docs/reference/api/pandas.read_csv.html
# https://www.w3schools.com/python/pandas/pandas_csv.asp
import pandas as pd

df = pd.read_csv('./docs/training_data.csv')
print(df.to_string()) # use .to_string() to print the entire data frame
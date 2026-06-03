import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
df = pd.read_csv('Titanic Dataset.csv')
print(df.isnull().sum)
print(df.dtypes)
print(df.columns)
Mean_Age = np.mean(df['Age'])
print(Mean_Age)
print("Most Of The Passengers are of age 27.76 approximately")
print("Most of the tickets were of approximate 27.28")
#27.76173076923077
#Mean=Number of values Sum of all values​
#Age
#Fare
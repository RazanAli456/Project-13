import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import statistics as stats
df = pd.read_csv('Titanic Dataset.csv')
print(df.isnull().sum)
print(df.dtypes)
print(df.columns)
Mean_Age = np.mean(df['Age'])
print(Mean_Age)
print("Most Of The Passengers are of age 27.76 approximately")
print("Most of the tickets were of approximate 27.28")
median_age = np.median(df['Age'])
print("Median value of Age", median_age)
median_fare = np.median(df['Fare'])
print("Median value of Fare", median_fare)
mode_age = stats.mode(df['Age'])
print("Mode value of Age", mode_age)
mode_fare = stats.mode(df['Fare'])
print("Mode value of Fare", mode_fare)
#27.76173076923077
#Mean=Number of values Sum of all values​
#Age
#Fare 
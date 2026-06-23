import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("vgsales.csv")
#print(df.head())  #Returns row header
#print(df.shape)   #Returns number of rows and columns
#print(df.columns) #Returns columns name
#print(df.info())  #Returns data type
#df = df.dropna()    #Remove rows with missing data
#print(df.describe())   #Returns count, mean, min, max
#print(df.isnull().sum())  #Returns missing no of values

#cleaning the data by replacing the missed data with zeros
#df = df.dropna()
#print(df.isnull().sum())

print(df["Year"].dtype)

#changing data types df["Year"] = df["Year"].astype(int)

#check duplicate rows
print(df.duplicated().sum())

#Top Selling Games
top_games = df.sort_values(
    by='Global_Sales',
    ascending=False)
print(top_games[['Name','Global_Sales']].head(10))

#Genre Sells the Most
genre_sales = df.groupby('Genre')['Global_Sales'].sum()
print(genre_sales)

#Plotting graph
genre_sales.plot(kind='bar')

plt.xticks(rotation=45)
plt.ylabel("Global Sales")
plt.show()

#Platform analysis
platform_sales = df.groupby(
    'Platform'
)['Global_Sales'].sum()

print(platform_sales.sort_values(
    ascending=False
))

#Regional Global Sales Calculation (calculated column)
regions = ['NA_Sales',
           'EU_Sales',
           'JP_Sales',
           'Other_Sales']
print(df[regions].sum())

#New Column- Total Regional Sales
df["Total_Regional_Sales"] = (
    df["NA_Sales"] +
    df["EU_Sales"] +
    df["JP_Sales"] +
    df["Other_Sales"]
)

print(df.head())

#Insert a Column at a Specific Position

df.insert(4, "Game_Age", 2026 - df["Year"])
print(df.head())

#Delete column
#df.drop("Rank", axis=1, inplace=True)

#Customized column
def category(x):
    if x > 20:
        return "Blockbuster"
    elif x > 5:
        return "Popular"
    else:
        return "Normal"
df["Category"] = df["Global_Sales"].apply(category)

#Top sellers
top_games = df.sort_values(
    by="Global_Sales",
    ascending=False
)

#customizing particular year sales
df[df["Year"] >= 2010]

import pandas as pd
df=pd.read_csv("D:\ev charging project\data\ev_charging.csv.csv", sep=';')
print(df.head())
print("shape:",df.shape)
print("columns:",df.columns)

print("data types",df.dtypes)

df['Duration_hours']=df['Duration_hours'].str.replace(',','.').astype(float)

print(df['Duration_hours'].dtype)
print(df['Duration_hours'].head())

print(df.isnull().sum()) #this counts the number of NA present in the particylar column

#droping the mostly missing values column
# as we see the shared id column has most misssing values in the given dataset so we nothing to do with that in that analysis process

df=df.drop(columns=['Shared_ID'])

#lets check the columns 

print("new columns",df.columns)

df=df.dropna(subset=['Duration_hours','Duration_category'])

#checking if any left out NA values are present in the dataframe
print(df.isnull().sum())

#summarizing the duration hours

print(df['Duration_hours'].describe())

print(df['Duration_category'].value_counts())


import matplotlib.pyplot as plt
labels=df['Duration_category'].value_counts().index
valuescount=df['Duration_category'].value_counts().values
plt.bar(labels,valuescount)
plt.colorbar='Red'
plt.xlabel("Duration category")
plt.ylabel("No of charging sessions")
plt.title("Distribution of EV charging sessions based on duration category")
plt.xticks(rotation=45,ha='right')
plt.tight_layout()
plt.savefig("output/duration_distribution.png")
plt.show()


#time based analysis

weekdays_count=df['weekdays_plugin'].value_counts()
print(weekdays_count)

import matplotlib.pyplot as plt
labels=df['weekdays_plugin'].value_counts().index
count=df['weekdays_plugin'].value_counts().values

plt.bar(labels,count,color='green')
plt.xlabel("weekdays")
plt.ylabel("No.of chargings")
plt.title("EV Charging Sessions by Weekday")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("output/weekday_charging.png")
plt.show()

hour_counts=df['Start_plugin_hour'].value_counts().sort_index()
print(hour_counts)

import matplotlib.pyplot as plt
labels=df['Start_plugin_hour'].value_counts().index
values=df['Start_plugin_hour'].value_counts().values
plt.bar(labels,values,color='pink')
plt.xlabel("hour of charging")
plt.ylabel("np of charging sessions")
plt.title("EV charging sessions by weekday")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("output/hourly_charging.png")
plt.show()


#creation of cross table
# we are now working on different type of duartion in different sessions of a day

import pandas as pd
duartion_day_crosstable=pd.crosstab(df['Start_plugin_hour'],df['Duration_category'])
print(duartion_day_crosstable.head())
duartion_day_crosstable.plot(
    kind='bar',
    stacked=True,
    figsize=(12,6)
)
plt.xlabel("Hour of the Day")
plt.ylabel("Number of Charging Sessions")
plt.title("Charging Duration Categories by Hour")
plt.tight_layout()
plt.savefig("output/timeanddurationcrosstable.png")
plt.show()

#analysing the energy consumption
print(df['El_kWh'].dtype)
print(df['El_kWh'].head())

df['El_kWh']=df['El_kWh'].str.replace(',','.').astype(float)
print(df['El_kWh'].describe())
import matplotlib.pyplot as plt
plt.hist(df['El_kWh'],bins=30,color='teal')
plt.xlabel("Energy Consumed (KWh)")
plt.ylabel("frequency")
plt.title("Distribution of Energy Consumption per Session")
plt.tight_layout()
plt.savefig("output/energy_consumption.png")
plt.show()

plt.scatter(df['Duration_hours'],df['El_kWh'],alpha=0.5)
plt.xlabel("charging duration(hours)")
plt.ylabel("energy consumed (kwh)")
plt.title("relationship between charging duration and energy consumed")
plt.tight_layout()
plt.savefig("output/duration_energy.png")

plt.show()

# finding correlation between them

correlation=df['Duration_hours'].corr(df['El_kWh'])
print ("correlation between the duartion hours and energy is:",correlation)


#based on the duration category how much energy has been consumed
energy_by_category=df.groupby('Duration_category')['El_kWh'].mean()
print(energy_by_category)
plt.bar(energy_by_category.index, energy_by_category.values, color='orange')
plt.xlabel("Duration Category")
plt.ylabel("Average Energy Consumed (kWh)")
plt.title("Average Energy Consumption by Duration Category")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("output/category_energy_consumption.png")
plt.show()

#pivot table is the table that gives relation ship between multiple attributes of the dataframe
#in our given data frame we can draw  pivot table for start hour duration category and how much average power consumed

import pandas as pd
pivot_table=pd.pivot_table(
    df,
    values='El_kWh',
    index='Start_plugin_hour',
    columns='Duration_category',
    aggfunc='mean'
)
print(pivot_table.head())

#heatmaps are usually created by using seaborn
import seaborn as sns
import matplotlib.pyplot as plt
# print("seaborn succesfully installed")

sns.heatmap(pivot_table,cmap='YlOrRd',annot=False)
plt.title("Energy Consumption Heatmap by Hour and Duration Category")
plt.xlabel("Duration Category")
plt.ylabel("Start Plugin Hour")

plt.tight_layout()
plt.savefig("output/energy_heatmap.png")

plt.show()

import pandas as pd
df.to_csv("cleaned_ev_charging_data.csv",index=False)





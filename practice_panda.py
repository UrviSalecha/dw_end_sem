import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sensor= pd.DataFrame({
    'device': ['D1','D2','D1','D3','D2','D1','D3','D2','D3','D1','D2','D3','D1'],
    'ts': ['2026-11-01 08:00','2026-11-01 08:00','2026-11-01 09:00','2026-11-01 09:00',
           '2026-11-01 09:00','2026-11-01 10:00','2026-11-01 10:00','2026-11-01 10:00',
           '2026-11-01 11:00','2026-11-01 11:00','2026-11-01 11:00','2026-11-01 08:00',
           '2026-11-01 08:00'],
    'temp':[22.5, 24.0, np.nan, 30.5, 24.5, 23.5, 31.0, 999.0, 32.0, 24.0, np.nan, 29.5 , 22.5],
    'humidity':[45,50,47,60,np.nan,46,62,52,65,48,53,58,45],
    'zone':[' north','South','North','EAST', 'south', 'north', 'east', 'SOUTH',
            'East', 'North', 'south', 'east', ' north']
})

df=sensor.copy()

group=df.groupby('device')['temp'].transform('mean')
#output: returns a) one row per device b) a result with the same length as df c) a single number d) a DataFrame with one column per device
# answer: b) a result with the same length as df
print("Mean temperature per device:")
print(group)

print("====B6======")
duplicate_rows=df.duplicated()
print("Duplicate rows:")
print(duplicate_rows)
removed_duplicates=df.drop_duplicates()
print("DataFrame after removing duplicates:")
print(removed_duplicates)
new_shape=removed_duplicates.shape
print("New shape:", new_shape)
clean_zone=df['zone'].str.strip().str.lower()
print(clean_zone.value_counts())
missing_temp=df['temp'].isnull().sum()
print("after removing duplicates, number of missing values in 'temp':", missing_temp)

print("====B7======")
# temp above 100 faulty and set it to NAN missing values with mean using transform 
temp_mean=df['temp'].mean()
df['temp']=df['temp'].where(df['temp']<=100)
df['temp']=df['temp'].fillna(temp_mean)
print("DataFrame after handling faulty temperature values:")
print(df)
# final 4 temp values of device D2 in time order and filled value for D1 at 09:00
d2_temp_values=df[df['device']=='D2'].sort_values('ts')['temp'].values[-4:]
print("Final 4 temperature values of device D2:")
print(d2_temp_values)
d1_temp_at_09=df[(df['device']=='D1') & (df['ts']=='2026-11-01 09:00')]['temp'].values[0]
print("Filled temperature value for device D1 at 09:00:", d1_temp_at_09)

print("====B8======")
# one figure with 1 row and 2 columns : left Seaborn line plot of temp over ts and on line per device markers on 
# right: seaborn box plot of humidit yby zone give both titles and use tight_layout()
plt.figure(figsize=(12, 5))
plt.subplot(1, 2, 1)
sns.lineplot(data=df, x='ts', y='temp', hue='device')
plt.title('Temperature over Time')
plt.xlabel('Time')
plt.ylabel('Temperature')

plt.subplot(1, 2, 2)
sns.boxplot(data=df, x='zone', y='humidity')
plt.title('Humidity by Zone')
plt.xlabel('Zone')
plt.ylabel('Humidity')
plt.tight_layout()
plt.show()

#pandas 
# C3
# Starting from the raw sensor dataframe write one clean pipeline that :
#2) removes duplicates, cleans zone, converts ts to datatime and adds hour.
#b) sets temp> 100 too NaN fills temp with device mean and humidity with zone median what values fills the missing humidity.
#c) builds a pivot table : rows =hour, columns=" device, values="mean temp 2 decimals 
# d) builds a device summary : readings_avg, avg_temp,max_temp, avg_humidity. write the output
# e) adds a column hot= True when a reading is above the mean temp of itszonehow many readings are hot?

# C3

df = sensor.copy()

# a) Remove duplicates, clean zone, convert ts and add hour
df = df.drop_duplicates()

df['zone'] = df['zone'].str.strip().str.lower()

df['ts'] = pd.to_datetime(df['ts'])

df['hour'] = df['ts'].dt.hour


# b) Replace faulty temperature and fill missing values

df['temp'] = df['temp'].where(df['temp'] <= 100)

df['temp'] = df['temp'].fillna(
    df.groupby('device')['temp'].transform('mean')
)

df['humidity'] = df['humidity'].fillna(
    df.groupby('zone')['humidity'].transform('median')
)

print("Cleaned Data:")
print(df)


# c) Pivot table

pivot = pd.pivot_table(
    df,
    index='hour',
    columns='device',
    values='temp',
    aggfunc='mean'
).round(2)

print("Pivot Table:")
print(pivot)


# d) Device summary

summary = df.groupby('device').agg(
    readings_avg=('temp', 'count'),
    avg_temp=('temp', 'mean'),
    max_temp=('temp', 'max'),
    avg_humidity=('humidity', 'mean')
).round(2)

print("Device Summary:")
print(summary)


# e) Create hot column

zone_mean = df.groupby('zone')['temp'].transform('mean')

df['hot'] = df['temp'] > zone_mean

print("Hot Readings:")
print(df[['device', 'zone', 'temp', 'hot']])

print("Total hot readings:", df['hot'].sum())

# C:\Users\LNMIIT\OneDrive\Desktop\dw_end>c:\Users\LNMIIT\OneDrive\Desktop\dw_end\.venv311\Scripts\activate.bat

# (.venv311) C:\Users\LNMIIT\OneDrive\Desktop\dw_end>python practice_panda.py
# Mean temperature per device:
# 0      23.125000
# 1     349.166667
# 2      23.125000
# 3      30.750000
# 4     349.166667
# 5      23.125000
# 6      30.750000
# 7     349.166667
# 8      30.750000
# 9      23.125000
# 10    349.166667
# 11     30.750000
# 12     23.125000
# Name: temp, dtype: float64
# ====B6======
# Duplicate rows:
# 0     False
# 1     False
# 2     False
# 3     False
# 4     False
# 5     False
# 6     False
# 7     False
# 8     False
# 9     False
# 10    False
# 11    False
# 12     True
# dtype: bool
# DataFrame after removing duplicates:
#    device                ts   temp  humidity    zone
# 0      D1  2026-11-01 08:00   22.5      45.0   north
# 1      D2  2026-11-01 08:00   24.0      50.0   South
# 2      D1  2026-11-01 09:00    NaN      47.0   North
# 3      D3  2026-11-01 09:00   30.5      60.0    EAST
# 4      D2  2026-11-01 09:00   24.5       NaN   south
# 5      D1  2026-11-01 10:00   23.5      46.0   north
# 6      D3  2026-11-01 10:00   31.0      62.0    east
# 7      D2  2026-11-01 10:00  999.0      52.0   SOUTH
# 8      D3  2026-11-01 11:00   32.0      65.0    East
# 9      D1  2026-11-01 11:00   24.0      48.0   North
# 10     D2  2026-11-01 11:00    NaN      53.0   south
# 11     D3  2026-11-01 08:00   29.5      58.0    east
# New shape: (12, 5)
# zone
# north    5
# south    4
# east     4
# Name: count, dtype: int64
# after removing duplicates, number of missing values in 'temp': 2
# ====B7======
# DataFrame after handling faulty temperature values:
#    device                ts        temp  humidity    zone
# 0      D1  2026-11-01 08:00   22.500000      45.0   north
# 1      D2  2026-11-01 08:00   24.000000      50.0   South
# 2      D1  2026-11-01 09:00  114.818182      47.0   North
# 3      D3  2026-11-01 09:00   30.500000      60.0    EAST
# 4      D2  2026-11-01 09:00   24.500000       NaN   south
# 5      D1  2026-11-01 10:00   23.500000      46.0   north
# 6      D3  2026-11-01 10:00   31.000000      62.0    east
# 7      D2  2026-11-01 10:00  114.818182      52.0   SOUTH
# 8      D3  2026-11-01 11:00   32.000000      65.0    East
# 9      D1  2026-11-01 11:00   24.000000      48.0   North
# 10     D2  2026-11-01 11:00  114.818182      53.0   south
# 11     D3  2026-11-01 08:00   29.500000      58.0    east
# 12     D1  2026-11-01 08:00   22.500000      45.0   north
# Final 4 temperature values of device D2:
# [ 24.          24.5        114.81818182 114.81818182]
# Filled temperature value for device D1 at 09:00: 114.81818181818181
# ====B8======
# Cleaned Data:
#    device                  ts       temp  humidity   zone  hour
# 0      D1 2026-11-01 08:00:00  22.500000      45.0  north     8
# 1      D2 2026-11-01 08:00:00  24.000000      50.0  south     8
# 2      D1 2026-11-01 09:00:00  23.333333      47.0  north     9
# 3      D3 2026-11-01 09:00:00  30.500000      60.0   east     9
# 4      D2 2026-11-01 09:00:00  24.500000      52.0  south     9
# 5      D1 2026-11-01 10:00:00  23.500000      46.0  north    10
# 6      D3 2026-11-01 10:00:00  31.000000      62.0   east    10
# 7      D2 2026-11-01 10:00:00  24.250000      52.0  south    10
# 8      D3 2026-11-01 11:00:00  32.000000      65.0   east    11
# 9      D1 2026-11-01 11:00:00  24.000000      48.0  north    11
# 10     D2 2026-11-01 11:00:00  24.250000      53.0  south    11
# 11     D3 2026-11-01 08:00:00  29.500000      58.0   east     8
# Pivot Table:
# device     D1     D2    D3
# hour                      
# 8       22.50  24.00  29.5
# 9       23.33  24.50  30.5
# 10      23.50  24.25  31.0
# 11      24.00  24.25  32.0
# Device Summary:
#         readings_avg  avg_temp  max_temp  avg_humidity
# device                                                
# D1                 4     23.33      24.0         46.50
# D2                 4     24.25      24.5         51.75
# D3                 4     30.75      32.0         61.25
# Hot Readings:
#    device   zone       temp    hot
# 0      D1  north  22.500000  False
# 1      D2  south  24.000000  False
# 2      D1  north  23.333333  False
# 3      D3   east  30.500000  False
# 4      D2  south  24.500000   True
# 5      D1  north  23.500000   True
# 6      D3   east  31.000000   True
# 7      D2  south  24.250000  False
# 8      D3   east  32.000000   True
# 9      D1  north  24.000000   True
# 10     D2  south  24.250000  False
# 11     D3   east  29.500000  False
# Total hot readings: 5
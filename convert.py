# Convert SQL to pandas as DataFrames rides_df and drivers_df 
import pandas as pd
import numpy as np

rides_df=pd.DataFrame({
    'ride_id':[301,302,303,304,305,306,307,308,309,310,311,312],
    'driver_id':[1,2,1,3,4,2,5,1,4,3,7,5],
    'rider':['R1','R2','R3','R1','R4','R5','R2','R4','R3','R5','R1','R4'],
    'fare':[250.0,400.0,180.0,320.0,600.0,150.0,280.0,350.0,500.0,220.0,300.0,450.0],
    'distance_km':[10.0,18.5,6.0,14.0,25.0,5.0,12.0,15.0,20.0,9.0,11.0,19.0],
    'ride_date':['2026-11-01','2026-11-01','2026-11-02','2026-11-03',
                 '2026-11-03','2026-11-04','2026-11-05','2026-11-06',
                 '2026-11-07','2026-11-08','2026-11-09','2026-11-10'],
    'status':['Completed','Completed','Cancelled','Completed',
              'Completed',None,'Completed','Completed',
              'Cancelled','Completed','Completed','Completed']
})

# -- INSERT INTO drivers (driver_id, name, city, referred_by, rating) VALUES 
# -- (1,'Arjun','Jaipur',NULL,4.8),
# -- (2,'Bela','Delhi',1,4.5),
# -- (3,'Chirag','Jaipur',1,4.2),
# -- (4,'Dimple','Mumbai',2,4.9),
# -- (5,'Eshan','Delhi',2,3.9),
# -- (6,'Farah','Mumbai',NULL,4.6),
# -- (7,'Gopal','Pune',3,4.0);

drivers_df=pd.DataFrame({
    'driver_id':[1,2,3,4,5,6,7],
    'name':['Arjun','Bela','Chirag','Dimple','Eshan','Farah','Gopal'],
    'city':['Jaipur','Delhi','Jaipur','Mumbai','Delhi','Mumbai','Pune'],
    'referred_by':[None,1,1,2,2,None,3],
    'rating':[4.8,4.5,4.2,4.9,3.9,4.6,4.0]
})

# Fares and distances of the 9 completed rides in ride id order 
fares=np.array([250.0,400.0,320.0,600.0,280.0,350.0,220.0,300.0,450.0])
km=np.array([10.0,18.5,14.0,25.0,12.0,15.0,9.0,11.0,19.0])
# without loops compute fare per km 2 decimal and it max value

fare_per_km=np.round(fares/km,2)
max_fare_per_km=np.max(fare_per_km)
print("==============B4=============")
print("Fare per km for completed rides:", fare_per_km)
print("Maximum fare per km for completed rides:", max_fare_per_km)



# B4. part 2
highest_index=np.argsort(fare_per_km)[-1]
print("Index of the ride with the highest fare per km:", highest_index)

print("====B5======")
p=np.array([[0,0],[3,4],[6,8]])
# broadcasting 3x3 matrix of euclidian distances from p to each of the 3 points 
# matrix and shape of p[:,None,:]-p[None,:,:]?
distances=np.sqrt(np.sum((p[:,None,:]-p[None,:,:])**2,axis=-1))
print("Euclidean distances between points:")
print(distances)
print("Shape of the distance matrix:", distances.shape)


print("==============C4=============")

import matplotlib.pyplot as plt
import seaborn as sns

# Merge rides and drivers
df = pd.merge(rides_df, drivers_df[['driver_id', 'name', 'city']],
              on='driver_id', how='left')

# Fill NULL status
df['status'] = df['status'].fillna('Unknown')

# Convert ride_date to datetime
df['ride_date'] = pd.to_datetime(df['ride_date'])

# Completed rides only
completed = df[df['status'] == 'Completed']

# a) 2x2 plots
plt.figure(figsize=(12, 8))

# 1. Bar plot: total completed fare by city
plt.subplot(2, 2, 1)
city_fare = completed.groupby('city')['fare'].sum()
city_fare.plot(kind='bar')
plt.title('Total Completed Fare by City')
plt.xlabel('City')
plt.ylabel('Total Fare')

# 2. Histogram: fare of all rides
plt.subplot(2, 2, 2)
sns.histplot(data=df, x='fare', bins=6)
plt.title('Distribution of Ride Fares')
plt.xlabel('Fare')

# 3. Scatter plot: distance vs fare colored by status
plt.subplot(2, 2, 3)
sns.scatterplot(data=df, x='distance_km', y='fare', hue='status')
plt.title('Distance vs Fare')
plt.xlabel('Distance (km)')
plt.ylabel('Fare')

# 4. Line plot: total completed fare per day
plt.subplot(2, 2, 4)
daily_fare = completed.groupby('ride_date')['fare'].sum()
daily_fare.plot(kind='line', marker='o')
plt.title('Total Completed Fare per Day')
plt.xlabel('Date')
plt.ylabel('Total Fare')
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()


print("==============B7=============")

# b) City with highest completed fare
city_fare = completed.groupby('city')['fare'].sum()

print("City with highest completed fare:")
print(city_fare.idxmax(), city_fare.max())

# Day with highest completed fare
daily_fare = completed.groupby('ride_date')['fare'].sum()

print("Day with highest completed fare:")
print(daily_fare.idxmax(), daily_fare.max())

# Relationship between distance and fare
print("Correlation between distance and fare:")
print(df['distance_km'].corr(df['fare']))

# (.venv311) C:\Users\LNMIIT\OneDrive\Desktop\dw_end>python convert.py
# ==============B4=============
# Fare per km for completed rides: [25.   21.62 22.86 24.   23.33 23.33 24.44 27.27 23.68]
# Maximum fare per km for completed rides: 27.27
# Index of the ride with the highest fare per km: 7
# ====B5======
# Euclidean distances between points:
# [[ 0.  5. 10.]
#  [ 5.  0.  5.]
#  [10.  5.  0.]]
# Shape of the distance matrix: (3, 3)
# ==============C4=============
# ==============B7=============
# City with highest completed fare:
# Jaipur 1140.0
# Day with highest completed fare:
# 2026-11-03 00:00:00 920.0
# Correlation between distance and fare:
# 0.9885151306223116
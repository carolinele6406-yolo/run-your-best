import json
import pandas as pd 

with open('raw_weather.json', "r") as f:
    data = json.load(f)
    print("Loaded raw_weather.json")

df = pd.DataFrame(data["hourly"])

#print(df.columns)
#print(df.head())
#print(df.shape)
#print(df.dtypes)

# change to date type 
df["time"] = pd.to_datetime(df["time"])

# rename column 
df = df.rename(columns={"temperature_2m": "temp_f", 
                        'relative_humidity_2m' : 'humidity',
                        'precipation' : 'precip_in',
                        'wind_speed_10m' : 'wind_mph'})


# check for missing values
print(df.isna().sum())              # count missing values per column
print(df.describe())                # show min, mac, avg of each column

# add time columns 
df["date"] = df["time"].dt.date
df["hour"] = df["time"].dt.hour
df["month"] = df["time"].dt.month
df["day_of_week"] = df["time"].dt.day_name()

print(df.head(30))


# DAY 4:

df["run_score"]= 100

df["run_score"] = df["run_score"] - (df["temp_f"] - 60).clip(lower = 0)
df["run_score"] = df["run_score"] - (45 - df["temp_f"]).clip(lower = 0)

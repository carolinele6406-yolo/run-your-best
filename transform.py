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
                        'precipitation' : 'precip_in',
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

# creating the running score rule

df["run_score"] = 100

    # temperature factor
df["run_score"] = df["run_score"] - (df["temp_f"] - 65).clip(lower = 0) * 2
df["run_score"] = df["run_score"] - (50 - df["temp_f"]).clip(lower = 0)


    # humidity factor
muggy = (df["temp_f"] >= 65) & (df["humidity"] >= 70)
print(muggy.sum())
df.loc[muggy, "run_score"] -= 15

    # rain factor
light_rain = (df["precip_in"] > 0) & (df["precip_in"] < 0.1)
heavy_rain = (df["precip_in"] >= 0.1)
print(light_rain.sum())
print(heavy_rain.sum())
df.loc[light_rain, "run_score"] -= 10
df.loc[heavy_rain, "run_score"] -= 30

    # wind factor
breeze = (df["wind_mph"] > 15) & (df["wind_mph"] <=20)
strong_wind = (df["wind_mph"] > 20) 
print(breeze.sum())
print(strong_wind.sum())
df.loc[breeze, "run_score"] -= 10
df.loc[strong_wind, "run_score"] -= 20

    # dark factor
dark = (df["hour"] >=19) | (df["hour"] < 5)
print(dark.sum())
df.loc[dark, "run_score"] -= 15

# Checking results 
df["run_score"] = df["run_score"].clip(lower = 0, upper = 100).round(). astype(int)
print(df["run_score"].describe())

# Best & Worst Time (average over the year)
hourly_avg = df.groupby("hour")["run_score"].mean().round(1)
best_time = hourly_avg.idxmax()
worst_time = hourly_avg.idxmin()
print(f"Best Time: {best_time}:00 | Worst Time: {worst_time}:00")

print(df.sort_values("run_score").head(3))
print(df.sort_values("run_score").tail(3))


df.to_csv("clean_weather_data_set.csv", index = False)
print("Save clean_weather_data_set.csv")
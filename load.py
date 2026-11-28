import os, pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, URL, text

load_dotenv()  # reads .env into environment variables

# URL.create builds the connection address safely,
# even if your password has symbols like @ or #
url = URL.create(
    "mysql+pymysql",              # database type + driver
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    database=os.getenv("DB_NAME"),
)

engine = create_engine(url)  # the engine is the "door" to MySQL


df = pd.read_csv("clean_weather_data_set.csv")
df["time"] = pd.to_datetime(df["time"])
df["date"] = pd.to_datetime(df["date"]).dt.date
df["city_id"] = 1


with engine.begin() as conn: 
    conn.execute(text("DELETE FROM weather_hourly WHERE city_id = 1"))
    df.to_sql("weather_hourly", 
              con=conn, 
              if_exists="append", 
              index=False,
              chunksize=1000)
print("Loaded", len(df), "rows")

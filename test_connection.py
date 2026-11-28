import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text, URL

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

with engine.connect() as conn:
    result = conn.execute(text("SELECT DATABASE(), VERSION()"))
    print(result.fetchone())
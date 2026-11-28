USE runcast;

DROP TABLE IF EXISTS weather_hourly;
DROP TABLE IF EXISTS run_ratings;
DROP TABLE IF EXISTS cities;


CREATE TABLE cities (
    city_id    INT AUTO_INCREMENT PRIMARY KEY,
    city_name  VARCHAR(50) NOT NULL,
    state      CHAR(2),
    latitude   DECIMAL(7,4),
    longitude  DECIMAL(7,4)
);

CREATE TABLE weather_hourly (
    weather_id   INT AUTO_INCREMENT PRIMARY KEY,
    city_id      INT NOT NULL,
    time         DATETIME,
    temp_f       DECIMAL(4, 1),
    humidity     INT,
    precip_in    DECIMAL(4, 3),
    wind_mph     DECIMAL(4, 1),
    date         DATE,
    hour         INT,
    month        INT,
    day_of_week  VARCHAR(50),
    run_score    INT,
    FOREIGN KEY (city_id) REFERENCES cities(city_id)
);

CREATE TABLE run_ratings (
    rating_id   INT AUTO_INCREMENT PRIMARY KEY, 
    label       VARCHAR(50),
    min_score   INT,
    max_score   INT,
    advice      VARCHAR(100)
);

INSERT INTO cities (city_name, state, latitude, longitude)
VALUES ('Philadelphia', 'PA', 39.9526, -75.1652);

INSERT INTO run_ratings (label, min_score, max_score, advice)
VALUES
    ('Great', 85, 100, 'Perfect running weather! Go for a long run!'),
    ('Good',  70,  84, 'Nice conditions. A normal run will feel good.'),
    ('Fair',  50,  69, 'Doable. You can keep it short or easy.'),
    ('Poor',   0,  49, 'Rough weather. Try the treadmill or another hour.');
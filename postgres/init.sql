CREATE TABLE IF NOT EXISTS trips (

id VARCHAR(100),

vendor_id INTEGER,

pickup_datetime TIMESTAMP,

dropoff_datetime TIMESTAMP,

passenger_count INTEGER,

trip_duration INTEGER

);



CREATE TABLE IF NOT EXISTS monthly_summary (

month DATE,

trip_count INTEGER,

avg_trip_duration FLOAT,

avg_passenger_count FLOAT

);
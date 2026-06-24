import pandas as pd
import logging
import os


os.makedirs('/app/logs', exist_ok=True)


logging.basicConfig(

    filename='/app/logs/processing.log',

    level=logging.INFO,

    format='%(asctime)s - %(message)s'

)



print("Starting preprocessing...")


df = pd.read_csv('/app/data/raw/train.csv')



df.dropna(inplace=True)



df['pickup_datetime'] = pd.to_datetime(

    df['pickup_datetime']

)


df['month'] = df['pickup_datetime'].dt.to_period('M')



columns = [

'id',

'vendor_id',

'pickup_datetime',

'dropoff_datetime',

'passenger_count',

'trip_duration',

'month'

]


df = df[columns]



output = '/app/data/processed/cleaned_trips.csv'


df.to_csv(

output,

index=False

)



logging.info(

'Preprocessing completed'

)



print(

'cleaned_trips.csv generated'

)
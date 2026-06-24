import pandas as pd
import logging
import os



os.makedirs('/app/logs', exist_ok=True)


logging.basicConfig(

    filename='/app/logs/ingestion.log',

    level=logging.INFO,

    format='%(asctime)s - %(message)s'

)



print("\nStarting ingestion process...\n")


file_path = '/app/data/raw/train.csv'



try:


    df = pd.read_csv(file_path)



    logging.info("Dataset loaded successfully")


    print("Dataset loaded successfully")


    print(f"Number of rows : {len(df):,}")


    print(f"Number of columns : {len(df.columns)}")



    required_columns = [


        'pickup_datetime',

        'dropoff_datetime',

        'passenger_count',

        'trip_duration'


    ]



    missing = []



    for col in required_columns:


        if col not in df.columns:


            missing.append(col)




    if len(missing) > 0:


        logging.error(f'Missing columns : {missing}')


        print("Required columns missing")


    else:


        logging.info("Column validation successful")


        print("Column validation successful")



except Exception as e:


    logging.error(str(e))


    print(e)
import pandas as pd
from sqlalchemy import create_engine
import logging

#read input & anlyze
def extract(path:str):
    """Reads the raw sales csv file and returns dataframe"""
    try:
        df = pd.read_csv(path)
    except Exception as e:
        logging.error(f"error loading the csv file : {e}")
        raise
    else:
        print(df.shape)
        print(df.head(5))
        print(df.dtypes)
        print(df.isnull().sum())
        return df

#transformation
def transform(df):
    """Transforms the data by cleaning the nulls and changing the datatypes and returns a dataframe"""
    try:
        df['order_date'] = pd.to_datetime(df['order_date'])
        df.fillna({'customer_email':'unknown@email.com'}, inplace = True)
        df.fillna({'region':'Unknown'}, inplace = True )
        df = df.astype({'product': 'category', 'region' : 'category'})
        df['total_price'] = df['quantity']*df['unit_price']
    except Exception as e:
        logging.error(f"error transforming error:{e}")
        raise
    else:
        print(df.dtypes)
        print(df.isnull().sum())
        print(df.head(5))
        return df

#write the data to parquet
def load(df):
    """Loads the data to parquet and postgres"""
    try:
        df.to_parquet("data/processed/sales_cleaned.parquet", engine = 'pyarrow')
        print("successfully written the data to data/processed/sales_cleaned.parquet")
    except Exception as e:
        logging.error(f"error loading data into parquet: {e}")
        raise
    
    #write to postgres
    try:
        engine_sql = create_engine('postgresql://admin:admin123@localhost:5432/sales_db')
        df.to_sql('sales_clean', engine_sql, if_exists='replace', index = False)
        print("successfully written data to postgresql")
    except Exception as e:
        logging.error(f"Error loading data into postgres: {e}")
        raise

def run_pipeline(path):
    """Runs all the ETL function in an order"""
    df_source = extract(path)
    df1 = transform(df_source)
    load(df1)

source_path = "data/raw/sales.csv"
run_pipeline(source_path)
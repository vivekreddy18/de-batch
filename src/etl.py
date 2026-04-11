import pandas as pd
from sqlalchemy import create_engine

#read input & anlyze
df = pd.read_csv("data/raw/sales.csv")
print(df.shape)
print(df.head(5))
print(df.dtypes)
print(df.isnull().sum())

#transformation
df['order_date'] = pd.to_datetime(df['order_date'])
df.fillna({'customer_email':'unknown@email.com'}, inplace = True)
df.fillna({'region':'Unknown'}, inplace = True )
df = df.astype({'product': 'category', 'region' : 'category'})
df['total_price'] = df['quantity']*df['unit_price']
print(df.dtypes)
print(df.isnull().sum())
print(df.head(5))

#write the data to parquet
df.to_parquet("data/processed/sales_cleaned.parquet", engine = 'pyarrow')
print("successfully written the data to data/processed/sales_cleaned.parquet")
#write to postgres
engine_sql = create_engine('postgresql://admin:admin123@localhost:5432/sales_db')
df.to_sql('sales_clean', engine_sql, if_exists='replace', index = False)
print("successfully written data to postgresql")

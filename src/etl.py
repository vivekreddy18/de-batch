import pandas as pd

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
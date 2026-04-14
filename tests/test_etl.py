from src.etl import extract, transform

def test_extract():
    data = extract("data/raw/sales.csv")
    value = data.shape
    assert value[0] == 10 and value[1] == 8

def test_transform():
    data = extract("data/raw/sales.csv")
    t_data = transform(data)
    assert t_data.isnull().sum().sum() == 0

def test_total_price_calculation():
    data = extract("data/raw/sales.csv")
    df = transform(data)
    assert ('total_price' in df.columns) and (df['total_price'] == df['quantity'] * df['unit_price']).all()

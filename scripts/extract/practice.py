import pandas as pd

orders_columns = ['order_id', 'order_date',  'order_customer_id', 'order_status']

data =pd.read_csv('Data_Files/data/retail_db/orders/part-00000', names = orders_columns)

print(data)
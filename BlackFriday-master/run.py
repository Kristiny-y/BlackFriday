import pandas as pd
from sqlalchemy import create_engine

# 读取 CSV 文件，指定编码为 gbk
df = pd.read_csv(r'BlackFriday.csv', encoding='gbk')

# MySQL 数据库连接配置
user = 'root'
password = 'chenlinghui1'
host = 'localhost'
port = '3306'
database = 'userbehavior'

# 创建数据库连接引擎，使用 pymysql 作为 MySQL 驱动程序
engine = create_engine(f'mysql+pymysql://{user}:{password}@{host}:{port}/{database}')

# 将数据写入 MySQL 表，假设表名为 `black_friday`
table_name = 'black_friday'
df.to_sql(table_name, con=engine, if_exists='append', index=False)

print("数据已成功导入到 MySQL 数据库！")

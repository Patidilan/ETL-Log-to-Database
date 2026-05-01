import pandas as pd
from sqlalchemy import create_engine


with open('../data/sample_log.txt', 'r') as file:
    logs = file.readlines()

# Transform 
error_logs = [log.strip() for log in logs if "ERROR" in log]
df = pd.DataFrame(error_logs, columns=["error_log"])

#Load ke Database
engine = create_engine("mysql+pymysql://root:password@localhost:3306/etl_db")

df.to_sql("error_logs", con=engine, if_exists='replace', index=False)

print("Data berhasil masuk ke database!")
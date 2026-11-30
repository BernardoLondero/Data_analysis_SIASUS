import pandas as pd

# Lê apenas as primeiras 100 linhas para mapear as colunas instantaneamente
df = pd.read_csv('PARS2608.csv', sep=';', encoding='latin1', nrows=100, dtype=str)

# Gera o comando CREATE TABLE com todas as colunas como VARCHAR(50)
colunas_sql = ",\n    ".join([f"`{col.lower()}` VARCHAR(50)" for col in df.columns])
create_sql = f"CREATE TABLE IF NOT EXISTS PARS (\n    id_pars INT AUTO_INCREMENT PRIMARY KEY,\n    {colunas_sql}\n);"

print(create_sql)

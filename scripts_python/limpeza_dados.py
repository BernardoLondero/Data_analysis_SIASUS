import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from getpass import getpass
from mysql.connector import connect, Error

# Configuração visual padrão
sns.set_theme(style="darkgrid")
plt.rcParams["figure.figsize"] = (12, 5)

# 1. Conexão e leitura da VIEW pa_ijui
def usar_conexao(acao):
    try:
        with connect(
            host="192.168.56.104",               # Endereço do servidor MySQL
            port=3306,                 
            user="sakamoto", #input("Usuário: ")        # Solicita ao usuário o nome de login
            password="admin" #getpass("Senha: ")     # Solicita a senha de forma oculta
        ) as connection:
            print("Conexão estabelecida:", connection)
            return acao(connection)
    except Error as e:
        print("Ocorreu um erro ao conectar com o BD: ", e)


# 2. Carregar os dados da VIEW para um DataFrame
# Consulta SQL única para recuperar todas as colunas e linhas da VIEW.
def carregar_dados(connection):
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM SIASUS.pa_ijui")
        return pd.DataFrame(cursor.fetchall(), columns=cursor.column_names)

tabela = usar_conexao(carregar_dados)

# 3. Limpeza e Tipagem
colunas_num = ["pa_qtdpro", "pa_qtdapr", "pa_valpro", "pa_valapr", "Ano", "Mes"]
for col in colunas_num:
    tabela[col] = pd.to_numeric(tabela[col], errors="coerce").fillna(0)

# Tratamento de textos ausentes
for col in ["Estabelecimento", "Procedimento", "Ocupacao", "Diagnostico", "MunicipioPaciente"]:
    tabela[col] = tabela[col].fillna("Não informado").astype(str).str.strip()

# Conversão de idade
tabela["IdadeNumerica"] = pd.to_numeric(tabela["pa_idade"], errors="coerce")
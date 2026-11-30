# Etapa 2 - Análise exploratória e processamento de dados com Pandas

# 1. Fonte de dados: Estratégia A (VIEW)
# A VIEW deve realiza os relacionamentos com as tabelas descritivas e reduzir a base de dados apenas para os dados do Município de Ijuí (pa_ufmun = '431020').


# 2. Conexão com o MySQL
from getpass import getpass
from mysql.connector import connect, Error

def usar_conexao(acao):
    try:
        with connect(
            host="192.168.56.104",               # Endereço do servidor MySQL
            port=3306,                 
            user=input("Usuário: "),        # Solicita ao usuário o nome de login
            password=getpass("Senha: ")     # Solicita a senha de forma oculta
        ) as connection:
            print("Conexão estabelecida:", connection)
            return acao(connection)
    except Error as e:
        print("Ocorreu um erro ao conectar com o BD: ", e)


# 3. Carregar os dados da VIEW para um DataFrame
import pandas as pd

# Consulta SQL única para recuperar todas as colunas e linhas da VIEW.
def carregar_dados(connection):
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM SIASUS.pa_ijui")
        return pd.DataFrame(cursor.fetchall(), columns=cursor.column_names)

tabela = usar_conexao(carregar_dados)

print(tabela.head(10))


# 4. Exploração inicial - dimensão
print("Quantidade de linhas:", len(tabela))
print("Colunas disponíveis:", list(tabela.columns))
print(tabela.head(5))


# 5. Preparação dos tipos de dados
colunas_numericas = ["pa_qtdpro", "pa_qtdapr", "pa_valpro", "pa_valapr"]
for coluna in colunas_numericas:
    tabela[coluna] = pd.to_numeric(tabela[coluna])

print(tabela[colunas_numericas].head())


# 6. Estatísticas descritivas e distribuições de frequência
print(tabela[colunas_numericas].describe())
print("Estabelecimentos mais frequentes por número de registros:")
print(tabela["Estabelecimento"].value_counts().head(10))
print("Distribuição dos códigos de sexo presentes:")
print(tabela["pa_sexo"].value_counts())


# 7. Avaliação da qualidade dos dados
# Nulos/NaN, por coluna.
nulos = tabela.isna().sum().sort_values(ascending=False)
print(nulos.to_frame("Nulos"))


# 8. Indicadores gerais da produção ambulatorial
geral = pd.DataFrame([{
    "Registros": len(tabela),
    "QuantidadeApresentada": tabela["pa_qtdpro"].sum(),
    "QuantidadeAprovada": tabela["pa_qtdapr"].sum(),
    "ValorApresentado": tabela["pa_valpro"].sum(),
    "ValorAprovado": tabela["pa_valapr"].sum()
}])
print(geral)


# 9. Análise temporal - mês
mensal = (
    tabela.groupby(["Ano", "Mes"], dropna=False, as_index=False)
    .agg(Registros=("Procedimento", "size"),
         QuantidadeApresentada=("pa_qtdpro", "sum"),
         QuantidadeAprovada=("pa_qtdapr", "sum"),
         ValorApresentado=("pa_valpro", "sum"),
         ValorAprovado=("pa_valapr", "sum"))
    .sort_values(["Ano", "Mes"])
)


print("Produção mensal:")
print(mensal)


# 10. Produção por estabelecimento
estabelecimentos = (
    tabela.groupby("Estabelecimento", dropna=False, as_index=False)
    .agg(Registros=("Procedimento", "size"),
         QuantidadeApresentada=("pa_qtdpro", "sum"),
         QuantidadeAprovada=("pa_qtdapr", "sum"),
         ValorApresentado=("pa_valpro", "sum"),
         ValorAprovado=("pa_valapr", "sum"))
    .sort_values("QuantidadeAprovada", ascending=False)
)

print(estabelecimentos.head(10))
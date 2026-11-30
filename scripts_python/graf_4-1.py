from limpeza_dados import *

# Eixo 4: Fluxos Regionais e Acesso
# Gráfico 4.1 — Municípios de origem dos pacientes atendidos em Ijuí (Top 10 externos)

mun_externos = (
    tabela[~tabela["MunicipioPaciente"].str.upper().isin(["IJUI", "IJUÍ", "INVALIDO", "NÃO INFORMADO"])]
    .groupby("MunicipioPaciente")["pa_qtdapr"]
    .sum()
    .nlargest(10)
    .sort_values()
)

plt.figure(figsize=(10, 5))
mun_externos.plot(kind="barh", color="darkorange")
plt.title("4.1 - Top 10 Municípios de Origem dos Pacientes (Exceto Ijuí)")
plt.xlabel("Quantidade de Procedimentos Aprovados")
plt.ylabel("")
plt.tight_layout()
plt.show()
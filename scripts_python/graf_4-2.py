from limpeza_dados import *

# Gráfico 4.2 — Proporção de atendimentos de moradores de Ijuí vs. Outros Municípios

origem = np.where(tabela["MunicipioPaciente"].str.upper().isin(["IJUI", "IJUÍ"]), "Moradores de Ijuí", "Outros Municípios")
dados_4_2 = tabela.groupby(origem)["pa_qtdapr"].sum()

plt.figure(figsize=(7, 5))
dados_4_2.plot(kind="pie", autopct="%1.1f%%", startangle=90, colors=["#2b5c8f", "#f28e2b"])
plt.title("4.2 - Proporção de Atendimentos: Residentes de Ijuí vs. Outros Municípios")
plt.ylabel("")
plt.tight_layout()
plt.show()
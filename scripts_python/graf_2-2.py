from limpeza_dados import *

# Gráfico 2.2 — Comparação: Volume de procedimentos aprovados x produzidos

comp_estab = tabela.groupby("Estabelecimento")[["pa_qtdpro", "pa_qtdapr"]].sum().nlargest(8, "pa_qtdpro").sort_values("pa_qtdapr")

ax = comp_estab.plot(kind="barh", figsize=(11, 5), color=["#e15759", "#4e79a7"])
plt.title("2.2 - Procedimentos Produzidos x Aprovados por Estabelecimento (Top 8)")
plt.xlabel("Quantidade de Procedimentos")
plt.ylabel("")
plt.legend(["Produzidos (Apresentados)", "Aprovados"])
plt.tight_layout()
plt.show()
from limpeza_dados import *

# Eixo 2: Produção por Estabelecimento de Saúde
# Gráfico 2.1 — Ranking de produção dos estabelecimentos (Top 10)

rank_estab = tabela.groupby("Estabelecimento")["pa_qtdapr"].sum().nlargest(10).sort_values()

plt.figure(figsize=(10, 5))
rank_estab.plot(kind="barh", color="teal")
plt.title("2.1 - Ranking de Produção Aprovada por Estabelecimento (Top 10)")
plt.xlabel("Quantidade Aprovada")
plt.ylabel("")
plt.tight_layout()
plt.show()
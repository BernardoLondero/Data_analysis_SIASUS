from limpeza_dados import *

# Gráfico 1.2 — Distribuição por especialidade/procedimento (Top 10)
top_proc = tabela.groupby("Procedimento")["pa_qtdapr"].sum().nlargest(10).sort_values()

plt.figure(figsize=(10, 5))
top_proc.plot(kind="barh", color="steelblue")
plt.title("1.2 - Top 10 Procedimentos Realizados (Quantidade Aprovada)")
plt.xlabel("Quantidade Aprovada")
plt.ylabel("")
plt.tight_layout()
plt.show()
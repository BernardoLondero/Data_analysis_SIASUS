from limpeza_dados import *

# Gráfico 5.2 — Diferença financeira entre produzidos e aprovados por estabelecimento (Top 8)

diff_fin = tabela.groupby("Estabelecimento")[["pa_valpro", "pa_valapr"]].sum()
diff_fin["Diferenca_RS"] = diff_fin["pa_valpro"] - diff_fin["pa_valapr"]
top_diff_fin = diff_fin[diff_fin["Diferenca_RS"] > 0]["Diferenca_RS"].nlargest(8).sort_values()

plt.figure(figsize=(10, 5))
top_diff_fin.plot(kind="barh", color="firebrick")
plt.title("5.2 - Diferença Financeira (Produzido - Aprovado) por Estabelecimento")
plt.xlabel("Valor Não Aprovado (R$)")
plt.ylabel("")
plt.tight_layout()
plt.show()
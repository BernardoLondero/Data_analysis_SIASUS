from limpeza_dados import *

# Eixo 5: Recursos Financeiros
# Gráfico 5.1 — Total de valores aprovados pelo SUS x valores produzidos

fin_totais = pd.Series({
    "Valor Produzido (R$)": tabela["pa_valpro"].sum(),
    "Valor Aprovado SUS (R$)": tabela["pa_valapr"].sum()
})

plt.figure(figsize=(7, 5))
ax = fin_totais.plot(kind="bar", color=["#e15759", "#59a14f"], rot=0)
plt.title("5.1 - Comparativo Financeiro Total: Produzido vs. Aprovado")
plt.ylabel("Valor (R$)")
for p in ax.patches:
    ax.annotate(f"R$ {p.get_height():,.2f}", (p.get_x() + p.get_width()/2., p.get_height()), ha="center", va="bottom")
plt.tight_layout()
plt.show()
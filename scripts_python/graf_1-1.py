from limpeza_dados import *

# Eixo 1: Volume e Perfil dos Procedimentos
# Gráfico 1.1 — Volume no último mês, bimestre e trimestre

ultimo = tabela.sort_values(["Ano", "Mes"]).iloc[-1]
dados_1_1 = pd.Series({
    f"Último Mês ({int(ultimo['Mes'])}/{int(ultimo['Ano'])})": tabela[(tabela["Ano"] == ultimo["Ano"]) & (tabela["Mes"] == ultimo["Mes"])]["pa_qtdapr"].sum(),
    f"Último Bimestre ({ultimo['AnoBimestre']})": tabela[tabela["AnoBimestre"] == ultimo["AnoBimestre"]]["pa_qtdapr"].sum(),
    f"Último Trimestre ({ultimo['AnoTrimestre']})": tabela[tabela["AnoTrimestre"] == ultimo["AnoTrimestre"]]["pa_qtdapr"].sum()
})

plt.figure(figsize=(8, 5))
ax = dados_1_1.plot(kind="bar", color=["#4e79a7", "#59a14f", "#f28e2b"], rot=0)
plt.title("1.1 - Volume de Procedimentos Aprovados (Mês, Bimestre e Trimestre)")
plt.ylabel("Quantidade Aprovada")
for p in ax.patches:
    ax.annotate(f"{int(p.get_height()):,}", (p.get_x() + p.get_width()/2., p.get_height()), ha="center", va="bottom")
plt.tight_layout()
plt.show()

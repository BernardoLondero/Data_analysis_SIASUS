from limpeza_dados import *

# Gráfico 6.2 — Saúde mental: atendimentos psiquiátricos e psicológicos

mask_mental = (
    tabela["Estabelecimento"].str.contains("CAPS|PSICOSSOCIAL", case=False, na=False) |
    tabela["Ocupacao"].str.contains("PSIQUIATRA|PSICOLOGO", case=False, na=False)
)
resumo_mental = tabela[mask_mental].groupby("Estabelecimento")["pa_qtdapr"].sum().nlargest(8).sort_values()

plt.figure(figsize=(10, 5))
resumo_mental.plot(kind="barh", color="mediumpurple")
plt.title("6.2 - Saúde Mental: Produção Aprovada por Estabelecimento/CAPS")
plt.xlabel("Quantidade Aprovada")
plt.ylabel("")
plt.tight_layout()
plt.show()
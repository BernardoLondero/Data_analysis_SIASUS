from limpeza_dados import *

# Gráfico 1.3 — Evolução temporal (picos e quedas na demanda)

evolucao = tabela.groupby(["Ano", "Mes"], as_index=False)["pa_qtdapr"].sum().sort_values(["Ano", "Mes"])
evolucao["Competencia"] = evolucao["Ano"].astype(int).astype(str) + "-" + evolucao["Mes"].astype(int).astype(str).str.zfill(2)

plt.figure(figsize=(10, 4))
plt.plot(evolucao["Competencia"], evolucao["pa_qtdapr"], marker="o", linewidth=2, color="darkblue")
plt.title("1.3 - Evolução Temporal da Demanda Ambulatorial (Aprovada)")
plt.xlabel("Competência (Ano-Mês)")
plt.ylabel("Quantidade Aprovada")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


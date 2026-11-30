from limpeza_dados import *

# Gráfico 5.3 — Evolução do gasto médio por procedimento ambulatorial

gasto_mensal = tabela.groupby(["Ano", "Mes"], as_index=False).agg(ValApr=("pa_valapr", "sum"), QtdApr=("pa_qtdapr", "sum")).sort_values(["Ano", "Mes"])
gasto_mensal["Competencia"] = gasto_mensal["Ano"].astype(int).astype(str) + "-" + gasto_mensal["Mes"].astype(int).astype(str).str.zfill(2)
gasto_mensal["TicketMedio"] = np.where(gasto_mensal["QtdApr"] > 0, gasto_mensal["ValApr"] / gasto_mensal["QtdApr"], 0)

plt.figure(figsize=(10, 4))
plt.plot(gasto_mensal["Competencia"], gasto_mensal["TicketMedio"], marker="s", color="purple", linewidth=2)
plt.title("5.3 - Evolução do Gasto Médio por Procedimento Aprovado (R$)")
plt.xlabel("Competência (Ano-Mês)")
plt.ylabel("Gasto Médio (R$)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
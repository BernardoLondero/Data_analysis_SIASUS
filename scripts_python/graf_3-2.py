from limpeza_dados import *

# Gráfico 3.2 — Principais diagnósticos (CID) atendidos

cids_validos = tabela[~tabela["pa_cidpri"].isin(["", "0000", "Não informado"]) & tabela["pa_cidpri"].notna()]
top_cids = cids_validos["Diagnostico"].value_counts().head(10).sort_values()

plt.figure(figsize=(10, 5))
top_cids.plot(kind="barh", color="darkslateblue")
plt.title("3.2 - Top 10 Diagnósticos (CID-10) Mais Frequentes")
plt.xlabel("Número de Registros")
plt.ylabel("")
plt.tight_layout()
plt.show()


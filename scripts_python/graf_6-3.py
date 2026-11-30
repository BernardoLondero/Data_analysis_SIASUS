from limpeza_dados import *

# Gráfico 6.3 — Atenção básica e acompanhamento de doenças crônicas

# Filtra CIDs de Hipertensão (I10-I15) e Diabetes (E10-E14)
mask_cronicas = tabela["pa_cidpri"].str.startswith(("I10", "I11", "I12", "I13", "I15", "E10", "E11", "E12", "E13", "E14"), na=False)
resumo_cronicas = tabela[mask_cronicas]["Diagnostico"].value_counts().head(8).sort_values()

plt.figure(figsize=(10, 5))
resumo_cronicas.plot(kind="barh", color="crimson")
plt.title("6.3 - Atenção Básica e Crônicas: Atendimentos por Hipertensão e Diabetes")
plt.xlabel("Quantidade de Registros")
plt.ylabel("")
plt.tight_layout()
plt.show()
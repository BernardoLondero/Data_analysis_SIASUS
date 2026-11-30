from limpeza_dados import *

# Eixo 3: Perfil Demográfico e Epidemiológico
# Gráfico 3.1 — Distribuição por sexo e faixa etária

df_demo = tabela[tabela["IdadeNumerica"].between(0, 120)].copy()
df_demo["FaixaEtaria"] = pd.cut(df_demo["IdadeNumerica"], bins=[-1, 17, 39, 59, 79, 120], labels=["0-17", "18-39", "40-59", "60-79", "80+"])
matriz_demo = pd.crosstab(df_demo["FaixaEtaria"], df_demo["pa_sexo"])

plt.figure(figsize=(8, 5))
sns.heatmap(matriz_demo, annot=True, fmt="d", cmap="Blues")
plt.title("3.1 - Distribuição dos Atendimentos por Faixa Etária e Sexo")
plt.xlabel("Sexo")
plt.ylabel("Faixa Etária (anos)")
plt.tight_layout()
plt.show()
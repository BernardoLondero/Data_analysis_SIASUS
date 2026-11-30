# Análise de Dados do SIASUS para Apoio à Gestão Municipal de Saúde: Ijuí/RS

Repositório destinado ao armazenamento de artefatos, códigos-fonte, scripts SQL, conjuntos de dados e documentação do trabalho de análise da produção ambulatorial do SUS (SIASUS/DATASUS) do município de **Ijuí/RS**.

A investigação integra o escopo da disciplina **Programação para Ciência de Dados** e busca transformar registros históricos do SIASUS em indicadores e visualizações que subsidiem o planejamento, o monitoramento e a avaliação dos serviços ambulatoriais pela Secretaria Municipal de Saúde.

## 1. Protocolo de Trabalho e Parâmetros

O trabalho foi estruturado em três etapas interdependentes (banco de dados, análise exploratória e visualização). A tabela a seguir especifica os elementos que compõem o desenho da solução:

| Elemento do Protocolo | Requisito / Definição |
|---|---|
| Fonte dos dados | DATASUS / Ministério da Saúde, Sistema de Informações Ambulatoriais do SUS (SIASUS) |
| Recorte geográfico | Estabelecimentos de Ijuí/RS (código IBGE `431020`, filtro `pa_ufmun = '431020'`) |
| Período analisado | 08/2026 |
| Tabela de fatos | `PARS` (produção ambulatorial do RS) |
| Tabelas descritivas | `CADGERRS`, `PROCEDIMENTO`, `CBO`, `S_CID`, `MUNICIPIO`, `MICRO`, `RL_MUNICIPIO_MICRO` |
| Dimensão temporal | `DIMTEMPO`, gerada por `gerar_dimtempo.sql` (mês, bimestre, trimestre e semestre, de 2010-01 ao mês corrente) |
| Conversão dos arquivos | `.dbc` → `.dbf` pelo TABWIN (DATASUS) |
| Carga no banco | Scripts `INSERT` para tabelas pequenas; `LOAD DATA INFILE` a partir de CSV para a `PARS` |
| SGBD | MySQL 8 (banco `SIASUS`) |
| Camada de análise | VIEW `pa_ijui` (filtra Ijuí e resolve os `JOIN`s) consumida via Pandas |
| Indicadores de produção | Quantidade apresentada (`pa_qtdpro`) e aprovada (`pa_qtdapr`); valor apresentado (`pa_valpro`) e aprovado (`pa_valapr`) |
| Codificação dos dados | latin1 (padrão dos arquivos do DATASUS) |

### Fontes e volume das tabelas

| Tabela | Arquivos de origem | Descrição | Registros |
|---|---|---|---|
| `PARS` | `PARS2608` (`.dbc` → `.dbf` → `.csv`) | Produção ambulatorial (RS) | _4,040,363_ |
| `CADGERRS` | `CADGERRS.dbc` / `.dbf` / `.sql` | Cadastro de estabelecimentos (CNES) | 55.950 |
| `PROCEDIMENTO` | `TB_SIGTAW.dbc` / `.dbf`, `PROCEDIMENTO.sql` | Tabela de procedimentos (SIGTAP) | 5.736 |
| `CBO` | `CBO.dbc` / `.dbf` / `.sql` | Classificação Brasileira de Ocupações | 2.813 |
| `S_CID` | `S_CID.dbc` / `.DBF` / `.sql` | CID-10 (diagnósticos) | 14.705 |
| `MUNICIPIO` | `tb_municip.dbf`, `MUNICIPIO.sql` | Municípios (IBGE) | 5.635 |
| `MICRO` | `tb_micibge.dbf`, `MICRO.sql` | Microrregiões IBGE | 584 |
| `RL_MUNICIPIO_MICRO` | `rl_municip_micibge.dbf`, `RL_MUNICIPIO_MICRO.sql` | Relação município × microrregião | 5.597 |

### Modelo de relacionamentos

| Coluna em `PARS` | Tabela | Chave | Uso na VIEW |
|---|---|---|---|
| `pa_coduni` | `CADGERRS` | `cnes` | Estabelecimento de saúde |
| `pa_proc_id` | `PROCEDIMENTO` | `ip_cod` | Procedimento ambulatorial |
| `pa_cbocod` | `CBO` | `cbo` | Ocupação do profissional |
| `pa_cidpri` | `S_CID` | `cd_cod` | Diagnóstico principal |
| `pa_ufmun` | `MUNICIPIO` | `co_municip` | Município do estabelecimento |
| `pa_munpcn` | `MUNICIPIO` | `co_municip` | Município do paciente |
| `pa_mvm` | `DIMTEMPO` | `anomes` | Mês de movimento (AAAAMM) |

A VIEW `pa_ijui` expõe: `Ano`, `Mes`, `AnoBimestre`, `AnoTrimestre`, `Estabelecimento`, `Procedimento`, `Ocupacao`, `pa_sexo`, `pa_idade`, `pa_cidpri`, `Diagnostico`, `MunicipioEstabelecimento`, `MunicipioPaciente`, `pa_qtdpro`, `pa_qtdapr`, `pa_valpro` e `pa_valapr`. Como usa `LEFT JOIN`, registros sem correspondência nas tabelas descritivas permanecem com valores nulos nessas colunas.

### Controle de Equivalência do Ambiente

Para garantir a reprodutibilidade dos resultados:

- **Banco de dados:** MySQL 8.x, necessário para as colunas geradas e a CTE recursiva de `gerar_dimtempo.sql`.
- **Ambiente Python:** Python 3.9 ou superior com as bibliotecas listadas na seção 2.
- **Codificação:** latin1 em toda a carga e nas consultas; usar outra codificação no cliente pode corromper caracteres acentuados.
- **Servidor:** o endereço do MySQL está definido em `etapa2.py` (`host="192.168.56.104"`, porta `3306`) e deve ser ajustado ao ambiente de quem executa.

## 2. Pré-requisitos e Dependências

Para executar a carga, o processamento e a análise são necessários o MySQL 8, a linguagem Python e as bibliotecas de ciência de dados. As dependências Python podem ser instaladas via `pip`:

```bash
pip install pandas mysql-connector-python matplotlib seaborn 
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from getpass import getpass
from mysql.connector import connect, Error
```

> `matplotlib` e `seaborn` são destinadas à etapa de visualização. O TABWIN só é necessário para repetir a conversão `.dbc` → `.dbf`. O `LOAD DATA INFILE` exige permissão `FILE` e que o CSV esteja na pasta definida em `secure_file_priv` (`SHOW VARIABLES LIKE 'secure_file_priv';`).

## 3. Guia de Reprodução Passo a Passo

A reprodução é realizada em etapas sequenciais: criação do banco, carga das tabelas auxiliares, carga da tabela de fatos, criação da VIEW e análise.

### 3.1 Criar o banco de dados

```sql
CREATE DATABASE IF NOT EXISTS SIASUS DEFAULT CHARACTER SET latin1;
USE SIASUS;
```

### 3.2 Carregar as tabelas auxiliares

```bash
mysql -u <usuario> -p --default-character-set=latin1 SIASUS < PROCEDIMENTO.sql
mysql -u <usuario> -p --default-character-set=latin1 SIASUS < MUNICIPIO.sql
mysql -u <usuario> -p --default-character-set=latin1 SIASUS < MICRO.sql
mysql -u <usuario> -p --default-character-set=latin1 SIASUS < RL_MUNICIPIO_MICRO.sql
mysql -u <usuario> -p --default-character-set=latin1 SIASUS < CBO.sql
mysql -u <usuario> -p --default-character-set=latin1 SIASUS < S_CID.sql
mysql -u <usuario> -p --default-character-set=latin1 SIASUS < CREATE_CADGERRS.sql
mysql -u <usuario> -p --default-character-set=latin1 SIASUS < CADGERRS.sql
mysql -u <usuario> -p SIASUS < gerar_dimtempo.sql
```

> `CADGERRS.sql` contém apenas `INSERT`; a estrutura da tabela está em `CREATE_CADGERRS.sql`, que deve ser executado antes.

### 3.3 Criar e carregar a tabela `PARS`

```bash
python ddl_PARS.py       # imprime o CREATE TABLE da PARS (executar a saída no MySQL)
python df_check.py       # (opcional) confere linhas e colunas do CSV
```

Em seguida, importar o CSV em lote pelo cliente `mysql` na linha de comando, ajustando o caminho e o separador ao arquivo:

```sql
LOAD DATA INFILE 'C:/ProgramData/MySQL/MySQL Server 8.0/Uploads/PARS2608.csv'
INTO TABLE pars
CHARACTER SET latin1
FIELDS TERMINATED BY ',' ENCLOSED BY '"'
LINES TERMINATED BY '\r\n'
IGNORE 1 ROWS;
```

> O `ddl_PARS.py` lê o CSV com `sep=';'`. O separador do `FIELDS TERMINATED BY` deve coincidir com o do arquivo.

### 3.4 Criar a VIEW e validar a carga

```bash
mysql -u <usuario> -p SIASUS < view.sql
```

```sql
SELECT COUNT(*) FROM PARS;
SELECT COUNT(*) FROM pa_ijui;
SELECT * FROM pa_ijui LIMIT 5;
SELECT COUNT(*) AS total_meses, MIN(di) AS inicio, MAX(di) AS fim FROM DIMTEMPO;
```

### 3.5 Executar a análise exploratória

```bash
python etapa2.py
```

O script solicita usuário e senha do MySQL no terminal e lê os dados de `SIASUS.pa_ijui`. Ele realiza:

1. carga da VIEW em um `DataFrame` e exploração inicial (linhas, colunas e amostra);
2. conversão de tipos das colunas numéricas;
3. estatísticas descritivas e distribuições de frequência (estabelecimentos e sexo);
4. avaliação da qualidade dos dados (nulos por coluna);
5. indicadores gerais da produção ambulatorial;
6. análise temporal mensal;
7. ranking de produção por estabelecimento.

### 3.6 Visualização e interpretação dos resultados

Os gráficos e a interpretação dos resultados são apresentados ao professor na aula, com demonstração do ambiente. Este repositório contém apenas os scripts SQL, o código Python e as tabelas de dados.

## 4. Equipe e Integrantes

Este projeto foi desenvolvido colaborativamente por:

- [Bernardo Londero](https://github.com/BernardoLondero)
- [Gabriel Boelter Cervi](https://github.com/gabrielbcervi)
- [Gustavo Baptista](https://github.com/SakamotoGB)

## Referências

- DATASUS, Sistema de Informações Ambulatoriais do SUS (SIASUS): <https://datasus.saude.gov.br>
- MySQL 8.4, `LOAD DATA`: <https://dev.mysql.com/doc/refman/8.4/en/load-data.html>

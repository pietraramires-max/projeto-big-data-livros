# Pipeline de Big Data — Análise de Livros Amazon

## 1. Descrição do projeto

Este projeto foi desenvolvido com o objetivo de construir um pipeline de Big Data para ingestão, armazenamento, processamento, análise e visualização de dados de livros comercializados pela Amazon em diferentes países.

O conjunto de dados contém informações sobre livros relacionados principalmente às áreas de Machine Learning e Data Science, incluindo título, autores, preço, avaliação, número de avaliações, data de publicação, país e moeda.

A solução utiliza uma arquitetura baseada no modelo Medallion, organizando os dados nas camadas Landing, Bronze, Silver e Gold.

O fluxo geral do projeto é:

Dataset → Ingestão → Landing → Bronze → Silver → Gold → Consulta/Serving → Dashboard

---

## 2. Problema

Bibliotecas, universidades e outras instituições precisam selecionar livros para aquisição e atualização de seus acervos, porém a grande quantidade de títulos disponíveis pode tornar esse processo complexo.

Este projeto utiliza dados de livros comercializados pela Amazon para produzir indicadores que possam auxiliar na análise e seleção de títulos.

São consideradas informações como:

- preço;
- avaliação dos leitores;
- número de avaliações;
- ano de publicação;
- país;
- moeda;
- popularidade dos títulos.

A solução funciona como ferramenta de apoio à decisão e não pretende substituir a avaliação de bibliotecários, professores ou especialistas.

---

## 3. Fonte dos dados

Foi utilizado o dataset:

**ML and DS Books on Amazon (14 countries)**

Fonte: Kaggle.

O arquivo original utilizado pelo pipeline é:

`amazon_ml_ds_books.csv`

Quantidade inicial:

**8.429 registros**

Principais atributos:

- Title
- Authors
- Price
- Stars
- Number of Reviews
- Published Date
- Country
- Currency

---

## 4. Arquitetura

A arquitetura do projeto segue o fluxo:

```text
Kaggle / CSV
      ↓
Python + Boto3
      ↓
MinIO / Landing
      ↓
Apache Spark
      ↓
Bronze
      ↓
PySpark
      ↓
Silver ─────→ Quarentena
      ↓
PySpark
      ↓
Gold
      ↓
DuckDB / PostgreSQL
      ↓
Metabase
      ↓
Dashboard
```

### Camadas

**Landing**

Armazena o arquivo CSV original, sem transformação.

**Bronze**

Preserva os dados de origem e adiciona metadados de ingestão, como:

- `_ingest_ts`
- `_source_file`

**Silver**

Contém os dados após aplicação das regras de qualidade, padronização, validação e remoção de duplicidades.

**Quarentena**

Recebe registros que não atendem às regras de qualidade estabelecidas.

**Gold**

Contém dados agregados e preparados para consultas analíticas e construção do dashboard.

---

## 5. Tecnologias utilizadas

O projeto utiliza:

- Python
- Boto3
- Apache Spark
- PySpark
- MinIO
- Parquet
- DuckDB
- PostgreSQL
- Metabase
- Docker
- Docker Compose
- Jupyter Notebook

A orquestração com Apache Airflow faz parte da arquitetura do projeto e deverá controlar a sequência das etapas do pipeline.

---

## 6. Estrutura do projeto

```text
projeto-big-data-livros/
│
├── data/
│   ├── raw/
│   │   └── amazon_ml_ds_books.csv
│   └── sample/
│
├── ingestion/
│   └── ingest.py
│
├── processing/
│   └── README.md
│
├── notebooks/
│   ├── 01_pipeline_livros.ipynb
│   ├── 01_teste_spark.ipynb
│   └── 02_bronze.ipynb
│
├── orchestration/
│   └── README.md
│
├── queries/
│   └── consultas_duckdb.sql
│
├── dashboard/
│   └── README.md
│
├── infrastructure/
│   └── README.md
│
├── tests/
│   └── test_dataset.py
│
├── docs/
│   ├── arquitetura/
│   └── evidencias/
│
├── docker-compose.yml
├── requirements.txt
└── README.md
```

---

## 7. Pré-requisitos

Para executar o projeto localmente é necessário possuir:

- Docker Desktop
- Docker Compose
- Python
- Git
- navegador web

Recomenda-se utilizar pelo menos 4 GB de memória disponível para os containers.

---

## 8. Instalação

Clone ou baixe o repositório e acesse a pasta do projeto.

Exemplo:

```powershell
cd C:\Projetos\projeto-big-data-livros
```

Suba os serviços:

```powershell
docker compose up -d
```

Verifique:

```powershell
docker compose ps
```

---

## 9. Serviços

Os principais serviços utilizados no ambiente são:

| Serviço | Porta |
|---|---:|
| Jupyter | 8888 |
| Spark UI | 8080 |
| MinIO API | 9000 |
| MinIO Console | 9001 |
| PostgreSQL BI | 5436 |
| Metabase | 3000 |

---

## 10. Execução do pipeline

### 10.1 Ingestão

O script de ingestão está localizado em:

```text
ingestion/ingest.py
```

Ele envia o dataset original para a área Landing do MinIO.

### 10.2 Bronze

A camada Bronze recebe os registros originais e acrescenta metadados de origem e ingestão.

Quantidade processada:

**8.429 registros**

### 10.3 Silver

Na camada Silver são aplicadas regras de:

- conversão de tipos;
- tratamento de valores ausentes;
- validação;
- padronização;
- remoção de duplicidades;
- controle de qualidade.

Resumo do processamento:

```text
Total recebido:                  8.429
Válidos antes da deduplicação:   8.102
Enviados para quarentena:          327
Duplicados removidos:            1.499
Registros finais da Silver:      6.603
```

Validação:

```text
8.429 = 8.102 + 327
```

### 10.4 Quarentena

Os registros inválidos são direcionados para uma área de quarentena.

Entre os problemas identificados estão:

- moeda ausente;
- país inválido;
- estrelas inválidas;
- título ausente.

Resumo:

| Motivo | Registros |
|---|---:|
| moeda_ausente | 189 |
| pais_invalido | 128 |
| estrelas_invalidas | 8 |
| titulo_ausente | 2 |
| **Total** | **327** |

### 10.5 Gold

A camada Gold contém as estruturas analíticas:

- `indicadores_gerais`
- `livros_por_pais`
- `livros_por_ano`
- `top_livros`

Resultados validados:

```text
Indicadores: 1
Países: 14
Anos: 23
Top livros: 20
```

---

## 11. Consultas

O projeto utiliza consultas analíticas sobre os dados processados.

As consultas disponíveis são armazenadas em:

```text
queries/consultas_duckdb.sql
```

O DuckDB pode ser utilizado para realizar consultas SQL sobre os arquivos analíticos armazenados em formato Parquet.

O PostgreSQL é utilizado como camada de serving para disponibilizar os resultados analíticos ao Metabase.

---

## 12. Indicadores produzidos

Entre os principais indicadores disponibilizados estão:

- total de livros analisados;
- preço médio;
- avaliação média;
- quantidade de livros por país;
- quantidade de livros publicados por ano;
- livros com maior número de avaliações.

No conjunto de dados tratado foram obtidos:

| Indicador | Resultado |
|---|---:|
| Total de livros analisados | 6.603 |
| Preço médio | 126,52 |
| Avaliação média | 4,4 |

---

## 13. Dashboard

Foi desenvolvido no Metabase o:

**Dashboard — Análise de Livros Amazon**

O dashboard apresenta:

- Total de Livros Analisados;
- Preço Médio dos Livros;
- Avaliação Média dos Livros;
- Quantidade de Livros por País;
- Quantidade de Livros Publicados por Ano;
- Top Livros por Número de Avaliações.

As evidências do dashboard devem ser armazenadas em:

```text
docs/evidencias/
```

---

## 14. Monitoramento

O processamento Spark pode ser acompanhado pela Spark UI.

A interface está disponível durante a execução em:

```text
http://localhost:8080
```

Os logs dos containers também podem ser consultados com:

```powershell
docker compose logs
```

Para acompanhar um serviço específico:

```powershell
docker compose logs -f NOME_DO_SERVICO
```

A execução das tarefas orquestradas deverá ser monitorada posteriormente pelos logs e pela interface do Apache Airflow.

---

## 15. Evidências

As evidências de execução do projeto serão armazenadas em:

```text
docs/evidencias/
```

Devem incluir:

1. containers em execução;
2. ingestão dos dados;
3. arquivo na Landing;
4. dados da Bronze;
5. processamento da Silver;
6. registros em quarentena;
7. indicadores da Gold;
8. consultas realizadas;
9. execução da orquestração;
10. logs;
11. dashboard do Metabase.

---

## 16. Dificuldades encontradas

Durante o desenvolvimento foram encontrados desafios relacionados a:

- configuração do Docker e Docker Compose;
- localização do arquivo CSV;
- comunicação entre containers;
- integração do Spark com o MinIO;
- configuração do acesso S3A;
- identificação e tratamento de registros inválidos;
- remoção de registros duplicados;
- leitura dos arquivos Parquet pelo mecanismo de consulta;
- configuração do PostgreSQL;
- conexão entre PostgreSQL e Metabase;
- configuração das visualizações no Metabase.

Os problemas foram analisados e corrigidos progressivamente durante o desenvolvimento do pipeline.

---

## 17. Limitações conhecidas

O dataset apresenta diferenças entre países, moedas e disponibilidade de determinados atributos.

Alguns registros não possuem avaliação, data de publicação ou outras informações completas.

Os preços também estão representados em moedas diferentes. Portanto, a comparação direta entre preços médios de países distintos deve ser realizada com cautela, pois o projeto não realiza conversão cambial para uma moeda única.

O número de avaliações é utilizado como indicador de popularidade, mas não representa necessariamente qualidade ou adequação acadêmica do livro.

---

## 18. Encerramento do ambiente

Para parar os containers:

```powershell
docker compose stop
```

Para remover os containers e a rede criada pelo Docker Compose:

```powershell
docker compose down
```

Para remover também os volumes persistentes:

```powershell
docker compose down -v
```

**Atenção:** o comando com `-v` remove os volumes associados ao ambiente e pode apagar dados persistidos nos serviços.

---

## 19. Resultado

O projeto implementa um pipeline de dados baseado no modelo Medallion, realizando ingestão, armazenamento, processamento, validação de qualidade, criação de indicadores e disponibilização dos resultados para análise.

A solução transforma dados brutos de livros da Amazon em informações estruturadas que podem apoiar análises relacionadas a preços, avaliações, popularidade, países e evolução das publicações.

---

# Como executar o pipeline

Esta seção apresenta o passo a passo necessário para executar o pipeline completo do projeto.

## 1. Pré-requisitos

Para executar o projeto é necessário ter instalado:

- Git
- Docker Desktop
- Docker Compose

## 2. Clonar o repositório

```bash
git clone https://github.com/pietraramires-max/projeto-big-data-livros.git
cd projeto-big-data-livros
```

## 3. Subir o ambiente

Execute:

```bash
docker compose up -d
```

Verifique se os serviços estão ativos:

```bash
docker compose ps
```

O ambiente é composto por:

- MinIO
- Apache Spark / Jupyter
- Apache Airflow
- PostgreSQL
- Metabase

## 4. Arquitetura do pipeline

O projeto utiliza a arquitetura Medallion:

```text
Fonte de dados
      ↓
Landing / MinIO
      ↓
Bronze
      ↓
Silver
      ↓
Gold
      ↓
Consulta / PostgreSQL
      ↓
Metabase
```

### Landing

Armazena os dados brutos antes das transformações.

### Bronze

Realiza a ingestão e preservação dos dados provenientes da Landing.

### Silver

Executa limpeza, padronização, conversão de tipos e tratamento de inconsistências.

### Gold

Produz dados tratados, agregações e indicadores preparados para análise.

## 5. Executar o pipeline

O pipeline pode ser executado por meio do Apache Airflow.

Acesse:

```text
http://localhost:8081
```

Credenciais:

```text
Usuário: admin
Senha: admin
```

Na interface do Airflow, localize a DAG:

```text
pipeline_big_data_livros
```

Ative a DAG e clique em **Trigger DAG**.

A sequência de processamento é:

```text
bronze → silver → gold
```

A execução estará concluída quando as três tarefas estiverem com status `success`.

## 6. Execução pelo Spark

As etapas também podem ser executadas diretamente utilizando Spark.

### Bronze

```bash
docker compose exec jupyter /usr/local/spark/bin/spark-submit --packages org.apache.hadoop:hadoop-aws:3.3.4 /home/jovyan/processing/pipeline_tasks.py bronze
```

### Silver

```bash
docker compose exec jupyter /usr/local/spark/bin/spark-submit --packages org.apache.hadoop:hadoop-aws:3.3.4 /home/jovyan/processing/pipeline_tasks.py silver
```

### Gold

```bash
docker compose exec jupyter /usr/local/spark/bin/spark-submit --packages org.apache.hadoop:hadoop-aws:3.3.4 /home/jovyan/processing/pipeline_tasks.py gold
```

## 7. Indicadores produzidos

A camada Gold disponibiliza dados e indicadores para análise, incluindo:

- quantidade de livros por país;
- livros por ano;
- ranking dos principais livros;
- preço médio;
- avaliação média;
- quantidade de avaliações;
- classificação de preço;
- classificação de popularidade.

## 8. Consultar os dados

### MinIO

Console:

```text
http://localhost:9001
```

No bucket `datalake` podem ser verificadas as diferentes camadas do pipeline.

### Metabase

Acesse:

```text
http://localhost:3000
```

O Metabase disponibiliza os resultados processados para consulta e visualização por meio de dashboards.

### Jupyter

Acesse:

```text
http://localhost:8888
```

Token:

```text
bigdata
```

O Jupyter pode ser utilizado para consultas e validações utilizando PySpark.

## 9. Logs de execução

Os logs podem ser consultados diretamente pela interface do Apache Airflow.

Também podem ser visualizados pelo terminal:

```bash
docker compose logs airflow
```

Para acompanhar os logs continuamente:

```bash
docker compose logs -f airflow
```

Os logs permitem acompanhar a execução das tarefas e identificar eventuais falhas durante o processamento.

## 10. Portas utilizadas

| Serviço | Endereço |
|---|---|
| Jupyter | http://localhost:8888 |
| Spark UI | http://localhost:8080 |
| Airflow | http://localhost:8081 |
| MinIO API | http://localhost:9000 |
| MinIO Console | http://localhost:9001 |
| Metabase | http://localhost:3000 |
| PostgreSQL | localhost:5436 |

## 11. Encerrar o ambiente

Para encerrar os containers:

```bash
docker compose down
```

---

## Resultado esperado

Após a execução completa, o fluxo deverá apresentar:

```text
Landing
   ↓
Bronze
   ↓
Silver
   ↓
Gold
   ↓
Indicadores
   ↓
Consulta
```

No Apache Airflow, as tarefas `bronze`, `silver` e `gold` deverão finalizar com status `success`.
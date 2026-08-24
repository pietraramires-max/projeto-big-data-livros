# Processamento dos Dados

O processamento dos dados é realizado com Apache Spark e PySpark, seguindo a arquitetura Medallion.

## Bronze

A camada Bronze recebe os dados da Landing e mantém os dados originais, acrescentando metadados de ingestão.

Foram recebidos 8.429 registros.

Metadados adicionados:

- `_ingest_ts`
- `_source_file`

## Silver

Na camada Silver são realizadas as etapas de limpeza e qualidade dos dados:

- conversão de tipos;
- tratamento de valores ausentes;
- validação dos dados;
- padronização;
- remoção de duplicidades.

Resultado do processamento:

- Total recebido: 8.429
- Registros válidos antes da deduplicação: 8.102
- Registros enviados para quarentena: 327
- Duplicados removidos: 1.499
- Registros finais da Silver: 6.603

## Quarentena

Os registros que não atendem às regras de qualidade são separados para análise.

Principais motivos:

- moeda ausente: 189
- país inválido: 128
- estrelas inválidas: 8
- título ausente: 2

Total: 327 registros.

## Gold

A camada Gold contém os dados preparados para análise e visualização.

Foram criadas as seguintes estruturas:

- `indicadores_gerais`
- `livros_por_pais`
- `livros_por_ano`
- `top_livros`

Esses dados são utilizados nas consultas analíticas e no dashboard do Metabase.
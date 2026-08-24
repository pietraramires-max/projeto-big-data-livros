# Orquestração

A orquestração do pipeline será realizada com Apache Airflow.

O objetivo da orquestração é automatizar a execução das etapas do pipeline e controlar a dependência entre elas.

## Fluxo planejado

A DAG deverá executar as etapas na seguinte ordem:

Ingestão → Bronze → Silver → Gold → Serving

## Responsabilidades do Airflow

O Apache Airflow será responsável por:

- executar as etapas na ordem correta;
- controlar as dependências entre as tarefas;
- registrar o status das execuções;
- disponibilizar logs das tarefas;
- facilitar a identificação de falhas no pipeline.

## Pipeline

O fluxo esperado será:

1. Ingestão dos dados;
2. armazenamento na Landing;
3. processamento da camada Bronze;
4. tratamento e validação da camada Silver;
5. separação dos registros inválidos para Quarentena;
6. criação dos indicadores da camada Gold;
7. disponibilização dos resultados para consulta e visualização.

## Monitoramento

A execução será acompanhada por meio:

- da interface do Apache Airflow;
- dos logs das tarefas;
- da Spark UI;
- dos logs dos containers.

## Status

A integração do Apache Airflow com o pipeline está em fase de implementação e validação.
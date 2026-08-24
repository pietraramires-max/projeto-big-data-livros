# Infraestrutura

O ambiente do projeto é executado localmente utilizando Docker e Docker Compose.

## Serviços

Os principais serviços utilizados são:

- MinIO
- Jupyter com Apache Spark
- PostgreSQL
- Metabase

## Portas

| Serviço | Porta |
|---|---:|
| Jupyter | 8888 |
| Spark UI | 8080 |
| MinIO API | 9000 |
| MinIO Console | 9001 |
| PostgreSQL | 5436 |
| Metabase | 3000 |

## Docker Compose

Os serviços são definidos no arquivo:

`docker-compose.yml`

Para iniciar o ambiente:

```powershell
docker compose up -d
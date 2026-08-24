-- Projeto Big Data - Análise de Livros Amazon
-- Consultas com DuckDB

-- Indicadores gerais
SELECT *
FROM read_parquet(
    's3://datalake/gold/indicadores_gerais/*.parquet'
);


-- Livros por país
SELECT
    pais,
    moeda,
    quantidade_livros,
    preco_medio,
    avaliacao_media,
    total_avaliacoes
FROM read_parquet(
    's3://datalake/gold/livros_por_pais/*.parquet'
)
ORDER BY quantidade_livros DESC;


-- Livros publicados por ano
SELECT
    ano_publicacao,
    quantidade_livros,
    avaliacao_media,
    preco_medio
FROM read_parquet(
    's3://datalake/gold/livros_por_ano/*.parquet'
)
ORDER BY ano_publicacao;


-- Top 20 livros por número de avaliações
SELECT
    titulo,
    autores,
    pais,
    moeda,
    preco,
    estrelas,
    numero_avaliacoes
FROM read_parquet(
    's3://datalake/gold/top_livros/*.parquet'
)
ORDER BY numero_avaliacoes DESC
LIMIT 20;


-- Países com maior quantidade de livros
SELECT
    pais,
    quantidade_livros
FROM read_parquet(
    's3://datalake/gold/livros_por_pais/*.parquet'
)
ORDER BY quantidade_livros DESC;


-- Países com melhor avaliação média
SELECT
    pais,
    avaliacao_media
FROM read_parquet(
    's3://datalake/gold/livros_por_pais/*.parquet'
)
WHERE avaliacao_media IS NOT NULL
ORDER BY avaliacao_media DESC;


-- Anos com mais publicações
SELECT
    ano_publicacao,
    quantidade_livros
FROM read_parquet(
    's3://datalake/gold/livros_por_ano/*.parquet'
)
ORDER BY quantidade_livros DESC
LIMIT 10;
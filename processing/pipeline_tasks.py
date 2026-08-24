import os
from pyspark.sql import SparkSession, functions as F

LAKE = "s3a://datalake"

MINIO_ENDPOINT = os.getenv("MINIO_ENDPOINT", "http://minio:9000")
AWS_ACCESS_KEY_ID = os.getenv("AWS_ACCESS_KEY_ID", "minioadmin")
AWS_SECRET_ACCESS_KEY = os.getenv("AWS_SECRET_ACCESS_KEY", "minioadmin")


def get_spark(app_name):
    spark = (
        SparkSession.builder
        .appName(app_name)
        .master("local[2]")
        .config(
            "spark.jars.packages",
            "org.apache.hadoop:hadoop-aws:3.3.4"
        )
        .config("spark.hadoop.fs.s3a.endpoint", MINIO_ENDPOINT)
        .config("spark.hadoop.fs.s3a.access.key", AWS_ACCESS_KEY_ID)
        .config("spark.hadoop.fs.s3a.secret.key", AWS_SECRET_ACCESS_KEY)
        .config("spark.hadoop.fs.s3a.path.style.access", "true")
        .config("spark.hadoop.fs.s3a.connection.ssl.enabled", "false")
        .config("spark.sql.shuffle.partitions", "2")
        .config("spark.ui.enabled", "false")
        .getOrCreate()
    )

    return spark


def run_bronze():
    spark = get_spark("livros-bronze")

    try:
        df = (
            spark.read
            .option("header", "true")
            .csv(f"{LAKE}/landing/books/amazon_ml_ds_books.csv")
            .withColumn("_ingest_ts", F.current_timestamp())
            .withColumn("_source_file", F.input_file_name())
        )

        (
            df.write
            .mode("overwrite")
            .parquet(f"{LAKE}/bronze/books")
        )

        print("Bronze concluída.")
        print("Registros:", df.count())

    finally:
        spark.stop()


def run_silver():
    spark = get_spark("livros-silver")

    try:
        bronze = spark.read.parquet(f"{LAKE}/bronze/books")

        silver_base = (
            bronze
            .select(
                F.trim(F.col("Title")).alias("titulo"),
                F.col("Authors").alias("autores"),
                F.col("Price").cast("double").alias("preco"),
                F.col("Stars").cast("double").alias("estrelas"),
                F.col("Number of Reviews").cast("double").alias("numero_avaliacoes"),
                F.to_date(F.col("Published Date")).alias("data_publicacao"),
                F.trim(F.col("Country")).alias("pais"),
                F.trim(F.col("Currency")).alias("moeda"),
                "_ingest_ts",
                "_source_file"
            )
        )

        motivo = (
            F.when(
                F.col("titulo").isNull() | (F.col("titulo") == ""),
                "titulo_ausente"
            )
            .when(
                F.col("moeda").isNull() | (F.col("moeda") == ""),
                "moeda_ausente"
            )
            .when(
                F.col("pais").isNull() | (F.col("pais") == ""),
                "pais_invalido"
            )
            .when(
                F.col("estrelas").isNotNull()
                & ((F.col("estrelas") < 0) | (F.col("estrelas") > 5)),
                "estrelas_invalidas"
            )
        )

        dados = silver_base.withColumn("motivo_quarentena", motivo)

        quarentena = dados.filter(
            F.col("motivo_quarentena").isNotNull()
        )

        validos = (
            dados
            .filter(F.col("motivo_quarentena").isNull())
            .drop("motivo_quarentena")
            .dropDuplicates()
        )

        (
            validos.write
            .mode("overwrite")
            .parquet(f"{LAKE}/silver/books")
        )

        (
            quarentena.write
            .mode("overwrite")
            .parquet(f"{LAKE}/silver/books_quarentena")
        )

        print("Silver concluída.")
        print("Silver:", validos.count())
        print("Quarentena:", quarentena.count())

    finally:
        spark.stop()


def run_gold():
    spark = get_spark("livros-gold")

    try:
        silver = spark.read.parquet(f"{LAKE}/silver/books")

        indicadores = (
            silver.agg(
                F.count("*").alias("total_registros"),
                F.countDistinct("titulo").alias("total_titulos_unicos"),
                F.round(F.avg("preco"), 2).alias("preco_medio"),
                F.round(F.avg("estrelas"), 2).alias("avaliacao_media")
            )
        )

        livros_por_pais = (
            silver
            .groupBy("pais", "moeda")
            .agg(
                F.count("*").alias("quantidade_livros"),
                F.round(F.avg("preco"), 2).alias("preco_medio"),
                F.round(F.avg("estrelas"), 2).alias("avaliacao_media"),
                F.sum("numero_avaliacoes").alias("total_avaliacoes")
            )
        )

        livros_por_ano = (
            silver
            .filter(F.col("data_publicacao").isNotNull())
            .withColumn(
                "ano_publicacao",
                F.year("data_publicacao")
            )
            .groupBy("ano_publicacao")
            .agg(
                F.count("*").alias("quantidade_livros"),
                F.round(F.avg("estrelas"), 2).alias("avaliacao_media"),
                F.round(F.avg("preco"), 2).alias("preco_medio")
            )
        )

        top_livros = (
            silver
            .filter(F.col("numero_avaliacoes").isNotNull())
            .orderBy(F.desc("numero_avaliacoes"))
            .limit(20)
            .select(
                "titulo",
                "autores",
                "pais",
                "moeda",
                "preco",
                "estrelas",
                "numero_avaliacoes"
            )
        )

        indicadores.write.mode("overwrite").parquet(
            f"{LAKE}/gold/indicadores_gerais"
        )

        livros_por_pais.write.mode("overwrite").parquet(
            f"{LAKE}/gold/livros_por_pais"
        )

        livros_por_ano.write.mode("overwrite").parquet(
            f"{LAKE}/gold/livros_por_ano"
        )

        top_livros.write.mode("overwrite").parquet(
            f"{LAKE}/gold/top_livros"
        )

        print("Gold concluída.")
        print("Indicadores:", indicadores.count())
        print("Países:", livros_por_pais.count())
        print("Anos:", livros_por_ano.count())
        print("Top livros:", top_livros.count())

    finally:
        spark.stop()

if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("Informe a etapa: bronze, silver ou gold")
        sys.exit(1)

    etapa = sys.argv[1].lower()

    if etapa == "bronze":
        run_bronze()

    elif etapa == "silver":
        run_silver()

    elif etapa == "gold":
        run_gold()

    else:
        print(f"Etapa inválida: {etapa}")
        sys.exit(1)
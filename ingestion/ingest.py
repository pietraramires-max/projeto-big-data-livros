from pathlib import Path
import boto3
from botocore.exceptions import ClientError


BUCKET = "datalake"

ARQUIVO_LOCAL = Path("data/raw/amazon_ml_ds_books.csv")

DESTINO_MINIO = "landing/books/amazon_ml_ds_books.csv"


if not ARQUIVO_LOCAL.exists():
    raise FileNotFoundError(
        f"Arquivo não encontrado: {ARQUIVO_LOCAL}"
    )

print("=" * 60)
print("INGESTÃO - AMAZON BOOKS")
print("=" * 60)

print(f"Arquivo de origem: {ARQUIVO_LOCAL}")
print(f"Tamanho: {ARQUIVO_LOCAL.stat().st_size} bytes")


s3 = boto3.client(
    "s3",
    endpoint_url="http://localhost:9000",
    aws_access_key_id="minioadmin",
    aws_secret_access_key="minioadmin",
    region_name="us-east-1",
)


try:
    s3.head_bucket(Bucket=BUCKET)
    print(f"Bucket encontrado: {BUCKET}")

except ClientError as erro:
    raise RuntimeError(
        f"Não foi possível acessar o bucket '{BUCKET}'."
    ) from erro


print("\nEnviando arquivo para o MinIO...")

s3.upload_file(
    str(ARQUIVO_LOCAL),
    BUCKET,
    DESTINO_MINIO,
)

print("Upload concluído com sucesso.")


objeto = s3.head_object(
    Bucket=BUCKET,
    Key=DESTINO_MINIO,
)

print("\nVALIDAÇÃO:")
print(f"Bucket: {BUCKET}")
print(f"Objeto: {DESTINO_MINIO}")
print(f"Tamanho no MinIO: {objeto['ContentLength']} bytes")

print("\nINGESTÃO FINALIZADA COM SUCESSO.")
import pandas as pd


ARQUIVO = "data/raw/amazon_ml_ds_books.csv"

df = pd.read_csv(ARQUIVO)

print("=" * 60)
print("INFORMAÇÕES DO DATASET")
print("=" * 60)

print(f"\nQuantidade de registros: {len(df)}")
print(f"Quantidade de colunas: {len(df.columns)}")

print("\nColunas:")
for coluna in df.columns:
    print(f" - {coluna}")

print("\nTipos:")
print(df.dtypes)

print("\nValores ausentes:")
print(df.isna().sum())

print("\nQuantidade de linhas duplicadas:")
print(df.duplicated().sum())

print("\nPrimeiros 5 registros:")
print(df.head())
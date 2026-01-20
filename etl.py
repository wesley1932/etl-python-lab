import pandas as pd

def extract(file_path: str) -> pd.DataFrame:
    """
    Etapa de Extração:
    Lê os dados de um arquivo CSV e retorna um DataFrame.
    """
    print("🔍 Extraindo dados...")
    df = pd.read_csv(file_path)
    return df


def transform(df: pd.DataFrame) -> pd.DataFrame:
    """
    Etapa de Transformação:
    Aplica regras de negócio e cria mensagens personalizadas.
    """
    print("🔧 Transformando dados...")

    df["mensagem"] = df.apply(
        lambda row: (
            f"Olá {row['nome']}! "
            f"Sua conta {row['conta']} possui benefícios exclusivos disponíveis. "
            f"Aproveite agora!"
        ),
        axis=1
    )

    return df


def load(df: pd.DataFrame, output_path: str) -> None:
    """
    Etapa de Carregamento:
    Salva os dados transformados em um novo arquivo CSV.
    """
    print("💾 Carregando dados...")
    df.to_csv(output_path, index=False)
    print(f"✅ Arquivo salvo com sucesso em: {output_path}")


def main():
    input_file = "data/input.csv"
    output_file = "data/output.csv"

    df_extracted = extract(input_file)
    df_transformed = transform(df_extracted)
    load(df_transformed, output_file)


if __name__ == "__main__":
    main()

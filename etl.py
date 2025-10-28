import pandas as pd
import os
import glob

# ==================== Função pra extrair dados ======================

def extrair_arquivos_json(path: str) -> pd.DataFrame:

    json_data = glob.glob(os.path.join(path, '*.json'))
    df_list = [pd.read_json(arquivo) for arquivo in json_data]
    concat_dfs = pd.concat(df_list, ignore_index=True)

    return concat_dfs

# ==================== Função pra transformar dados ======================

def calcula_total_de_vendas(df: pd.DataFrame) -> pd.DataFrame:

    df['Total_vendas'] = df['Quantidade'] * df['Venda']

    return df

# ==================== Função pra carregar dados ======================

def carregar_dados(df: pd.DataFrame, output_format: list):

    for formato in output_format:

        if formato == 'csv':

            df.to_csv('dados_consolidados.csv', index=False)

        elif formato == 'parquet':

            df.to_parquet('dados_consolidados.parquet', index=False)

def pipeline_consolidado_kpi_formatos(path: str, formato_de_saida: list):
    
    data_frame = extrair_arquivos_json(path)
    dados_transformados = calcula_total_de_vendas(data_frame)
    carregar_dados(dados_transformados, formato_de_saida)
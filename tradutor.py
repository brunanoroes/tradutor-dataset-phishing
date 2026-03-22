import pandas as pd
from deep_translator import GoogleTranslator

# 1. Configurações de arquivo
ARQUIVO_ENTRADA = 'Pasta1.xlsx' 
ARQUIVO_SAIDA = 'dataset_phishing_traduzido.csv'

try:
    # 2. Carregar os dados (AJUSTADO PARA EXCEL)
    print("Lendo o arquivo Excel...")
    # Se o arquivo tiver várias abas, você pode usar sheet_name='NomeDaAba'
    df = pd.read_excel(ARQUIVO_ENTRADA)

    # 3. Pegar apenas as primeiras 300 linhas
    # Usamos o head(300) para limitar o processamento
    df_subset = df.head(300).copy()

    # 4. Inicializar o tradutor
    tradutor = GoogleTranslator(source='auto', target='pt')

    print(f"Iniciando a tradução de {len(df_subset)} linhas. Aguarde...")

    # 5. Aplicar a tradução na Column2
    def traduzir(texto):
        if pd.isna(texto) or str(texto).strip() == "":
            return texto
        try:
            return tradutor.translate(str(texto))
        except Exception as e:
            return f"Erro na tradução: {e}"

    # Verificando se a coluna existe antes de traduzir
    if 'Column2' in df_subset.columns:
        df_subset['Column2'] = df_subset['Column2'].apply(traduzir)
    else:
        print("Erro: A coluna 'Column2' não foi encontrada no arquivo!")
        exit()

    # 6. Salvar o resultado
    df_subset.to_csv(ARQUIVO_SAIDA, index=False, encoding='utf-8-sig')
    print(f"Sucesso! As linhas foram traduzidas e salvas em: {ARQUIVO_SAIDA}")

except FileNotFoundError:
    print(f"Erro: O arquivo '{ARQUIVO_ENTRADA}' não foi encontrado.")
except Exception as e:
    print(f"Ocorreu um erro inesperado: {e}")
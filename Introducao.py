------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

- Introdução Python

------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

- Python

winget search Python.Python - Instalção CMD

winget install Python.Python.3.14 - Versão desejada

PyLabel - Autocompletar

pip install pandas requests plotly jupyter - Jupyter (ipynb)

import pandas as pd - biblioteca

df = pd.read_csv(nome do arquivo)

------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

- Boas práticas

def classificar(taxa) -> str: # '-> str' serve para definir o tipo e ''' para comentar em mais de uma linha
    '''
    Essa função recebe uma taxa e retorna em texto
    '''
    if taxa >= 95:
        return 'Excelente'
    elif taxa >= 90:
        return 'Bom'
    else:
        return 'Ruim'
        
def drop_duplicatas(df): # Função para tratar todos os erros de uma vez só
    df_novo = df.drop_duplicates()
    return df_novo
 
def preencher_nulo(df): # Preemncher nulos
    for col in ['coluna_1', 'coluna_2', 'coluna_3', 'coluna_4']
        f[col] = df[col].fillna(0)
    return df
    
def limpeza(df): # Juntar em um função só
    df_tratado = drop_duplicatas(df)
    df_tratado = preencher_nulo(df_tratado)
    return df_tratado
    
df_novo = limpeza(df) # Executa a função limpeza() e armazena o resultado final na variável df_novo.

------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

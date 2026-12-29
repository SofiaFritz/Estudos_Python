------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

- Interagindo com Dados

------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

- Panda

df.head() # Mostra as 5 primeiras linhas do DataFrame

df.head(10) # Mostra 10

df.info() # Mostra informações da tabela

df.shape() # (Número de linhas, número de colunas)

df.describe() # Estatitiscas básicas das colunas

df['nome'] # Acessar uma coluna

df['nome', 'nome_2'] # Acessar mais de uma coluna

df.iloc[0] # Por linha especíica

df.iloc[0]['coluna'] # Célula em específico

df['coluna'].unique() # Verificar lista de valores

df['coluna'].nunique() # Qunatidade na lista

df['coluna'].value_counts() # Nomes e quantidade de registros na lista

df.isnull().sum() # Linhas com dados ausentes

df = df.fillna(0) # Preenche os nulos com valor 0

df = df.dropna() # Excluir linhas

------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

- Filtrando dados

df_palavra_chave = df[df['coluna'] == 'palavra'] # Filtra a tavela de acrodo com a coluna e a palavra escolhia

df[df['coluna'].isin(['palavra', 'palavra_2'])] # Filtrando por duas palavras

df[df['coluna'].str.contains('Palavra composta')] # A'coluna' contém o texto 'Palavra composta', mesmo que existam outros caracteres antes ou depois.

df_palavra_chave = df[~(df['coluna'] == 'palavra')] # Nega tudo que está dentro do parênteses

df[(df('coluna') == 'palavra') & (df('palavra_2') >= número)] # 'coluna' é igual a 'palavra' E 'palavra_2' é maior ou igual ao número informado.

df.rename(columns = {'coluna' : 'novo_nome'}) # Troca o nome

df.dropo(columns = 'coluna') # Dropa coluna (tira)

df.sort_values(by = 'coluna', ascending = False) # ascending=False define a ordenação decrescente, do maior para o menor (Z → A).

df['coluna_numeros'] = df['coluna_numero_2'] / df['coluna_numero_3'] # Atualiza a coluna 'coluna_numeros' com o resultado da divisão dos valores de 'coluna_numero_2' pelos de 'coluna_numero_3'. Sem uso do for

------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

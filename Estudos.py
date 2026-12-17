------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

- Estudos Python

------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

Pyrhon

PyLabel - Autocompletar

pip install pandas requests plotly jupyter - Jupyter (ipynb)

import pandas as pd - biblioteca

df = pd.read_csv(nome do arquivo)

------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

- Variáveis

nome;_campanha = 'Black Friday'
total_envio = 50000
ativo = True
taxa_entrega = 0.97

total_envios = 10_500 #Separa os milhares

type(nome_campanha) #Ver o tipo de nomenclatura

print(f'Campanha: {nome_campanha} teve um total de {total_envios}')

print(f'Campanha: {nome_campanha} teve um total de {total_envios:,.0f} envios') #Separar os milhares (,.0F)

print(f'A taxax de entrega foi de {taxa_entrega:.2$}') #Em percentual (;2%)

- Listas

lista = ['email', 'sms', 'whatsapp']

type(canais)

lista [0] #índice dessa lista (posição)

lista [-1] #Último elemento de uma lista

len(lista) #Tamanho da lista

canais.append('push') #Adiciona elemento a lista

campanha = [
    'nome' : 'Black Friday',
    'enevios' : 50_000,
    'entregas' : 48_500,
    'cliques' : 3_200,
] #Dicionários (uma lista com valores)

campanhas['nome'] #Busca o valor do dicionário

campanha ['roi'] = 1.85 #Se o campo já existe é atualizado, caso n~çao seja, ele é criado

Campanhas = [
    {'nome': 'Black Friday', 'envios': 50000, 'cliques' : 3200},
    {'nome': 'Natal', 'envios': 30000, 'cliques': 1000},
    {'nome': 'Verão', 'envios': 45000, 'cliques': 2700},
] #Lista de dicionários

campanha['taxa_entrega'] = camapnha['entregas'] / camapnhas['envios'] #Cálcula taxa de entraga dentro de Campanha

- Condiciomnais

# ==: igual
# !=: diferente
# >: maior
# <: menor
# >=: maior ou igual
# <=: menor ou igual

taxa = 0.96
cliques = 500

if taxa >= 0.95:
    print('Entrega foi excelente')
    
if taxa >= 0.95:
    print('Excelente!')
elif taxa >= 0.90:
    print('Bom')
else:
    print('Ruim')
    
# And: ambas verdadeiras
# Or: apenas uma verdadeira
# Not: oposto
    
if taxa >= 0.95 and cliques > 1000:
    print ('Alto desempenho')
else:
    print('Desempenho ruim')
    
- Repetições

# Assum um novo valor a cada casa

canais = ['crm', 'email', 'whatsapp']

for canal in canais:
    print(canal)

# Filtrar por colunas específicas dentro dos dicionários

campanhas = [
    {'nome': 'Black Friday', 'envios': 50000, 'cliques': 3200},
    {'nome': 'Natal', 'envios': 30000, 'cliques': 1000},
]

for campanha in campanhas:
    taxa = campanha['clique'] / campanha['envio'] * 100 # Calcula a taxa de cliques de cada campanha e imprime o resultado em porcentagem.
    print(f'{campanha["nome"]): {taxa:.1f}%')

# Percorrer dados e guardar os que pertences apenas a algum critério
    
campanhas = [
    {'nome': 'Black Friday', 'roi': 2.1},
    {'nome': 'Natal', 'roi': 0.8},
    {'nome': 'Verão', 'roi': 1.5},
]

rentavis = []

for c in campanhas:
    if c['roi'] >= 1.0;
        rentaveis.append(c['nome'])
    
print(rentaveis)

- Funções

# def: criar função

def calcular_taxa_entrega(envios, entregas): # Try, except. Tratamento de erro valor 0
    try:
        taxa_entrega = entregas / envios
    except:
        taxa_entrega = 0 
    return taxa_entrega
    
 calcular_taxa_entrega(18_500, 9_600) # Chamar a função e substituindo as variáveis por valores
 
 def calcular_roi(custo, cliques, valor_por_clique=5): # O 5 ficou definido com valor padrão.
     receita = cliques * valor_por_clique
     roi = (receita - custo) / custo * 100
     return roi
     
 calcular_roi(500, 200) # Não precisa repetir o valor padrão
 
 calcular_roi(500, 200, 10) # Mas se colocar o valor, o código vai respeitar o valor que eu coloquei

------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

 def calcular_taxa_entrega(envios, entregas):
    try:
         return round(entregas / envios * 100, 2)
    except ZeroDivisionError:
        return 0.0

def calcular_taxa_cliques(entregas, cliques):
    try:
        return round(cliques / entregas * 100, 2)
    except ZeroDivisionError:
        return 0.0

def calcular_roi(custo, cliques, valor_por_clique=5.0):
    try:
        receita = cliques * valor_por_clique
        return round({receita - custo} / custo * 100, 2)
    except ZeroDivisionError:
        return 0.0
        
print(calcular_taxa_entrega(50000, 48500))
print(calcular_taxa_cliques(48500, 2000))
print(calcular_roi(500.0, 200))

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

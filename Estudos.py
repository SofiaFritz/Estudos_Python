------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

- Estudos Python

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

rentaveis = [] # Corrigido 'rentavis' para manter o mesmo nome usado no loop

for c in campanhas_roi:
    if c['roi'] >= 1.0:
        rentaveis.append(c['nome'])

print(rentaveis) # ['Black Friday', 'Verão']

- Funções

# def : cria uma função

def calcular_taxa_entrega(envios, entregas):
    # try / except evita que o código quebre se 'envios' for 0 (ZeroDivisionError)
    try:
        taxa_entrega = entregas / envios
    except ZeroDivisionError:
        taxa_entrega = 0
    return taxa_entrega

calcular_taxa_entrega(18_500, 9_600) # Sem espaço extra antes de 'calcular_taxa_entrega'

def calcular_roi(custo, cliques, valor_por_clique=5): # valor_por_clique tem valor padrão 5
    receita = cliques * valor_por_clique
    roi = ((receita - custo) / custo) * 100
    return roi

calcular_roi(500, 200)     # Usa valor_por_clique = 5
calcular_roi(500, 200, 10) # Sobrescreve e usa valor_por_clique = 10

------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

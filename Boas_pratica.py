------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

- Boas práticas

------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

-> Clean Code Python

1. Escrita de código -> 2. Testes unitários -> 3. Arch de Software

1. Criação de códigp, modelagem de script para melhor desempenho.
2. Verificações automatizadas que validam pequenas partes do código.
3. Responsável por organizar o código de forma que seja escalonável, manutenível e alinhado aos requisitos não funcionais como performance, confiabilidade e segurança.

- Especificação de entradas

def add(x: int. y: float) -> float:            # Eu quero que a entrada seja um inteiro e um quebrado, mas que o resultado seja quebrado. 
	return x + y
	
val = add(12, 6.3)
print(val)

------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

- Tipos nomenclatura

SongRegisterView = Pascal Case -> Calsses
song_register_view = Snake Case -> Método, funções e variáveis

- Funçaõ privada

__Nome_da_função

------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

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

---

## Introdução Python

---

- Python

winget search Python.Python - Instalção CMD

winget install Python.Python.3.14 - Versão desejada

PyLabel - Autocompletar

pip install pandas requests plotly jupyter - Jupyter (ipynb)

import pandas as pd - biblioteca

df = pd.read_csv(nome do arquivo)

---

-> Progama:

Entrada -> Processamento -> Saída

-> Fluxograma:

Círculo: Início a fim
Retângulo: Ação/Processamento
Paralelograma: Entrada
Retângulo chanfrado: Saída
Losangulo: Teste condicinal

-> Pseudocódigo

Ex.1 - Programa Soma:

Leia A
Leia B
Retorne A + B

Ex.2 - Programa Fatorial:

Leia A
Fatorial <- 1
Enquanto A for maior que 1
	Fatorial <- Fatorial * A
	A <- A - 1 
Retorne Fatorial

-> Clareza e manutenção:

Identação: Récuo de linhas que define a lógica do código.

1. Facilita a leitura e manutenção do código.
2. Comentários facilitam a copreensão do que foi feito.
	- Os docstring: Comentários que documentam um segmento específico do cógio. -
	- Comentários: Facilita a compreenção de determinada linha de código. /
3. Utilizar espeçamento e nomes descritivos, para deixar código mais legível.
4. É melhor escrever de forma clara e compreensívvel mesmo que ocupe muita linhas.
5. Cada função deve focar em uma única responsabilidade.
6. Verbos no infinitivo para descrever ação de função.

-> Tipos de dados em Python:

Int: Inteiros
Float: Decimais (números flutuantes)
Str: Texto
Bool: True ou False
	- not(bool)
	
Strings em bool que estão vazias são sempre falsas, então as que armazenam texto são verdadeiras.

Comparação:

==: Igualdade
!=: Diferença

Aritméticos:

/: Divisão normal
//: Divisão inteira
%: Resto da divisão
**: Elevar número

- Listas:

Estrutura ordenada e mutável que permite armazenar vários elementos e alterar seus valores.

lista = [1, 4, 3, 4]
frutas = ['banana', 'maçã']
mista = [1, 'texto', S, True]

- Tuplas:

Estrutura ordenada e imutável usada para armazenar vários elementos que não devem ser modificados.

coordenada = (5, 6)
tupla = (5, 4, 3, 2)

- Dicionários:

Estrutura que armazena dados em pares chave: valor, permitindo acesso rápido às informações por meio da chave.

pessoa = {'nome': 'João', 'idade: 18}
carro = {
	'marca': 'Volks',
	'modelo': 'Fusca',
	'cor': 'azul',
	'ano': 1970
}

- Conjuntos (sets):

Estrutura não ordenada que armazena apenas elementos únicos, sem permitir duplicatas.

c1 = {1, 2, 3}
c2 = {3, 2, 1}
c3 = {1, 3, 2, 3, 2, 2, 1, 3}

- Lista:

lista = [1, 2, 3, 4, 5]

- Heap:

Fila de prioridades com pares (tuplas), mostrando a prioridade e o que armazena. Mantando os elementos organizados de forma que o menor valor fique sempre na raiz.

import heapq

numeros = [5, 2, 8, 1, 9]

heapq.heapify(numeros)

print(numeros)

- Hashes:

Valores gerados por uma função de hash, que transformam um dado em um número utilizado para localização rápida na memória.

nome = "Sofia"

print(hash(nome))

---

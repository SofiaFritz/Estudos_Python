# Introdução ao Python

Anotações e conceitos iniciais de Python, lógica de programação e estruturas de dados.

---

### Aquitetura MVC

Utilizada para organizar e estruturar código em sistemas que envolvem interface do usuário e lógica de negócios.

1. Models:

Armazena e gerencia os dados do aplicativo.

2. Views:

Apresenta os dados ao usuário e por lidar com a interface do usuário.

3. Controllers:

Recebe dados do usuário do View, processa e utliza no Model conforme necessário. Ele armazena a regra de negócio.

### Fluxo

Usuário <-> View <=> Controller <=> Model

```

## Instalação e Configuração

### Via CMD (winget)
```bash
# Buscar versões disponíveis do Python
winget search Python.Python

# Instalar a versão desejada
winget install Python.Python.3.14

```

### Bibliotecas e Ferramentas

* **PyLabel:** Extensão/recurso para autocompletar.
* **Pacotes úteis para dados e Jupyter Notebook (`.ipynb`):**

```bash
pip install pandas requests plotly jupyter

```

### Exemplo inicial com Pandas

```python
import pandas as pd

df = pd.read_csv("nome_do_arquivo.csv")

```

---

## Lógica de Programação

### Estrutura de um Programa

> **Entrada** ➔ **Processamento** ➔ **Saída**

### Fluxograma

| Forma Geométrica | Função |
| --- | --- |
| **Círculo / Oval** | Início e fim |
| **Retângulo** | Ação / Processamento |
| **Paralelogramo** | Entrada |
| **Retângulo chanfrado** | Saída |
| **Losango** | Teste condicional |

### Pseudocódigo

**Ex. 1 - Programa Soma:**

```text
Leia A
Leia B
Retorne A + B

```

**Ex. 2 - Programa Fatorial:**

```text
Leia A
Fatorial <- 1
Enquanto A for maior que 1:
    Fatorial <- Fatorial * A
    A <- A - 1
Retorne Fatorial

```

---

## Clareza e Manutenção de Código

* **Indentação:** Recuo de linhas que define a lógica e os blocos do código.

1. Facilita a leitura e a manutenção do código.
2. **Comentários** ajudam na compreensão do que foi feito:
* **Docstrings (`""" ... """`):** Comentários que documentam um segmento específico do código (como funções ou classes).
* **Comentários (`#`):** Facilitam a compreensão de uma linha específica de código.


3. Utilize espaçamento e nomes descritivos para deixar o código mais legível.
4. É melhor escrever de forma clara e compreensível, mesmo que ocupe mais linhas.
5. Cada função deve focar em uma única responsabilidade.
6. Use verbos no infinitivo para descrever a ação de uma função (ex: `calcular_media`).

---

## Tipos de Dados em Python

* `int`: Números inteiros
* `float`: Números decimais (ponto flutuante)
* `str`: Texto (*strings*)
* `bool`: Valores lógicos (`True` ou `False`)
* `not(bool)`: Inverte o valor lógico.
* > **Dica:** Strings vazias (`""`) convertidas para `bool` são sempre falsas (`False`), enquanto strings com texto são verdadeiras (`True`).





---

## Operadores

### Comparação

| Operador | Descrição |
| --- | --- |
| `==` | Igualdade |
| `!=` | Diferença |

### Aritméticos

| Operador | Descrição |
| --- | --- |
| `/` | Divisão normal |
| `//` | Divisão inteira |
| `%` | Resto da divisão (módulo) |
| `**` | Potenciação (elevar número) |

---

## Estruturas de Dados

### Listas (`list`)

Estrutura **ordenada e mutável** que permite armazenar vários elementos e alterar seus valores.

```python
lista = [1, 4, 3, 4]
frutas = ['banana', 'maçã']
mista = [1, 'texto', 'S', True]

```

### Tuplas (`tuple`)

Estrutura **ordenada e imutável** usada para armazenar vários elementos que não devem ser modificados.

```python
coordenada = (5, 6)
tupla = (5, 4, 3, 2)

```

### Dicionários (`dict`)

Estrutura que armazena dados em pares `chave: valor`, permitindo acesso rápido às informações por meio da chave.

```python
pessoa = {'nome': 'João', 'idade': 18}

carro = {
    'marca': 'Volks',
    'modelo': 'Fusca',
    'cor': 'azul',
    'ano': 1970
}

```

### Conjuntos (`set`)

Estrutura **não ordenada** que armazena apenas elementos únicos, sem permitir duplicatas.

```python
c1 = {1, 2, 3}
c2 = {3, 2, 1}
c3 = {1, 3, 2, 3, 2, 2, 1, 3}  # Resulta em {1, 2, 3}

```

### Heap (`heapq`)

Fila de prioridades (frequentemente usada com pares/tuplas indicando prioridade e valor). Mantém os elementos organizados de forma que o **menor valor fique sempre na raiz**.

```python
import heapq

numeros = [5, 2, 8, 1, 9]
heapq.heapify(numeros)

print(numeros)

```

### Hashes (`hash`)

Valores gerados por uma função de hash, que transformam um dado em um número inteiro utilizado para localização rápida na memória.

```python
nome = "Sofia"
print(hash(nome))

```

### Instanciar outra classe

```
obj = UsersRepositoryInterface() # Errado

class OutraClass(UsersRepositoryInterface) # Certo

```

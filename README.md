# Estudos Python

Repositório dedicado aos meus estudos de **Python** aplicados à análise e manipulação de dados (com exemplos práticos focados em métricas e campanhas).

---

## Estrutura do Repositório

* **`Introducao.py`** — Introdução aos conceitos base de Python.
  
* **`Estudos.py`** — Notas e exemplos de variáveis, listas, dicionários, condicionais, repetições (`for`), funções e boas práticas.

* **`Exemplo_estudo.py`** — Exemplos práticos adicionais de estudo.

* **`olhar_dados.py`** — Exploração e inspeção inicial de dados.

---

## Principais Tópicos Abordados

* **Variáveis e formatação:** tipos de dados (`str`, `int`, `float`, `bool`), separador de milhares (`_`) e formatação com *f-strings* (como `:.2%` para percentagens e `,.0f` para milhares).
  
* **Estruturas de dados:** listas (`[]`), dicionários (`{}`) e listas de dicionários, incluindo indexação, `append()`, `len()`, criação/atualização de chaves e cálculo de métricas (como taxa de entrega e ROI)[cite: 1].
  
* **Condicionais (`if` / `elif` / `else`):** operadores de comparação (`==`, `!=`, `>`, `<`, `>=`, `<=`) e operadores lógicos (`and`, `or`, `not`)[cite: 1].

* **Ciclos de repetição (`for`):** percorrer listas e dicionários, calcular métricas por item e filtrar registos por critérios[cite: 1].

* **Funções e boas práticas:** definição com `def`, tratamento de erros com `try`/`except`, valores padrão em parâmetros, *type hints* (`-> str`), *docstrings* e organização de funções de limpeza de dados com `pandas` (`drop_duplicates()`, `fillna()`)[cite: 1].

---

## Ferramentas e Bibliotecas

```bash
pip install pandas requests plotly jupyter

```

### Arquvido de importação em Python
```
Dunder init ou __init__

```

### Como fazer um commit do VsCode para o GitHub? 
```
git commit -m "feat: Descrição" 

```

### Adicionar arquivos no GitHub.
```
git add.

```

### Rodar arquivo específico
```
python3 src/model/entities/music.py

```

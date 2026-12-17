---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

- Exemplo criação de função

---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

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
        return round((receita - custo) / custo * 100, 2)
    except ZeroDivisionError:
        return 0.0


print(calcular_taxa_entrega(50000, 48500))
print(calcular_taxa_cliques(48500, 2000))
print(calcular_roi(500.0, 200))

---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

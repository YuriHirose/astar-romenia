print()

# !!! No exercício 2, o código foi feito com a condição de interrupção "f". 
# Como não encontrei sentido, tomei a liberdade de calcular com "g", resultando em  "Craiova, 494"

# Apontar onde estão as informações:
from mapa import mapa_romenia, heuristica_bucareste

# 1 - Calcule o custo de Arad -> Timisoara -> Lugoj -> Mehadia -> Drobeta -> Craiova -> Pitesti -> Bucharest (733 km).

def custoTrecho(origem, destino):
    """Devolve os km da estrada origem -> destino, ou None se ela não existe."""
    for vizinho, custo in mapa_romenia[origem]:
        if vizinho == destino:
            return custo
    return None


def custoViagem(caminho):
    """Recebe uma lista de cidades e devolve a soma das estradas, em km."""
    total = 0

    for i in range(len(caminho) - 1):
        total = total + custoTrecho(caminho[i], caminho[i + 1])

    return total


viagem = ['Arad', 'Timisoara', 'Lugoj', 'Mehadia', 'Drobeta', 'Craiova', 'Pitesti', 'Bucharest']

print(f"Custo da viagem: {custoViagem(viagem)} km")


# 2 - Chame mostrar_g_h_f() para esse caminho. Em que cidade o f passa de 418?

def mostrar_g_h_f(caminho):
    """Para cada cidade do caminho imprime g (já andado), h (falta) e f = g + h."""

    print(f' {"cidade":<15} {"g(n)":>5} {"h(n)":>5} {"f(n)":>5}')

    for i in range(len(caminho)):
        cidade = caminho[i]
        g = custoViagem(caminho[:i + 1])
        h = heuristica_bucareste[cidade]
        f = g + h

        print(f' {cidade:<15} {g:>5} {h:>5} {f:>5}')

        # Verifica se o valor de f ultrapassou 418
        if f > 418:
            print(f' custo ultrapassou 418 na cidade: {cidade}')
            break


print('Valores ao longo do caminho:')
mostrar_g_h_f(viagem)
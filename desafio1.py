#Mostrar ao programa onde estão as informações:
from mapa import mapa_romenia, heuristica_bucareste
    
# 1- Print cidades com exatamente 1 estrada (Giurgiu, Eforie e Neamt)
    #Apontar em qual mapa está a info.
    #filtrar cidades com apenas 1 estrada.
def cidades_com_1_estrada(mapa):
    """Devolve uma lista de cidades com exatamente 1 estrada."""
    resultado = []
    for cidade in mapa:
        if len(mapa[cidade]) == 1:
            resultado.append(cidade)
            print(f'Cidade: {cidade}, Estradas: {len(mapa[cidade])}')
    return resultado


# 2- Print cidades com h(n) menor que 200km. (dica: "for cidade in heuristica_bucareste:" e "if")
    #Apontar em qual mapa está a info.
    #filtrar cidades com h(n) menor que 200km.
    #Imprimir o resultado.
# 3- Descubra qual é a estrada mais longa do mapa (Fagaras - Bucharest, 211km) -> "for cidade in mapa_romenia:" e "for vizinho, custo in mapa_romenia[cidade]:")
    #Apontar em qual mapa está a info.
    #Percorrer todas as cidades e seus vizinhos, comparando os custos.
    #Imprimir o maior custo encontrado e as cidades correspondentes.
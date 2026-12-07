#Mostrar ao programa onde estão as informações:  
from mapa import mapa_romenia, heuristica_bucareste
# 1- Print cidades com exatamente 1 estrada (Giurgiu, Eforie e Neamt)
print('Cidades com exatamente 1 estrada:')
#Apontar em qual mapa está a info.
for cidade in mapa_romenia:
    #filtrar cidades com apenas 1 estrada.
    for vizinho in mapa_romenia[cidade]:
        if len(mapa_romenia[cidade]) == 1:
            #Imprimir o resultado.
            print(f"{cidade} : {vizinho[0]} distância de {vizinho[1]} km.")



# 2- Print cidades com h(n) menor que 200km. (dica: "for cidade in heuristica_bucareste:" e "if")
print()
print("Cidades no raio de 200km de Bucareste")
#Apontar em qual mapa está a info.
for local, h in heuristica_bucareste.items():
    #filtrar cidades com h(n) menor que 200km.
    if 0 < h < 200:
        #Imprimir o resultado.
        print(f"{local} : {h} km.")


# 3- Descubra qual é a estrada mais longa do mapa (Fagaras - Bucharest, 211km) -> "for cidade in mapa_romenia:" e "for vizinho, custo in mapa_romenia[cidade]:")
#Settar Vars finais    
maior_distancia = 0
cidades = ()
#Settar Vars de identificação
for cidade in mapa_romenia:
    #Selecionar cada vizinho e custo da cidade
    for vizinho, custo in mapa_romenia[cidade]:
        #Compara custo entre cada cidade e vizinho, se for maior que a maior_distancia, atualiza maior_distancia e cidades.
        if custo > maior_distancia:
            maior_distancia = custo
            cidades = (cidade, vizinho)
#Imprimir o maior custo encontrado e as cidades correspondentes.
print()
print(f"E o trecho com Maior distância: {maior_distancia} km")
print(f"Fica entre {cidades[0]} e {cidades[1]}")
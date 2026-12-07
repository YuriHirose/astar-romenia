#Acho que não termino eles, não... Damn...
#1- Mude a ordenação para key=lambda no: heuristica_bucareste[no[2]] (só h). Você acabou de escrever a busca gulosa: o resultado vira 450km. Depois desfaça.
#2- Mova o teste de objetivo para dentro do for, logo depois de calcular novo_g:
#   if vizinho == objetivo: return caminho + [vizinho], novo_g. O resulktado vira 450km. Explique por que com a árvore da fase 6.
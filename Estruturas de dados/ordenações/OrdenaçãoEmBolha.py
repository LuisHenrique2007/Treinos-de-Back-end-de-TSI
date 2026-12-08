lista=[4,3,6,5,2,9,1,8,7,0]

def ordenacaoBolha(lista):
    contador=0
    for bo in range(len(lista)-1):
        lha=bo+1

        if(lista[bo]>lista[lha]):
            ar=lista[bo]
            lista[bo]=lista[lha]
            lista[lha]=ar
            contador+=1

    if(contador!=0):
        return(ordenacaoBolha(lista))
    else:
        return(lista)

print(ordenacaoBolha(lista))
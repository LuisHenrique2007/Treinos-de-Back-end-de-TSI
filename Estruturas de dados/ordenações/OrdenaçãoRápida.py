lista=[6,7,8,4,5,3,2,1,0,9]

def ordenacaoRapida(lista,fim):
    if(fim==0):
        return lista
    pivo=lista[0]
    vetorMenor=[]
    vetorMaior=[]
    vetorPrincipal=[]

    for x in range(fim):
        if(pivo>lista[x]):
            vetorMenor.append(lista[x])
        elif(pivo<lista[x]):
            vetorMaior.append(lista[x])
        else:
            vetorPrincipal.append(lista[x])
    return ordenacaoRapida(vetorMenor,len(vetorMenor)) + vetorPrincipal + ordenacaoRapida(vetorMaior,len(vetorMaior))


print(ordenacaoRapida(lista,len(lista)))
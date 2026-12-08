lista=[2,3,5,6,4,8,7,9,1,0]

def ordenacaoInsercao(lista):
    for x in range(len(lista)-1):
        menor=x
        for i in range(x,len(lista)):
            if(lista[i]<lista[menor]):
                menor=i
        extra=lista[x]
        lista[x]=lista[menor]
        lista[menor]=extra
    return lista

print(ordenacaoInsercao(lista))
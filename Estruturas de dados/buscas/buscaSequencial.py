lista=[2,4,5,6,8,7,9,1,3,0]

def buscaSequencial(lista,buscado):
    for x in range(len(lista)):
        if(lista[x]==buscado):
            return f"{lista[x]} está na posição {x}"
    return f"Não existe {buscado} na lista"

print(buscaSequencial(lista,5))
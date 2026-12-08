lista=[0,1,2,3,4,5,6,7,8,9]

def buscaBinaria(lista,buscado,inicio,fim):
    pivo=(inicio+fim)//2
    if(inicio==fim):
        return f"Não existe {buscado} na lista"
    if(lista[pivo]>buscado):
        return buscaBinaria(lista,buscado,inicio,pivo-1)
    elif(lista[pivo]<buscado):
        return buscaBinaria(lista,buscado,pivo+1,fim)
    else:
        return f"{lista[pivo]} está na posição {pivo}"

print(buscaBinaria(lista,12,0,len(lista)-1))
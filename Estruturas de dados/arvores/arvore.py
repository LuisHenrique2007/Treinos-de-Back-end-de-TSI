from arvoreElemento import ElementoArvore
class Arvore:
    def __init__(self,raiz):
        self.raiz=raiz

    def percorrerArvore(self,arvore):
        if(arvore.raiz!=None):
            print(arvore.raiz.valor)
            if(arvore.raiz.filhas!=[]):
                for x in range(len(arvore.raiz.filhas)):
                    self.percorrerArvore(Arvore(arvore.raiz.filhas[x]))
        else:
            print("não tem árvore para percorrer")

    def addGalho(self,elemento,mae):
        novato=ElementoArvore(elemento,mae,[])
        if(mae!=None):
            mae.filhas.append(novato)
        else:
            self.raiz=novato


arvore=Arvore(None)
arvore.addGalho("/raiz",arvore.raiz)
arvore.percorrerArvore(arvore)
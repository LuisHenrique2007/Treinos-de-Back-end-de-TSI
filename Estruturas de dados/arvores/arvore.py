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

    def quebrarGalho(self,arvore):
        if(arvore.raiz.filhas!=[]):
            for x in range(len(arvore.raiz.filhas)):
                self.percorrerArvore(Arvore(arvore.raiz.filhas[x]))
            del(arvore)

    def removerGalho(self,elemento):
        esquilo[0]=self.raiz
        decisao=0
        while(decisao==0):
            for x in range(len(esquilo)):
                if(esquilo[x].valor==elemento.valor):
                    self.quebrarGalho(Arvore(esquilo))
                    decisao+=1
                elif(esquilo[x].filhas!=[]):
                    esquilo=esquilo.filhas
#adicionar removerGalho

arvore=Arvore(None)
arvore.addGalho("/raiz",arvore.raiz)
arvore.addGalho("/raiz/e1",arvore.raiz)
arvore.addGalho("/raiz/Folha1",arvore.raiz)
arvore.addGalho("/raiz/e1/Folha2",arvore.raiz.filhas[0])
arvore.percorrerArvore(arvore)
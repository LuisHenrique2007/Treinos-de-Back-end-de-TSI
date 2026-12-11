import re

def entradaInvalidaCilindro():
    print("O raio tem que ser menor que 100. A distância maior que 40 e menor ou igual a altura, e a altura tem que ser menor que 10000.")
    entrada=input("Digite três números separados por vírgula (Exemplo: Raio, altura, distância):")
    if(bool(re.search(r"[^1234567890,]", entrada)) or entrada.count(",")!=2 or entrada[0]=="," or entrada[len(entrada)-1]=="," or entrada[entrada.find(",")]==entrada[entrada.find(",")+1]):
        print("Entrada inválida, escreva números separados por vírgula.")
        return(entradaInvalidaCilindro())
    entrada=entrada.split(",")
    raio=int(entrada[0])
    altura=int(entrada[1])
    distancia=int(entrada[2])
    if(raio>=100 or altura>10**4 or altura<distancia or distancia<40):
        print("Entrada inválida, respeite as restrições iniciais")
        return(entradaInvalidaCilindro())
    else:
        return(raio,altura,distancia)

raio,altura,distancia=entradaInvalidaCilindro()

def entradaCoordenada(raio):
    print("O segundo número deve ser entre 0º e 359º")
    print("Coloque o primeiro número -x se você quiser que o destino esteja na parte de cima do cilindro e coloque x se quiser que o destino esteja no corpo do cilindro")
    entrada=input("Digite dois números separados por vírgula para ser as coordenadas (x,y) do destino:")
    if(bool(re.search(r"[^-1234567890,]", entrada)) or entrada.count(",")!=1 or entrada[0]=="," or entrada[len(entrada)-1]==","):
        print("Entrada inválida. Escreva números separados por vírgula")
        return(entradaCoordenada(raio))
    entrada=entrada.split(",")
    electivire=int(entrada[0])
    circunferencia=int(entrada[1])
    if(circunferencia<0 or circunferencia>359):
        print("Entrada inválida. Siga as instruções")
        return(entradaCoordenada(raio))
    
    elif(electivire>0 and electivire>=altura):
        print("Entrada inválida. Siga as instruções")
        return(entradaCoordenada(raio))
    
    elif(electivire<0 and electivire<=raio):
        print("Entrada inválida. Siga as instruções")
        return(entradaCoordenada(raio))
    else:
        return(electivire, circunferencia)

electivire, circunferencia=entradaCoordenada((-1)*raio)

if(electivire>0):
    if(circunferencia<=180):
        horizontal=(circunferencia/180)*3.14*raio
    else:
        horizontal=((360-circunferencia)/180)*3.14*raio

    if(distancia>electivire):
        vertical=distancia-electivire
    else:
        vertical=electivire-distancia

    caminho=(horizontal**2+vertical**2)**(1/2)
    if(caminho%1>1/2):
        caminho=caminho//1+1
    else:
        caminho=caminho//1
    print(caminho)

else:
    caminho=altura-distancia+raio-electivire
    if(caminho%1>1/2):
        caminho=caminho//1+1
    else:
        caminho=caminho//1
        print(caminho)
#Fazer saída: Distância reta entre coordenada [electivire, circunferencia] e [distancia,0]

#Para corpo do cilindro, temos: 2*3,14*raio * altura.
#Para Topo do cilindro, temos: 3,14*raio**2
#Para distância, temos (x**2+y**2)**0.5. Tal que x é 2*3,14*raio*circunferencia/360. y=|distancia-electivire|
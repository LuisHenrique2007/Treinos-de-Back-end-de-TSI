n=int(input("Digite um número inteiro que diremos quantos números disíveis por ele são números livres de quadrados:"))
divisivel=[]
for x in range(n):
    if(n%(x+1)==0):
        divisivel.append(x+1)

quadradosPerfeitos=[]
for x in range(len(divisivel)):
    if(divisivel[x]**0.5%1==0):
        quadradosPerfeitos.append(divisivel[x])

        
x=0
while(len(divisivel)>x):
    for i in range(1, len(quadradosPerfeitos)):
        if(divisivel[x]%quadradosPerfeitos[i]==0):
            divisivel.remove(divisivel[x])
            x-=1
    x+=1
divisivel.remove(1)

print(len(divisivel))

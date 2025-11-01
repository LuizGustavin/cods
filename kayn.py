'''quantidade = int(input("digite a quantidade de números: "))
lista = []

for i in range (quantidade):
    numeros = int(input("digite os valores: "))
    lista.append(numeros)
lista.sort ()
print (lista[0], lista[-1])
'''

'''numero = int(input("digite seu número positivo: "))
lista = 1

for i in range (1, numero+1):
    lista *= i
print (lista)
'''

'''import time
numero = int(input("digite seu numero inteiro positivo: "))

for i in range (numero, 0, -1):
    time.sleep (0.0001)
    print(i) 
'''

'''lista = []
for i in range (100):
    numeros = int(input("digite seus numeros: "))
    lista.append(numeros)
    if numeros == 0:
        break
print(sum(lista))
   '''         

'''
numero = int(input("insira um número"))
for i in range (1,11,1):
    resultado = numero * i
    print(resultado)
'''

numero = int(input("informe o numero: "))

for i in range (0,numero+1,2):
    if numero %2==0:
        print (i)
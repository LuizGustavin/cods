'''numero = int(input("digite um número: "))
if  numero %2 == 0: 
    print("esse número é par")
elif numero %2 == 0 and numero < 0:
    print ("esse número é par e negativo")
elif numero > 0:
    print("esse número é impar")
else:
 print()
'''
'''idade = int(input("digite sua idade: "))

if idade <18:
    print("vc não pode votar")
else:
    print ("você pode votar")
'''
'''
num1 = int(input("digite o primeiro número: "))
num2 = int(input("digite o segundo número: "))

soma = num1 + num2
sub = num1 - num2
multi = num1 * num2
divi = num1 / num2

print ("a soma irá dar: ",soma)
print ("a subtração irá dar: ",sub)
print ("a multiplicação irá dar: ",multi)
print ("a divisão irá dar: ",divi)
'''

'''numero = int(input("digite seu número: "))

if numero %2 == 0:
    print("esse número é par")
elif numero %2 > 0:
    print("esse número é impar")
else:
    print("esse não é permitido")
 '''
 
'''
graus = int(input("me diga quantos graus está agora: ")) 

if graus < 10:
    print("está frio")
elif graus >= 10 and graus <=20:
    print("está agradavel")
else:
    print("está muito quente")
'''

'''
nota = float(input("digite sua nota: "))

if nota < 5:
    print("você foi reprovado")
elif nota >=5 and nota <=6.9:
    print("você está de recuperação")
else:
    print("você está aprovado")
'''

'''
velocidade = int(input("digite a velocidade que você estava: "))

if velocidade < 20:
    print ("você está abaixo do limite da via")
elif velocidade >=20 and velocidade <=80:
    print("dentro do limite da via")
else:
    print("a cima do limite, passivo de multa")
'''


'''numero = int(input("digite o numero que dejesa ver a tabuada: "))

for i in range (1,10,1):
    multi = numero * i
    print(f"{numero}x{i}=",multi)
'''

'''numero = int(input("digite seu número: "))
soma=0
for i in range(1,numero+1,1):
    soma =  + i
    print(f"{soma}")
'''


'''
import time
n = int(input("digite seu número: "))
for i in range (n,0,-1):
    time.sleep ((0.2))
    print(i)
print("explosão (CABUUUMMMMMMMM)")
'''


'''numero = int(input("Digite seu número par, para saber seus anteriores: "))

for i in range(0, numero+1, 2):
 print(i)
'''


'''numero1 = int(input("digiteu o primerio número: "))
numero2 = int(input("digite o segundo número: "))

for i in range(numero1,numero2,1):
    if i %2 != 0:
        print(i)
'''


'''
palavra = str(input("digite sua palavra: "))

for i in range (1,10,1):
        print(palavra)
'''


'''
idade = int(input("digite sua idade: "))
if idade <18:
    print("você não pode dirigir")
else: 
    print("você pode dirigir")
'''
   
'''  
nota = float(input("digite sua nota: "))
if nota >= 7:
    print("você está aprovado")
elif nota >=5 and nota <= 6.9:
    print("você está de recuperação")
else:
    print("você está repovado")
'''   
  
  
''' 
temperatura = int(input("digite o valor em graus celsius: "))
if temperatura >= 30:
    print("tá massa")
elif temperatura >20:
    if temperatura<29:
        print("agradavel")
else:
    print("frio")
'''

print("diga o comprimento dos três lados de um triangulo para saber que tipo ele é")

lado1 = float(input("digite o primeiro comprimento: "))
lado2 = float(input("digite o segundo comprimento: "))
lado3 = float(input("digite o terceiro comprimento : "))


if lado1 == lado2 == lado3:
    print("O triângulo é equilátero (todos os lados iguais).")
elif lado1 == lado2 or lado1 == lado3 or lado2 == lado3:
    print("O triângulo é isósceles (dois lados iguais).")
else:
    print("O triângulo é escaleno (todos os lados diferentes).")



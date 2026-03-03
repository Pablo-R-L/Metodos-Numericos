# T01
# Aluno: Pablo Rodrigues Lima

#Utilizando o Metodo da secante
import math
i=0.15 
r=140 
l=260 
c=25 
v=24

#numeros escolhidos por mim
a = 0.1
b = 0.2


#calculo da funcao
def formula(f):
    omega = math.pi * 2 * f
    res = -i + v/math.sqrt((r**2) + ((omega*l) - 1/(omega*c))**2)
    
    #formatação do f() para tolerancia de 4 casas decimais
    res = float(f"{res:.4f}")
    return res

fa = formula(a)
fb = formula(b)

#calculo do metodo da secante
def metSecante(a, b):
    res = ((a * fb) - (b * fa)) / (fb - fa) 
    #retorna os novos valores de b e a respectivamente
    return res, b

#como b vai sempre ser o novo
#o loop so depende do f() de b 
while fb != 0:
    #b vai sempre ser o proximo
    #a vai sempre ser o anterior
    [b, a] = metSecante(a, b)
    #fa assume o f anterior
    fa = fb
    #fb recebe o novo f
    fb = formula(b)
   

print(f"f = {b:.4f}")





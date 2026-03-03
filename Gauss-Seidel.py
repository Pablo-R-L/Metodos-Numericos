#Pablo Rodrigues Lima 
import numpy

x = [20,20,20,20,20,20,20,20,20,20]


#[9][9]
MATRIZ = numpy.array([
    [ 4, -1,  0, -1,  0,  0,  0,  0,  0,  0], #1
    [-1,  4, -1,  0, -1,  0,  0,  0,  0,  0], #2
    [ 0, -1,  4,  0,  0, -1,  0,  0,  0,  0], #3
    [-1,  0,  0,  4, -1,  0,  0,  0,  0,  0], #4
    [ 0, -1,  0, -1,  4, -1, -1,  0,  0,  0], #5
    [ 0,  0, -1,  0, -1,  4,  0, -1,  0,  0], #6
    [ 0,  0,  0,  0, -1,  0,  4, -1,  0,  0], #7
    [ 0,  0,  0,  0,  0, -1, -1,  4, -1,  0], #8
    [ 0,  0,  0,  0,  0,  0,  0, -1,  4, -1], #9
    [ 0,  0,  0,  0,  0,  0,  0,  0, -1,  4]  #10
])

MRES = numpy.array([
    -110,
     -30,
     -40,
    -110,
      -0,
     -15,
     -90,
     -25,
     -55,
     -65
])


#valor placeholder
erroRelativo = 0

def formulaErro(k0, k1):
    er = abs(k1 - k0) / abs(k1)

    #adapta para o nivel da tolerancia
    #er = int(er * 1e6)/1e6
    
    #dentro da tolerancia
    if er < 0.000001: 
        return 1
    #ainda maior q a tolerancia
    else:
        return 0


def novoX(ix):
    res = MRES[ix]
    
    #ix = posição do x que está sendo iterado
    #i = posição dos demais x's
    for i in range(10):
        if ix != i: res = res - (MATRIZ[ix][i] * x[i])
    res = res/MATRIZ[ix][ix]
    return res


#ao inves de checar o erro com cada x
#pega o x q sofreu a maior mudança
#se esse x está abaixo do erro relativo ent todos os outros tbm estao
valorDiff = 0
indiceDiff = 0
diffX = [20,20,20,20,20,20,20,20,20,20]


while erroRelativo != 1:
    for i in range(10):
        #iteração dos x's
        diffX[i] = novoX(i)

        #verifica qual x teve a maior mudança
        if abs(x[i] - diffX[i]) > valorDiff: 
            valorDiff = abs(x[i] - diffX[i])
            indiceDiff = i
    
    #verifica o erro de tolerancia com o x mais provavel de ser maior q a tolerancia
    erroRelativo = formulaErro(diffX[indiceDiff], x[indiceDiff])

    #atualiza os x's
    x = diffX.copy()
    

for i in range(10):
    x[i] = int(x[i]*1e6)/1e6
    if i != 9:
        print(f"X{i+1} = {x[i]}")
    else:
        print(f"X{i+1}= {x[i]}")





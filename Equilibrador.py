import numpy
ALPHA = 8.0

#objetivo é fazer com que a diagonal principal não tenha nenhum 0
#no final vai printar todos os valores da diagonal para mostrar que não há 0's

SIZE = 17;

MATRIZ = numpy.array([
    [-ALPHA,   0,      0,   1,  ALPHA,  0,  0,  0,   0,   0, 0,  0,     0,    0, 0,   0,   0],   # J2 Fx
    [-ALPHA,   0,     -1,   0, -ALPHA,  0,  0,  0,   0,   0, 0,  0,     0,    0, 0,   0,   0],   # J2 Fy
    [ 0,      -1,      0,   0,   0,     1,  0,  0,   0,   0, 0,  0,     0,    0, 0,   0,   0],   # J3 Fx
    [ 0,       0,      1,   0,   0,     0,  0,  0,   0,   0, 0,  0,     0,    0, 0,   0,   0],   # J3 Fy (f3 = 100000)
    [ 0,       0,      0,  -1,   0,     0,  0,  1,   0,   0, 0,  0,     0,    0, 0,   0,   0],   # J4 Fx
    [ 0,       0,      0,   0,   0,     0, -1,  0,   0,   0, 0,  0,     0,    0, 0,   0,   0],   # J4 Fy
    [ 0,       0,      0,   0, -ALPHA, -1,  0,  0, ALPHA, 1, 0,  0,     0,    0, 0,   0,   0],   # J5 Fx
    [ 0,       0,      0,   0,  ALPHA,  0,  1,  0, ALPHA, 0, 0,  0,     0,    0, 0,   0,   0],   # J5 Fy (=150000)
    [ 0,       0,      0,   0,   0,     0,  0, -1, -ALPHA, 0, 0,  1,  ALPHA,    0, 0,   0,   0],   # J6 Fx
    [ 0,       0,      0,   0,   0,     0,  0,  0, -ALPHA,  0, -1, 0, -ALPHA,    0, 0,   0,   0],   # J6 Fy
    [ 0,       0,      0,   0,   0,     0,  0,  0,   0,  -1, 0,  0,     0,    1, 0,   0,   0],   # J7 Fx
    [ 0,       0,      0,   0,   0,     0,  0,  0,   0,   0, 1,  0,     0,    0, 0,   0,   0],   # J7 Fy
    [ 0,       0,      0,   0,   0,     0,  0,  0,   0,   0, 0, -1,     0,    0, 0, ALPHA, 0],   # J8 Fx
    [ 0,       0,      0,   0,   0,     0,  0,  0,   0,   0, 0,  0,     0,    0,-1, -ALPHA, 0],   # J8 Fy
    [ 0,       0,      0,   0,   0,     0,  0,  0,   0,   0, 0,  0, -ALPHA,   -1, 0,   0,   1],   # J9 Fx
    [ 0,       0,      0,   0,   0,     0,  0,  0,   0,   0, 0,  0,  ALPHA,    0, 1,   0,   0],   # J9 Fy ( =100000)
    [ 0,       0,      0,   0,   0,     0,  0,  0,   0,   0, 0,  0,     0,    0, 0, -ALPHA, -1],   # J10 Fx
], dtype=float)

nsHabitados = [None] * SIZE 
posSolv = [None] * SIZE #possivel solucoes
pla = [None] * SIZE #placeholder

#guarda em posSolv as posicoes em que nao ha 0 em cada linha
#exemplo: se a linha 5 tem a posicao [0] e [8] diferentes de 0, posSOlv[5] = [0, 8]
for i in range(SIZE):
    count = 0 #numero de elementos no array que nao sao 0
    for j in range(SIZE):
        if MATRIZ[i][j] != 0:
            pla[count] = j
            count += 1

    posSolv[i] = [None] *count
    for j in range(count):
        posSolv[i][j] = pla[j]


#linhaSolv = casa que vai manter o valor
#e elimina esse valor de todas as outras linhas
#o objetivo é deixar cada array em posSolv com apenas um elemento
def removeIndice(linhaSolv, valor):
    des = posSolv.copy()
    for j in range(SIZE):
        #procura o valor dentro de outras linhas
        if j != linhaSolv and valor in posSolv[j] and len(posSolv[j])> 1:
            #procura o indice do valor
            indice = des[j].index(valor)
            del des[j][indice]
    return des
    #remove 'valor' de todos os outras linhas de de posSolv


#vai procurar, dentro de uma linha, o valor que tem a menor quantia de aparições
def get_least_appearing(linha):
    valorMenosAp = 0
    aparicoes = 18
    for i in range(len(posSolv[linha])):
        contValorT = 0
        for j in range(SIZE):
            if j != linha and posSolv[linha][i] in posSolv[j]:
                contValorT += 1
        if contValorT < aparicoes:
            valorMenosAp = posSolv[linha][i]
            aparicoes = contValorT
    
    return valorMenosAp

#funcao que vai procurar casas com apenas 2 valores (ou a menor quantia) 
def get_smallest_casa():
    menor_casa = 0
    menor_casa_len = 18
    for i in range(SIZE):
        if len(posSolv[i]) > 1 and len(posSolv[i]) < menor_casa_len:
            menor_casa = i
            menor_casa_len = len(posSolv[i])
    return menor_casa


#funca que vai verificar se todas as casas tem apenas um valor
def all_set():
    for casa in posSolv:
        if len(casa) > 1:
            return False
    return True

#repete o processo ate ficar com apenas 1 valor em cada casa
while not all_set():
    #dps roda o msm loop da linha 58 dnv pra ver se alguma outra casa tem apenas um valor
    for i in range(SIZE):
        if len(posSolv[i]) == 1:
            posSolv = removeIndice(i, posSolv[i][0]).copy()
            nsHabitados[i] = posSolv[i][0]

    #vai escolher a casa com menos opcoes de valores pra ser o linhaSolv em removeIndice()
    menor_casa = get_smallest_casa()
    #pega o valor mais raro em posSolv[menor_casa]
    valor_raro = get_least_appearing(menor_casa)
    #remove a outra opcao de valor dessa casa
    posSolv[menor_casa] = [valor_raro].copy()
    removeIndice(menor_casa, valor_raro)

#verifica se todos os valores sao unicos
for i in posSolv:
    conta_repticoes = 0
    for x in posSolv:
        if i[0] == x[0]:
            conta_repticoes +=1
    #como está comparando a lista com ela mesma, é claro que 1 repeticao vai existir
    #por isso conta_repeticoes > 1
    if conta_repticoes > 1:
        print(f"o numero {i[0]} da casa i repetiu em outra casa")
        break

print("Pronto")

#Matriz solucionada
solv = [None] * SIZE
for i in range(SIZE):
    solv[posSolv[i][0]] = MATRIZ[i].copy()
for i in range(SIZE):
    print(solv[i][i])
    if solv[i][i] == 0:
        print(f"errado, [{i}][{i}] = 0")

#é mais facil de observar a manipulacao de dados dentro de um txt
# with open("posSolv.txt", "w")as f:
#     for i in posSolv:
#         f.write(f"{i}\n")
with open("matriz.txt", "w") as f:
    for i in solv:
        f.write("\n")
        for j in i:
            f.write(f"{j}, ")

#Pablo Rodrigues Lima
import numpy
import math

fs =  [None] * 17
alpha = math.sin(45)


#a maldita matriz que o professor passou por imagem (nao pude dar ctrl+c)
MATRIZ = numpy.array([
    [-alpha,   0,      0,   1,  alpha,  0,  0,  0,   0,   0, 0,  0,     0,    0, 0,   0,   0],      # J2 Fx
    [-alpha,   0,     -1,   0, -alpha,  0,  0,  0,   0,   0, 0,  0,     0,    0, 0,   0,   0],      # J2 Fy
    [ 0,      -1,      0,   0,   0,     1,  0,  0,   0,   0, 0,  0,     0,    0, 0,   0,   0],      # J3 Fx
    [ 0,       0,      1,   0,   0,     0,  0,  0,   0,   0, 0,  0,     0,    0, 0,   0,   0],      # J3 Fy (f3 = 100000)
    [ 0,       0,      0,  -1,   0,     0,  0,  1,   0,   0, 0,  0,     0,    0, 0,   0,   0],      # J4 Fx
    [ 0,       0,      0,   0,   0,     0, -1,  0,   0,   0, 0,  0,     0,    0, 0,   0,   0],      # J4 Fy
    [ 0,       0,      0,   0, -alpha, -1,  0,  0, alpha, 1, 0,  0,     0,    0, 0,   0,   0],      # J5 Fx
    [ 0,       0,      0,   0,  alpha,  0,  1,  0, alpha, 0, 0,  0,     0,    0, 0,   0,   0],      # J5 Fy (=150000)
    [ 0,       0,      0,   0,   0,     0,  0, -1, -alpha, 0, 0,  1,  alpha,    0, 0,   0,   0],    # J6 Fx
    [ 0,       0,      0,   0,   0,     0,  0,  0, -alpha,  0, -1, 0, -alpha,    0, 0,   0,   0],   # J6 Fy
    [ 0,       0,      0,   0,   0,     0,  0,  0,   0,  -1, 0,  0,     0,    1, 0,   0,   0],      # J7 Fx
    [ 0,       0,      0,   0,   0,     0,  0,  0,   0,   0, 1,  0,     0,    0, 0,   0,   0],      # J7 Fy
    [ 0,       0,      0,   0,   0,     0,  0,  0,   0,   0, 0, -1,     0,    0, 0, alpha, 0],      # J8 Fx
    [ 0,       0,      0,   0,   0,     0,  0,  0,   0,   0, 0,  0,     0,    0,-1, -alpha, 0],     # J8 Fy
    [ 0,       0,      0,   0,   0,     0,  0,  0,   0,   0, 0,  0, -alpha,   -1, 0,   0,   1],     # J9 Fx
    [ 0,       0,      0,   0,   0,     0,  0,  0,   0,   0, 0,  0,  alpha,    0, 1,   0,   0],     # J9 Fy ( =100000)
    [ 0,       0,      0,   0,   0,     0,  0,  0,   0,   0, 0,  0,     0,    0, 0, -alpha, -1],    # J10 Fx
], dtype=float)

MRES = numpy.array([
                        0,
                        0,
                        0,
                        100000,
                        0,
                        0,
                        0,
                        150000,
                        0,
                        0,
                        0,
                        0,
                        0,
                        0,
                        0,
                        100000,
                        0])



#a posicao de cada linha em que ela devia estar para que nao haja '0' na diagonal principal
solv =[ 0,
        4,
        1,                               
        2,
        3,
        6,
        5,
        8,
        7,
        12,
        9,
        10,
        11,
        15,
        13,
        14,
        16 ]
matrizCorrigida = [None] * 17
for i in range(17):
    matrizCorrigida[solv[i]] = MATRIZ[i].copy()



for i in range(17):
    for y in range(i+1, 17):
        if matrizCorrigida[y][i] != 0:
            mult = matrizCorrigida[y][i] / matrizCorrigida[i][i]
            res = MRES[y] - (MRES[i] * mult)
            MRES[y] = int(res*1e6)/1e6
            for x in range(17):
                res = matrizCorrigida[y][x] - (matrizCorrigida[i][x] * mult)
                matrizCorrigida[y][x] = res



for i in range(16, -1, -1):
    res = MRES[i]
    for f in range(i+1, 17):
        if fs[f] is not None and (matrizCorrigida[i][f] != 0).all():
            res -= matrizCorrigida[i][f] * fs[f]
    res = res/matrizCorrigida[i][i]
    fs[i] = res



for i in range(17):
    print(fs[i])


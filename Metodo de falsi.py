#tolerancia ate a quarta casa decimal


#formula da funcao do grafico da questao
def funcao(sa):
    res = sa**2 - 2
    return float(f"{res:.4f}")

def falsi(a, b):
    fb = funcao(b)
    fa = funcao(a)
    fm = 1
    if fa * fb >= 0:
        print("houve algum erro")
        return (0,0)
    while fm != 0:
        #pega o novo ponto medio de acordo com falsi
        m = float(f"{((a*fb)-(b*fa))/(fb-fa):.4f}")
        #calcula a posicao do ponto medio
        fm = funcao(m)
        #determina a posicao do ponto medio no grafico
        if fm > 0: 
            a = m
            fa = fm
        else: 
            b = m  
            fb = fm
    #retorna o ponto desejado e sua posicao no grafico (que deve ser 0)
    return (m, fm)



[result_1, result_2] = falsi(3, 1)

print(f"{result_1}, {result_2}")
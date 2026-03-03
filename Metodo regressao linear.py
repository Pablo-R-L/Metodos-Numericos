#Pablo Rodrigues Lima 
#precisa ter os DadosExp.txt dentro da mesma pasta que este arquivo
for k in range(1,6):
    with open(f"DadosExp{k}.txt", "r") as f:
        #a primeira linha é apenas pra quantas iteracoes
        lista = list(f).copy()

    n = int(lista[0])
    y = [None] * (n)
    x = [None] * (n)

    for i in range(1, len(lista)):
        valores = lista[i].split()
        y[i-1] = float(valores[1])
        x[i-1] = float(valores[0])
        

    a =0
    b =0
    Ax_de_A =0
    Ax_de_B =0
    Ay_constante =0
    derivada_parcial_A =0

    Bx_de_A =0
    Bx_de_B =0
    By_constante =0
    derivada_parcial_B =0
    for i in range(n):
        #derivada parcial de A
        #a += 2*(y[n] - ax[n] - b)*x[n]
        #a*Ax_de_A + b*Ax_de_B = Ay_constante
        Ax_de_A += x[i] * x[i] * 2
        Ax_de_B += 1 * x[i] * 2
        Ay_constante += y[i] * x[i] * 2
        #constantes*(Ay_contante - Ax_de_A - Ax_de_B) = 0
        #------------------------------------------------
        #derivada parcial de B
        #2*(y[n] - a[x] - b)
        #a*Bx_de_A + b*Bx_de_B = By_constante
        Bx_de_A += (x[i] * 2)
        Bx_de_B +=( 1 * 2)
        By_constante += (y[i] * 2)
        

    #print("vamos igualar os b's para descobrir a")
    #print(f"multiplicando a primeira linha por -{Bx_de_B}")
    #print(f"e a segunda linha por +{Ax_de_B}:\n----")
    ##print(f"b = ({Ay_constante} - (a*{Ax_de_A}))/{Ax_de_B}\n")

    Ax_de_A2 = Ax_de_A* (-Bx_de_B)
    #print(f"x de A na linha da derivada parcial de A = {Ax_de_A2} = {Ax_de_A}* ({-Bx_de_B})")
    Ay_constante2 = Ay_constante *(-Bx_de_B)
    #print(f"y na linha da derivada parcial de A = {Ay_constante2} = {Ay_constante} *({-Bx_de_B})\n----")

    Bx_de_A *= Ax_de_B
    By_constante *= Ax_de_B
    #print(f"x de A na linha da derivada parcial de B= {Bx_de_A}, foi multiplicado por {Ax_de_B}")
    #print(f"y na linha da derivada parcial de B = {By_constante}, foi multiplicado por {Ax_de_B}\n----")

    #print(f"a = ({Ay_constante2} + {By_constante})/({Ax_de_A2 + Bx_de_A})")
    a = (Ay_constante2 + By_constante)/(Ax_de_A2 + Bx_de_A)
    #print(f"b = ({By_constante} - (a*{Bx_de_A}))/{Bx_de_B}\nResultado:")
    b = (Ay_constante - (a*Ax_de_A))/Ax_de_B

    print(f"DadosExp{k} => a = {a} | b = {b}")

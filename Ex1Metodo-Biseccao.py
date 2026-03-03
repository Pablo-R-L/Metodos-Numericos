# T01
# Aluno: Pablo Rodrigues Lima
# Matrícula: 231029841

#Utilizando metodo da bissecção
import math
#valores dado pelo enunciado
i=0.15 
r=140 
l=260 
c=25 
v=24
#apenas para inicializar
resultado = 0.1

#esses sao os valores que escolhi pra a e b
#mas achei que seria mais interessante deixar o codigo escolher
# a = 0
# b = 0.9


#essa funcao vai escolher o valor de a e b
#sera calculada a funcao com f = 5 e subtraindo cada iteracao
#o loop para quando o primeiro valor de sinal invertido for encontrado
#entao a vai ser o primeiro valor positivo encontrado e b sera o ultimo valor negativo encontrado
def selecionarAB():
    # f(a) deve ser positivo e f(b) deve ser negativo para esse codigo funcionar 
    sa = 5
    sb = 0
    somega = math.pi * 2 * sa
    sresultado = -i + v/math.sqrt((r**2) + ((somega*l) - 1/(somega*c))**2)
    
    #registra se f(a) começa como negativo ou positivo
    anegative = False 
    if sresultado < 0:
        anegative = True
    
    #acho que de 5 a menos -5 é um intervalo decente para procurar a raiz
    while sa > -5:
        somega = math.pi * 2 * sa
        sresultado = -i + v/math.sqrt((r**2) + ((somega*l) - 1/(somega*c))**2)
        
        #se f(a) comecou negativo
        if anegative: 
            #f(a) continua negativo, nada de novo, roda o loop de novo
            if sresultado < 0:
                sa -= 0.003
            #f(a) se tornou positivo, intervalo com a raiz da funcao encontrado
            else:
                #a vai dar sua iteracao anterior ao b para que f(b) < 0
                sb = sa + 0.003
                return (sa, sb)
        #se f(a) comecou positivo
        else:
            #f(a) continua positivo, nada de novo
            if sresultado > 0:
                sa -= 0.003
            #f(a) se tornou negativo, intervalo com a raiz encontrado
            
            else:
                #a vai dar seu valor ao b (para que f(b) < 0) e voltar uma iteracao
                sb = sa
                sa += 0.003
                return(sa, sb)




[a, b] = selecionarAB()
print(f"selecionado {a:.4f} para a e {b:.4f} para b")

#f será a media entre a e b
f = (a + b)/2



while resultado != 0.0:
    omega = math.pi * 2 * f
    resultado = -i + v/math.sqrt((r**2) + ((omega*l) - 1/(omega*c))**2)
    resultado = float(f"{resultado:.4f}")

    #entao se o resultado for positivo atualiza o a
    #se for negativo atualiza o b
    #se for 0, chegamos ao fim
    if resultado == 0:
        print(f"O f sera: {f:.4f}")
        break
    # ponto 0 entre f e b
    elif resultado > 0:
        a = f
    # ponto 0 entre f e a
    elif resultado < 0:
        b = f

    f = (a + b)/2
    




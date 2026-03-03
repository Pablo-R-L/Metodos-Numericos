import math

r_km = [0, 800, 1200, 1400, 2000, 3000, 3400, 3600, 4000, 5000, 5500, 6370]

p_kgm = [13000, 12900, 12700, 12000, 11650, 10600, 9900, 5500, 5300, 4750, 4500, 3300]

m = 0

#converter o raio de km para m
for i in range(len(r_km)):
    r_km[i] = r_km[i] * 1000

def formula_trapezio(r1,r2,p1,p2):
    #altura (diferença entre os r) /2
    #base menor  + maior (p1 + p2)
    y1 = p1 * 4 * math.pi * (r1**2)
    y2 = p2 * 4 * math.pi * (r2**2)

    return (y1 + y2) * (abs(r1-r2)/2)
    


for i in range(1, len(r_km)):
    m += formula_trapezio(r1 = r_km[i-1], r2= r_km[i], p1= p_kgm[i-1], p2= p_kgm[i])

print(m)
    






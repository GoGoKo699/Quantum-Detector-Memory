from math import exp
for d in [2,4,8,16,32,64]:
    M=d*d-1
    p=d**-5
    assert abs((d-1)/M-1/(d+1))<1e-14
    A=32*d**5
    assert exp(-A*p/2)+(M-1)*exp(-A*(1-p)/(2*(M-1)**2))<.1
print('Rare-coordinate and simultaneous confidence budgets checked')

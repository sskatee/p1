import sys
sys.setrecursionlimit(100000)

def f(x, a=0.5, b=2, c=1):
    if x<=-1: return a*x-b
    elif -1<x<1: return c*x**3
    else: return b*x + a*c

x1=-2
x2=3
for x in range(x1, x2+1):
    print(f(x))

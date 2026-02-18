# map colouring

g={'A':['B','C'],'B':['A','C'],'C':['A','B']}
c=['R','G','B']
r={}

def solve():
    if len(r)==len(g): return True
    for n in g:
        if n not in r:
            for col in c:
                if all(r.get(x)!=col for x in g[n]):
                    r[n]=col
                    if solve(): return True
                    del r[n]
            return False

solve()
print(r)

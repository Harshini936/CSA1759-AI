#travelling salesman

from itertools import permutations

d=[[0,10,15,20],[10,0,35,25],[15,35,0,30],[20,25,30,0]]
c=range(4)
best=999
path=()

for p in permutations(c):
    cost=sum(d[p[i]][p[i+1]] for i in range(3))+d[p[3]][p[0]]
    if cost<best:
        best=cost
        path=p

print("Path:", path+(path[0],))
print("Cost:", best)

from collections import deque

A,B,T=4,3,2
q=deque([((0,0),[(0,0)])])
v={(0,0)}

while q:
    (x,y),path=q.popleft()
    if T in (x,y):
        print("Steps:")
        for p in path: print(p)
        break

    for s in {(A,y),(x,B),(0,y),(x,0),
              (x-min(x,B-y),y+min(x,B-y)),
              (x+min(y,A-x),y-min(y,A-x))}-v:
        v.add(s)
        q.append((s,path+[s]))

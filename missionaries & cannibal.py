#missinories & cannibals

from collections import deque
ok=lambda m,c:(m==0 or m>=c)and(3-m==0 or 3-m>=3-c)
q=deque([((3,3,1),[])]);v=set()
while q:
 (m,c,b),p=q.popleft()
 if(m,c,b)==(0,0,0):print(*p,sep="\n");break
 if(m,c,b)in v:continue
 v.add((m,c,b))
 for x,y in[(1,0),(2,0),(0,1),(0,2),(1,1)]:
  a,d,n=(m-x,c-y,0)if b else(m+x,c+y,1)
  if 0<=a<=3 and 0<=d<=3 and ok(a,d):
   q.append(((a,d,n),p+[f"{'Carry'if b else'Return'} {x}m {y}c"]))



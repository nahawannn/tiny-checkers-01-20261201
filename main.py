import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
G=60000;D=8;I=1000000
A=[0,2,5,9,14,20,28,40]
N=[]
for s in range(64):
 r,f=divmod(s,8);a=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  x,y=r+dr,f+df
  if 0<=x<8 and 0<=y<8:
   t=x*8+y;j=None;x2,y2=r+2*dr,f+2*df
   if 0<=x2<8 and 0<=y2<8:j=x2*8+y2
   a.append((t,j))
  else:a.append((None,None))
 N.append(a)
T={};C=0;K={}
def S(n):return (int(n[1])-1)*8+ord(n[0])-97
def P(o):
 b=[0]*64;v={"b":1,"B":2,"w":-1,"W":-2};z=o.split()
 for k,ch in enumerate(z[0]):
  r=k//4;f=(k%4)*2+r%2;b[r*8+f]=v.get(ch,0)
 return b,1 if z[1]=="b" else -1
def R(p,d):return range(4) if abs(p)==2 else range(2) if d>0 else range(2,4)
def J(b,s,d,pa,cp,re):
 p=b[s]
 for i in R(p,d):
  t,j=N[s][i]
  if j is not None and b[t]*d<0 and b[j]==0:
   c=b[t];b[s]=0;b[t]=0;b[j]=p;pa.append(j);cp.append((t,c))
   if(p==1 and j//8==7)or(p==-1 and j//8==0):re.append((list(pa),list(cp)))
   else:
    m=len(re);J(b,j,d,pa,cp,re)
    if len(re)==m:re.append((list(pa),list(cp)))
   pa.pop();cp.pop();b[j]=0;b[t]=c;b[s]=p
def M(b,d):
 z=[]
 for s,p in enumerate(b):
  if p*d>0:J(b,s,d,[s],[],z)
 if z:return z
 for s,p in enumerate(b):
  if p*d>0:
   for i in R(p,d):
    t,_=N[s][i]
    if t is not None and b[t]==0:z.append(([s,t],[]))
 return z
def Y(b,m):
 p=b[m[0][0]]
 for c,_ in m[1]:b[c]=0
 b[m[0][0]]=0;e=m[0][-1]
 b[e]=2 if p==1 and e//8==7 else -2 if p==-1 and e//8==0 else p
 return p
def Z(b,m,p):
 b[m[0][-1]]=0;b[m[0][0]]=p
 for c,v in m[1]:b[c]=v
def V(b,d):
 s=4
 for i,p in enumerate(b):
  if p:
   r,f=divmod(i,8)
   if abs(p)==1:v=100+(A[r] if p>0 else A[7-r])+(4 if f in(2,3,4,5) else 0)
   else:v=300+(6-abs(f-3)-abs(r-3))*3
   s+=v if p>0 else -v
 return s*d
def O(z,b,y):
 def k(m):
  v=sum(300 if abs(c[1])==2 else 100 for c in m[1]);e=m[0][-1];p=b[m[0][0]]
  cr=(p==1 and e//8==7)or(p==-1 and e//8==0)
  return(-v,not cr,0 if K.get(y)==m[0] else 1)
 return sorted(z,key=k)
def Q(b,d,a,e,y):
 global C
 C+=1
 if C>G:raise TimeoutError
 z=M(b,d)
 if not z:return -I+y
 s=V(b,d)
 if s>=e:return e
 if s>a:a=s
 for m in O([m for m in z if m[1]],b,y):
  p=Y(b,m);s=-Q(b,-d,-e,-a,y+1);Z(b,m,p)
  if s>=e:return e
  if s>a:a=s
 return a
def F(b,d,p,a,e,y):
 global C
 C+=1
 if C>G:raise TimeoutError
 k=(bytes([x+2 for x in b]),d)
 t=T.get(k)
 bm=None
 if t and t[0]>=p:
  if t[2]==0:return t[1]
  if t[2]==1 and t[1]>a:a=t[1]
  elif t[2]==2 and t[1]<e:e=t[1]
  if a>=e:return t[1]
  bm=t[3]
 z=M(b,d)
 if not z:return -I+y
 if p<=0:return Q(b,d,a,e,y)
 a0=a;w=-I;wm=None
 zl=O(z,b,y)
 if bm and bm in [m[0] for m in zl]:
  zl.sort(key=lambda m:0 if m[0]==bm else 1)
 for m in zl:
  q=Y(b,m);s=-F(b,-d,p-1,-e,-a,y+1);Z(b,m,q)
  if s>w:w=s;wm=m[0]
  if s>a:a=s
  if a>=e:
   if not m[1]:K[y]=m[0]
   break
 T[k]=(p,w,0 if a0<w<e else 1 if w>=e else 2,wm)
 return w
def H(b,d,legal):
 global C
 ms=[]
 for mv in legal:
  pa=[S(mv[i:i+2])for i in range(0,len(mv),2)];cp=[]
  for x,y in zip(pa,pa[1:]):
   if abs(x//8-y//8)==2:cp.append(((x+y)//2,b[(x+y)//2]))
  ms.append(((pa,cp),mv))
 if len(ms)==1:return legal[0]
 ms.sort(key=lambda x:(-sum(300 if abs(c[1])==2 else 100 for c in x[0][1]),x[1]))
 best=ms[0][1]
 C=0
 for p in range(1,D+1):
  try:
   a=-I;cur=best
   for m,mv in ms:
    q=Y(b,m);s=-F(b,-d,p-1,-I,-a,1);Z(b,m,q)
    if s>a:a=s;cur=mv
   best=cur
  except TimeoutError:break
 return best
def W(path,body):
 r=u.Request(E+path,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as x:return json.load(x)
 except u.HTTPError as e:sys.exit(f"{path}: HTTP {e.code}")
while True:
 g=W("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b,d=P(g["position"]);g=W("/move",{"game":g["game"],"move":H(b,d,g["legal_moves"])})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)

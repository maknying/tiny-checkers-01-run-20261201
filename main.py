import json,os,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
V=150
A=[ord(x)-48 for x in '/08040800000000/105050200407070360:0:0700;0>0>0:?0@0@0@00000000/']
K=[ord(x)-48 for x in '*00030-00006030-00609030060<09033090<06003090600-03060000-03000*']
G=(1<<64)-1
H=0x8080808080808080;Q=0x0101010101010101
S=((9,G^H),(7,G^Q),(-7,G^H),(-9,G^Q))
n=0;L=0;e=m=c=0
T={}
X=Exception
def j(B,d,s,w,pa,cm,ck,o):
 u=d*2;z=(1-d)*2
 M,N,O,P=B[u],B[u+1],B[z],B[z+1]
 E=O|P;Y=M|N|E
 b=1<<s;f=0
 def sw():
  if w:B[u+1]^=b|l
  else:B[u]^=b|l
  if a&P:B[z+1]^=a
  else:B[z]^=a
 for sh,Y2 in S:
  if not w and ((sh>0)!=(d==0)):continue
  a=(b&Y2)<<sh if sh>0 else (b&Y2)>>-sh
  if not a or not(a&E):continue
  l=((a&Y2)<<sh&G if sh>0 else (a&Y2)>>-sh)
  if not l or l&Y:continue
  f=1;ls=l.bit_length()-1
  cm2=cm|a^(a&P);ck2=ck|a&P
  sw()
  if not w and ls^63*d>=56:o.append((pa[0],ls,cm2,ck2,pa+(ls,)))
  else:j(B,d,ls,w,pa+(ls,),cm2,ck2,o)
  sw()
 if not f and len(pa)>1:o.append((pa[0],s,cm,ck,pa))
def g(B,d):
 u=d*2;z=(1-d)*2
 M,N,O,P=B[u],B[u+1],B[z],B[z+1]
 E=O|P;Y=M|N|E;jp=0;o=[]
 for sh,Y2 in S:
  pc=M|N if (sh>0)==(d==0) else N
  a=(pc&Y2)<<sh if sh>0 else (pc&Y2)>>-sh
  l=((a&E&Y2)<<sh&G&~Y if sh>0 else (a&E&Y2)>>-sh&~Y)
  jp|=((l>>(2*sh)) if sh>0 else (l<<(-2*sh))&pc)
  tg=(a&~Y&G) if sh>0 else (a&~Y)
  while tg:
   b=tg&-tg;t=b.bit_length()-1;tg^=b;f=t-sh;o.append((f,t,0,0,(f,t)))
 if jp:
  o=[]
  while jp:
   b=jp&-jp;s=b.bit_length()-1;jp^=b;j(B,d,s,(B[u+1]>>s)&1,(s,),0,0,o)
 return o
def d(B,sd,mv,un=0):
 global e,m,c
 f,t,cm,ck,pa=mv
 u=sd*2;z=(1-sd)*2
 fb=1<<f;tb=1<<t
 if un:
  w,dE,dM,dN=un;e-=dE;m-=dM;c-=dN
 else:
  w=(B[u+1]>>f)&1
  sg=1-2*sd;f2=f^63*sd;t2=t^63*sd
  TT=K if w else A
  cr=(not w) and t2>=56
  dE=sg*((V+K[t2])-(100+A[f2])) if cr else sg*(TT[t2]-TT[f2])
  dM=sg*(V-100) if cr else 0
  if cr:w=2
  dN=0
  for x,vv,T2 in((cm,100,A),(ck,V,K)):
   while x:
    b=x&-x;s=b.bit_length()-1;x^=b;dN-=1
    dE+=sg*(vv+T2[s^63*(1-sd)]);dM+=sg*vv
  e+=dE;m+=dM;c+=dN
 Y=u+1 if w else u
 if w==2:B[u]^=fb;B[Y]^=tb
 else:B[Y]^=fb|tb
 if un:B[z]|=cm;B[z+1]|=ck
 else:B[z]&=~cm;B[z+1]&=~ck
 return (w,dE,dM,dN) if not un else 0
def s(B,sd,dep,a,be,q):
 global n
 n+=1
 if n>L:raise X
 if q>=40:return 0
 kk=(*B,sd,q);en=T.get(kk)
 if en and en[0]>=dep and (en[1]==0 or (en[2]>=be if en[1]==1 else en[2]<=a)):return en[2]
 mv=g(B,sd)
 if not mv:return -100000
 if dep<=0 and not(mv[0][2]|mv[0][3]):
  return (e+m*(24-c)//96+3)*(1-2*sd)
 tm=en[3] if en else None
 mv.sort(key=lambda x:-10**7 if x==tm else -1000-100*len(x[4])-300*x[3].bit_count() if x[2]|x[3] else 0)
 best=-10**9;bm=None;al=a
 for mv2 in mv:
  cc=mv2[2]|mv2[3]
  un=d(B,sd,mv2)
  sc=-s(B,1-sd,dep if cc else dep-1,-be,-al,0 if cc else q+1)
  d(B,sd,mv2,un)
  if sc>best:best=sc;bm=mv2
  if sc>al:al=sc
  if al>=be:break
 T[kk]=(dep,0 if a<best<be else 1 if best>=be else 2,best,bm)
 return best
def C(B,sd,q):
 global n,e,m,c,L
 mv=g(B,sd)
 if len(mv)==1:return mv[0]
 T.clear();n=0
 L=2600+650*c
 best=mv[0]
 for dep in range(1,40):
  try:
   al=-10**9;bb=mv[0]
   for mv2 in mv:
    un=d(B,sd,mv2)
    sc=-s(B,1-sd,dep-1,-10**9,10**9,0 if (mv2[2]|mv2[3]) else q+1)
    d(B,sd,mv2,un)
    if sc>al:al=sc;bb=mv2
   best=bb
  except X:
   break
 return best
def p(pa,bo):
 rq=u.Request(U+pa,data=json.dumps(bo).encode())
 try:
  with u.urlopen(rq) as r:return json.load(r)
 except Exception:
  return None
def r(po):
 f=po.split();B=[0,0,0,0];p=q=t=0
 for i,ch in enumerate(f[0]):
  vv=".bBwW".find(ch)
  if vv:
   sq=i//4*8+2*(i%4)+(i//4&1);B[vv-1]|=1<<sq;t+=1
   sg=1-2*(vv>2);TT=A if vv%2 else K;q+=sg*(100 if vv%2 else V);p+=sg*TT[sq^63*(vv>2)]
 return B,0 if f[1]=='b' else 1,int(f[2]),p+q,q,t
while True:
 gg=p("/game",{})
 if not gg or gg.get("status")=="done":break
 while gg.get("status")=="your_move":
  B,sd,q,e,m,c=r(gg["position"]);lg=gg["legal_moves"]
  mv=C(B,sd,q)
  ms="".join(chr(97+x%8)+str(x//8+1) for x in mv[4])
  ng=p("/move",{"game":gg["game"],"move":ms})
  if ng is None:ng=p("/move",{"game":gg["game"],"move":lg[0]})
  if ng is None:break
  gg=ng

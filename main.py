import json as J,os,urllib.request as U,random as R
ST=[-1]*128;JM=[-1]*128
for s in range(32):
 r=s//4;f=s%4*2+r%2
 for k,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=r+a,f+b;ST[s*4+k]=x*4+y//2 if 0<=x<8 and 0<=y<8 else -1
  x,y=r+2*a,f+2*b;JM[s*4+k]=x*4+y//2 if 0<=x<8 and 0<=y<8 else -1
NM=[chr(97+(s%4)*2+(s//4)%2)+str(s//4+1) for s in range(32)]
AD=[0,0,2,4,7,11,16,0];MP=[0]*32;KP=[0]*32
for s in range(32):
 r=s//4;f=s%4*2+r%2;v=AD[r]
 if 2<=r<=5 and 2<=f<=5:v+=3
 if f==0 or f==7:v-=1
 if r==0:v+=8 if f in(2,6) else 4 if f==4 else 0
 MP[s]=v;KP[s]=3*(min(f,7-f)+min(r,7-r))-6
MW=[MP[31-s] for s in range(32)]
R.seed(99);Z=[R.getrandbits(64) for _ in range(170)]
def bits(m):
 while m:b=m&-m;yield b.bit_length()-1;m^=b
S=[0]*7;N=0;L=0;AB=0;TT={}
def moves():
 t=S[3];us,th=(S[0],S[1]) if t==0 else (S[1],S[0]);oc=S[0]|S[1];cp=[];qu=[]
 def jp(s,path,oc2,th2,tk,king,ds):
  f=0
  for d in ds:
   ld=JM[s*4+d]
   if ld<0 or oc2>>ld&1 or not th2>>ST[s*4+d]&1:continue
   md=ST[s*4+d];f=1;nk=tk|1<<md
   if not king and(ld>=28 if t==0 else ld<4):cp.append((path+(ld,),nk,1))
   else:jp(ld,path+(ld,),oc2&~(1<<md),th2&~(1<<md),nk,king,ds)
  if not f and tk:cp.append((path,tk,0))
 for s in bits(us):
  k=S[2]>>s&1;ds=range(4) if k else range(2*t,2*t+2)
  jp(s,(s,),oc&~(1<<s),th,0,k,ds)
  if not cp:
   for d in ds:
    to=ST[s*4+d]
    if to>=0 and not oc>>to&1:qu.append(((s,to),0,1 if not k and(to>=28 if t==0 else to<4) else 0))
 return cp if cp else qu
def score():
 t=S[3];m=p=0
 for bb,sg,tb in((S[0],1,MP),(S[1],-1,MW)):
  for s in bits(bb):
   if S[2]>>s&1:m+=175*sg;p+=KP[s]*sg
   else:m+=100*sg;p+=tb[s]*sg
 n=(S[0]|S[1]).bit_count();v=m+p+m*(24-n)//96
 return v if t==0 else -v
def apply(mv):
 p,cp,cr=mv;f=p[0];e=p[-1];t=S[3];wk=S[2]>>f&1
 st=S[:];nq=0 if cp else S[4]+1
 S[6]^=Z[(t*2+wk)*32+f]^Z[(t*2+(wk or cr))*32+e]^Z[128]^Z[129+S[4]]^Z[129+nq]
 for x in bits(cp):S[6]^=Z[((1-t)*2+(S[2]>>x&1))*32+x]
 if t==0:S[0]=(S[0]^(1<<f))|(1<<e);S[1]&=~cp
 else:S[1]=(S[1]^(1<<f))|(1<<e);S[0]&=~cp
 k=S[2]&~cp
 if wk:k^=(1<<f)|(1<<e)
 elif cr:k|=1<<e
 S[2]=k;S[4]=nq;S[3]=1-t;S[5]+=1
 return st
def search(D,A,Be,y):
 global N,AB
 N+=1
 if L and N>=L:AB=1;return 0
 if S[4]>=40:return 0
 ms=moves()
 if not ms:return -100000+y
 if y>=128 or(D<=0 and not ms[0][1]):return score()
 e=TT.get(S[6]);tm=e[3] if e and e[0]>=D else 0
 if e and e[0]>=D and(e[2]==0 or(e[2]==1 and e[1]>=Be)or(e[2]==2 and e[1]<=A)):return e[1]
 def o(mv):
  if mv==tm:return 10**9
  if mv[1]:
   v=0
   for x in bits(mv[1]):v+=175 if S[2]>>x&1 else 100
   return 10**6+v
  if mv[2]:return 10**5
  return 0
 ms.sort(key=o,reverse=True);a0=A;best=-100001;bm=ms[0]
 for i,mv in enumerate(ms):
  st=apply(mv)
  if i==0:v=-search(D-1,-Be,-A,y+1)
  else:
   if D>=3 and i>=3 and not mv[1] and not mv[2]:v=-search(D-2,-A-1,-A,y+1)
   else:v=-search(D-1,-A-1,-A,y+1)
   if A<v<Be:v=-search(D-1,-Be,-A,y+1)
  S[:]=st
  if AB:return 0
  if v>best:best=v;bm=mv
  if v>A:A=v
  if A>=Be:break
 TT[S[6]]=(D,best,2 if best<=a0 else 1 if best>=Be else 0,bm)
 return best
def choose(bd,wt,kg,t,q,gp,NB):
 global N,L,AB,TT,S
 N=0;TT={}
 h=Z[129+q]
 for bb,o in((bd,0),(wt,2)):
  for x in bits(bb):h^=Z[(o+(kg>>x&1))*32+x]
 S=[bd,wt,kg,t,q,gp,h^Z[128] if t else h]
 ms=moves()
 if not ms:return None
 if len(ms)==1:return ms[0]
 bm=ms[0];o=list(ms)
 for d in range(1,65):
  L=0 if d==1 else NB;AB=0;A=-100001
  for mv in o:
   st=apply(mv);v=-search(d-1,-100001,-A,1);S[:]=st
   if AB:break
   if v>A:A=v;bm=mv
  if AB:break
  o.remove(bm);o.insert(0,bm)
  if A>=100000-128:break
 return bm
V=os.getenv("MAKEFUN_ENV_URL")
def post(p,y):
 return J.load(U.urlopen(V+p,J.dumps(y).encode()))
while 1:
 a=post("/game",{})
 if a["status"]=="done":break
 while a["status"]=="your_move":
  p=a["position"].split();B=W=K=0
  for i,c in enumerate(p[0]):
   if c!='.':
    if c in'bB':B|=1<<i
    else:W|=1<<i
    if c in'BW':K|=1<<i
  m=choose(B,W,K,0 if p[1]=='b' else 1,int(p[2]),a["plies"],13000)
  if m is None:post("/resign",{"game":a["game"]});break
  a=post("/move",{"game":a["game"],"move":''.join(NM[s] for s in m[0])})

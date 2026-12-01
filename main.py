# Tiny Checkers
import json,os,urllib.request as R
U=os.environ["MAKEFUN_ENV_URL"]
NB=[]
for s in range(32):
 r,p=divmod(s,4);f=2*p+(r&1);t=[]
 for df,dr in((-1,1),(1,1),(-1,-1),(1,-1)):
  f2,r2=f+df,r+dr
  t.append(4*r2+f2//2 if 0<=f2<8 and 0<=r2<8 else-1)
 NB.append(tuple(t))
DR={1:(0,1),2:(0,1,2,3),3:(2,3),4:(0,1,2,3)}
def J(bd,s,pc,pa,ca,cv,out):
 blk=pc<3;hit=0
 for d in DR[pc]:
  m=NB[s][d]
  if m<0:continue
  t=NB[m][d]
  if t<0:continue
  mp=bd[m]
  if mp and(mp<3)!=blk and not bd[t]:
   bd[s]=0;bd[m]=0;bd[t]=pc;hit=1;nv=cv+abs(MV[mp])
   if(pc==1 and t>27)or(pc==3 and t<4)or not J(bd,t,pc,pa+[t],ca+[m],nv,out):out.append((pa+[t],ca+[m],nv))
   bd[s]=pc;bd[m]=mp;bd[t]=0
 return hit
def M(bd,side):
 caps=[]
 for s in PL[side]:J(bd,s,bd[s],[s],[],0,caps)
 if caps:return caps
 out=[]
 for s in PL[side]:
  pc=bd[s]
  for d in DR[pc]:
   t=NB[s][d]
   if t>=0 and not bd[t]:out.append(([s,t],[],0))
 return out
def D(bd,mv):
 global EV,MT,NP
 pa,ca,cv=mv;pc=bd[pa[0]];sv=(pc,[(m,bd[m])for m in ca],EV,MT,NP)
 o=pc//3;PL[o].remove(pa[0]);PL[o].append(pa[-1])
 EV-=W[pa[0]][pc];bd[pa[0]]=0
 for m,v in sv[1]:EV-=W[m][v];MT-=MV[v];NP-=1;bd[m]=0;PL[v//3].remove(m)
 e=pa[-1];npc=2 if pc==1 and e>27 else 4 if pc==3 and e<4 else pc
 if npc!=pc:MT+=MV[npc]-MV[pc]
 EV+=W[e][npc];bd[e]=npc
 return sv
def X(bd,mv,sv):
 global EV,MT,NP
 pa,ca,cv=mv;pc,caps,EV,MT,NP=sv;bd[pa[-1]]=0;bd[pa[0]]=pc
 o=pc//3;PL[o].remove(pa[-1]);PL[o].append(pa[0])
 for m,v in caps:bd[m]=v;PL[v//3].append(m)
PM=[];PK=[]
for s in range(32):
 r,p=divmod(s,4);f=2*p if r%2==0 else 2*p+1
 PM.append((0,0,2,4,7,11,16,0)[r]+(3 if 1<r<6 and 1<f<6 else 0)-(1 if f%7==0 else 0)+((0,0,8,0,4,0,8,0)[f]if r==0 else 0))
 PK.append(3*(min(f,7-f)+min(r,7-r))-6)
MV=(0,100,130,-100,-130)
W=[(0,100+PM[s],130+PK[s],-(100+PM[31-s]),-(130+PK[31-s]))for s in range(32)]
EV=MT=NP=0;PL=[[],[]]
TT={};nd=0;BUD=7000;K={}
def S(bd,side,dep,al,be,ncp,ply):
 global nd;nd+=1
 if nd>BUD:raise StopIteration
 if ncp>=40:return 0
 ms=M(bd,side)
 if not ms:return-100000+ply
 if dep<=0 and not ms[0][1]:return(EV+int(MT*(24-NP)/96))*(1 if side==0 else-1)
 key=(bytes(bd),side,ncp//8);ent=TT.get(key);bm=None
 if ent:
  ed,vv,fl,bm=ent
  if ed>=dep:
   if fl==0:return vv
   if fl==1:al=max(al,vv)
   else:be=min(be,vv)
   if al>=be:return vv
 sg=1 if side==0 else-1
 ms.sort(key=lambda mv:(mv==bm)*1e7+(mv[0]in K.get(ply,()))*1e6+16*mv[2]+(W[mv[0][-1]][q:=bd[mv[0][0]]]-W[mv[0][0]][q])*sg,reverse=True)
 best=-10**9;bmv=ms[0];a0=al
 for mv in ms:
  sv=D(bd,mv);v=-S(bd,1-side,dep-1,-be,-al,0 if mv[1]else ncp+1,ply+1);X(bd,mv,sv)
  if v>best:best=v;bmv=mv
  if v>al:al=v
  if al>=be:
   if not mv[1]:
    kl=K.setdefault(ply,[]);kl.insert(0,mv[0])if mv[0]not in kl else 0;del kl[2:]
   break
 if ply==0 or len(TT)<500000:TT[key]=(dep,best,2 if best<=a0 else 1 if best>=be else 0,bmv)
 return best
def P(bd,side,ncp,budget):
 global nd,BUD,EV,MT,NP,PL
 EV=0;MT=0;NP=0;PL=[[],[]]
 for s in range(32):
  pc=bd[s]
  if pc:EV+=W[s][pc];MT+=MV[pc];NP+=1;PL[pc//3].append(s)
 ms=M(bd,side)
 if len(ms)==1:return ms[0]
 BUD=budget;best=ms[0];dep=1
 while dep<=40:
  nd=0
  try:S(bd,side,dep,-10**9,10**9,ncp,0)
  except StopIteration:break
  ent=TT.get((bytes(bd),side,ncp//8))
  if ent and ent[3]:best=ent[3]
  dep+=1
  if dep>8 and nd>BUD//2:break
 return best
def N(s):
 r,p=divmod(s,4);f=2*p if r%2==0 else 2*p+1
 return"abcdefgh"[f]+str(r+1)
def Q(path,body):
 q=R.Request(U+path,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 with R.urlopen(q)as res:return json.loads(res.read())
pl=0
while True:
 g=Q("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  pos,sd,ncp=g["position"].split();bd=[".bBwW".index(c)for c in pos]
  bg=21000 if pl<200 else 17000 if pl<500 else 13000 if pl<900 else 12000
  if pos.count(".")>23:bg=bg*5//4
  mv=P(bd,0 if sd=="b"else 1,int(ncp),bg)
  pl+=1;txt="".join(N(s)for s in mv[0])
  if txt not in g["legal_moves"]:txt=g["legal_moves"][0]
  g=Q("/move",{"game":g["game"],"move":txt})

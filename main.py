import json,os
z=len;R=range;U=sum;I='insufficient_data';N='no_change';SR='sustained_rise';SP='spike_recovery'
m=lambda x:sorted(x)[(z(x)-1)//2] if x else 0
q=lambda x,p:sorted(x)[min(z(x)-1,int(p*z(x)))]
def c(T,V):
 n=z(V);s=sorted(V);r=[s[i+1]/s[i] if s[i]>0 else 0 for i in R(n-1)];bi=r.index(max(r))
 h=(s[bi]+s[bi+1])/2 if max(r)>3.2 and bi>=2 and n-1-bi>=5 else m(V)*.3;A=[p for p in zip(T,V) if p[1]>h]
 if z(A)<15 or A[-1][0]-A[0][0]<14:return I,None
 A=A[::z(A)//4000+1];t=[p[0] for p in A];v=[p[1] for p in A];u=z(A);S=[m(v[max(0,i-2):i+3]) for i in R(u)];w=(t[-1]-t[0])/48;G=[[] for _ in R(48)]
 for i in R(u):G[min(47,int((t[i]-t[0])/w))].append(S[i])
 Y=[m(G[k]) for k in R(48) if G[k]];X=[t[0]+(k+.5)*w for k in R(48) if G[k]];M=z(Y)
 d=next((i for i in R(7,M-3) if X[i]-t[0]>=15 and m(Y[i:i+6])>m(Y[:i])*1.14 and q(Y[i:i+6],.2)>q(Y[:i],.2)*1.1 and m(Y[i+3:i+9])>m(Y[:i])*1.12 and(z(Y[i+6:i+14])<3 or(m(Y[i+6:i+14])>m(Y[:i])*1.08 and q(Y[i+6:i+14],.2)>q(Y[:i],.2)*1.06))),-1)
 bp=m(Y[:d]) if d>=0 else 0;bh=q(Y[:d],.85) if d>=0 else 0
 def C(b,bh):
  th=max(b*1.15,bh*1.04);i=u-1
  while i>=0 and v[i]>th:i-=1
  if 2<=u-1-i<=6 and i>=5 and t[-1]-(t[i]+t[i+1])/2<9.5:
   tl=m(v[i+1:]);E=[Y[k] for k in R(M) if X[k]<t[i+1]-w/2]
   return not(E and max(E)>tl*.92 or v[-1]<b+.55*(v[i+1]-b))
  return 0
 E1=0
 if d<0:
  b=m(Y);bh=q(Y,.75);th=max(b*1.2,bh*1.06);i=5
  while i<M:
   if Y[i]>th and X[i]-t[0]>=14 and m(Y[:i])<b*1.08:
    j=next((k for k in R(i,M) if Y[k]<=b*1.1),M);g=Y[i:j]
    if z(g)>=2 and m(g)>b*1.15 and sorted(g)[-2]>b*1.24 and j<M and m(Y[j:j+4])<b*1.12 and U(y>b*1.27 for y in Y[:i])<2:E1=1;d=i;bp=b;break
    i=j
   else:i+=1
 if d<0:return(I,None) if C(m(Y),q(Y,.75)) else(N,None)
 P=Y[d:]
 if U(x>=X[d]-w/2 for x in t)<7 or t[-1]-(X[d]-w/2)<14:return(I,None) if C(bp,bh) else(N,None)
 b=q(Y[:d],.3);pk=q(P,.88);en=q(P[-6:],.45);Rr=(en-b)/(pk-b) if pk>b else 0
 if(E1 or Rr<.45):L=SP
 else:
  L2=z(P);e5=m(P[-5:]);m5=m(P[L2//2:L2//2+5]);th=max(2,L2//3);rs=e5>m5*1.05 and(m(P[-th:])-m(P[:th]))/((pk-b)or 1e-9)>.41 if L2>=10 else m(P[-4:])>m(P[1:4])*1.08
  L=SR if rs else'step_stable'
 if L==SP and d>0 and X[d]-X[d-1]>3*w and P[0]>=max(P[:4])*.98 and m(P[2:5])<P[0]*.9:return N,None
 lv=pk if L==SP else q(P[:8],.65);wh=b+.25*(lv-b) if L==SR else bp+.3*(lv-bp);j=d
 while j>0 and Y[j-1]>wh:j-=1
 for k in R(max(1,j),min(M,d+3)):
  if X[k]-X[k-1]>3*w:return L,(max(x for x in t if x<X[k]-w/2)+min(x for x in t if x>=X[k]-w/2))/2
 pr=[S[i] for i in R(u) if t[i]<X[j]-w/2][-30:]
 def H(lo,te,lh,bl,cm,tie,pw=1):
  W=[i for i in R(u) if lo<=t[i]<=te];W=W[::max(1,z(W)//600)];cd=[t[i] for i in W if t[i]<=cm and t[i]>=t[0]+8][::max(1,z(W)//70)]or[X[j]];cp=(.2*bl)**2;bs=1e18;bo=X[j]
  for o in cd:
   nm=U((t[i]-o)**pw*(min(S[i],lh)-bl) for i in W if t[i]>o);dn=U((t[i]-o)**(2*pw) for i in W if t[i]>o);sl=max(0,nm/dn)if dn>0 else 0
   e=U(min((S[i]-min(bl+sl*(t[i]-o)**pw if t[i]>o else bl,lh))**2,cp)for i in W)
   if e<bs*(1.002 if tie else 1):bs=e;bo=o
  return bo
 if L==SR:
  q1=q(Y[:d],.2);q9=q(Y[:d+6],.9)
  if q(Y[:d],.9)>q1*1.18:
   for k in R(max(0,j-4),min(M-1,d+3)):
    if Y[k]<(q1+q9)/2 and Y[k+1]<(q1+q9)/2 and Y[k]>q1*1.03 and Y[k+1]>q1*1.02 and(k+2>=M or Y[k+2]>q1*1.02):return L,max(X[k]-w,t[0]+8)
   for k in R(max(0,j-2),M-1):
    if Y[k]>q9*1.03 and Y[k+1]>q9:return L,X[k]-w/2
  bl=q(pr,.4) if z(pr)>=5 else b;lh=bl+.5*(lv-bl);lo=X[j]-8*w
  te=next((X[k] for k in R(M)if X[k]>=X[j]-w and Y[k]>=lh),t[-1]);tc=next((X[k] for k in R(M)if X[k]>=lo and Y[k]>bl+.3*(lv-bl)),te)
  return L,H(lo,te,lh,bl,tc,0,1.25)
 bl=q(pr,.8) if z(pr)>=5 else b
 te=next((t[i] for i in R(u)if t[i]>=X[j]-w and S[i]>=bl+.7*(lv-bl)),t[-1])
 return L,H(X[j]-(.4*w if L=='step_stable' else 2*w),te,lv,bl,X[d]+3*w,1)
E=os.getenv;D,O=E('MAKEFUN_INPUT_DIR','.'),E('MAKEFUN_OUTPUT_DIR','.');f=os.listdir(D)[0];T,V=json.load(open(D+'/'+f)).values();L,o=c(T,V);json.dump({'label':L,'onset_time':o},open(O+'/'+f[:-3]+'.out','w'))
_acc8r3=3

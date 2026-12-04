import json,os;z=len;m=lambda x:sorted(x)[(z(x)-1)//2]
E=os.getenv;D,O=E('MAKEFUN_INPUT_DIR','.'),E('MAKEFUN_OUTPUT_DIR','.');f=os.listdir(D)[0];T,V=json.load(open(D+'/'+f)).values();h=m(V)*.3;A=[p for p in zip(T,V)if p[1]>h];L='insufficient_data';o=None;u=z(A);g=A[-1][0]
if u>14 and g-A[0][0]>=14:
 w=(g-A[0][0])/24;c=u//24+1;Y=[m([p[1]for p in A[i:i+c]])for i in range(0,u,c)];b=m(Y[:7]);L='no_change'
 for _ in range(4):di=0
  for i in range(5,z(Y)-1):
   if Y[i]>b*1.14 and Y[i+1]>b:di=i;break
  b=max(b,m(Y[:di+8]))
 if di:j=di
  while j>0 and Y[j-1]>b*1.12:j-=1
  x=A[j*c][0];on=x-min((Y[j]-b)/d,.8)*w if(d:=Y[j]-Y[j-1])>0 else x
  pb=Y[j:];en=m(pb[-4:]);L='spike_recovery'if en-b<.48*(max(pb)-b)else'sustained_rise'if en>pb[z(pb)//2]*1.06 else'step_stable';o=on
json.dump({'label':L,'onset_time':o},open(O+'/'+f[:-3]+'.out','w'))

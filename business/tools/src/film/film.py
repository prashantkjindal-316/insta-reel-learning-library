import sys,os,time
sys.argv=[sys.argv[0]]+sys.argv[1:]
import phone
from phone import *
m=sys.argv[1];phone.MODE=m;W=(1440,810) if m=='wide' else (720,1200)
s,D=phone.build(16,*W);os.makedirs('f/'+m,exist_ok=True)
todo=[('s%02d'%i,i) for i in range(8)]+[('l%02d'%i,i/35) for i in range(36)]
if len(sys.argv)>2:todo=[t for t in todo if t[0] in sys.argv[2:]]
pose(D,0)
for n,v in todo:
    p=os.path.abspath('f/%s/%s.png'%(m,n))
    if os.path.exists(p):continue
    if n[0]=='s':pose(D,0);shake(D,v)
    else:pose(D,v)
    t=time.time();shoot(p);print(n,round(time.time()-t,1),flush=True)

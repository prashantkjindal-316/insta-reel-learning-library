import sys,os,time,json
import trunk
from trunk import *
m=sys.argv[1];W=(1440,810) if m=='wide' else (800,1333);N=40
s,D=build(m,14,*W);os.makedirs('fk/'+m,exist_ok=True)
from bpy_extras.object_utils import world_to_camera_view as V
J={'plate':[],'spots':{}}
for i in range(N):pose(D,i/(N-1));J['plate'].append(proj(D,s))
bpy.context.view_layer.update()
for k,o in D['things'].items():
    P=[o.matrix_world@Vector(p) for p in dict(ghar=[(0,0,0),(0,0,1.1)],bachpan=[(0,-.2,.05),(0,.35,.8)],radio=[(0,-.2,0),(0,0,.66)],kaam=[(0,-.2,0),(0,0,.9)],school=[(0,-.4,.05),(0,.1,.5)],shaadi=[(0,-.2,0),(0,0,.42)],hum=[(0,-.2,0),(0,.1,.35)],seekh=[(0,-.25,0),(0,.25,.1)])[k]];J['spots'][k]=[[round(c.x,4),round(1-c.y,4)] for c in (V(s,D['cam'],p) for p in P)]
json.dump(J,open('fk/%s.json'%m,'w'))
if len(sys.argv)>2:sys.exit()
for i in [0,N-1]+[x for x in range(1,N-1) if x%2]+[x for x in range(2,N-1) if x%2==0]:
    p=os.path.abspath('fk/%s/o%02d.png'%(m,i))
    if os.path.exists(p):continue
    pose(D,i/(N-1));t=time.time();shoot(p);print(i,round(time.time()-t,1),flush=True)

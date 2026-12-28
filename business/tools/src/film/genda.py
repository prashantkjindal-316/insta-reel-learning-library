# a marigold with crinkled petals. Eight of them are built once and shared, so a hundred cost nothing
import math,random,bpy
from lib import mesh,setmat,nodes,mat
_B={}
def _build(seed):
    R=random.Random(seed);v=[];f=[];NU,NV=6,6;K=10
    for k in range(K):
        q=k/(K-1);n=round(21-11*q);th=math.radians(-6+86*q**.9)
        for i in range(n):
            a=(i+.5*(k%2)+R.uniform(-.22,.22))/n*2*math.pi;t=th+R.uniform(-.13,.13);Lk=(1.0-.46*q)*R.uniform(.88,1.1);w=(.235-.07*q)*R.uniform(.9,1.15);ph=R.uniform(0,6.3);cu=R.uniform(.25,.75)*(1-1.7*q);b=.05+.10*(1-q);z=.02+.30*q;x=b;n0=len(v);tw=R.uniform(-.25,.25)
            for j in range(NU+1):
                u=j/NU;an=t+cu*(.5-u)*1.5*(1 if q<.6 else 1.2);x+=math.cos(an)*Lk/NU if j else 0;z+=math.sin(an)*Lk/NU if j else 0
                ww=w*(.30+.95*math.sin(math.pi*min(1,.12+.62*u))**.8)*(1 if j<NU else .82)
                for m in range(NV+1):
                    s=m/NV*2-1;y=s*ww;ruf=(math.sin(s*5.5+ph)*.050+math.sin(s*11+ph*2)*.022)*u**1.5;cup=.16*s*s*ww/.23*(.35+u*.5);xx=x-(abs(s)**2.2)*.09*u+ruf*.6;zz=z+cup+ruf+tw*y*u;yy=y
                    v.append((math.cos(a)*xx-math.sin(a)*yy,math.sin(a)*xx+math.cos(a)*yy,zz))
            for j in range(NU):
                for m in range(NV):p=n0+j*(NV+1)+m;f.append((p,p+1,p+NV+2,p+NV+1))
    np_,fp=len(v),len(f);seg=20;prof=[(0,-.30),(.055,-.29),(.075,-.20),(.15,-.13),(.215,-.02),(.235,.07),(.20,.12)]
    for r_,z_ in prof:
        for i in range(seg):a=i/seg*2*math.pi;q=r_*(1+.06*math.cos(a*10));v.append((math.cos(a)*q,math.sin(a)*q,z_))
    for j in range(len(prof)-1):
        for i in range(seg):p=np_+j*seg+i;q=np_+j*seg+(i+1)%seg;f.append((p,q,q+seg,p+seg))
    o=mesh('genda%d'%seed,v,f);d=o.data;c=d.attributes.new('deep','FLOAT','POINT');c.data.foreach_set('value',[(i%((NU+1)*(NV+1)))//(NV+1)/NU if i<np_ else .5 for i in range(len(v))]);bpy.data.objects.remove(o);d['fp']=fp;return d
def petal(name,edge,deep):
    m=mat(name,rough=.62,sss=.0);n,l,b=nodes(m);a=n.new('ShaderNodeAttribute');a.attribute_name='deep';r=n.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].color=(*deep,1);e[0].position=.05;e[1].color=(*edge,1);e[1].position=.95;l.new(a.outputs['Fac'],r.inputs[0]);l.new(r.outputs[0],b.inputs['Base Color'])
    t=n.new('ShaderNodeBsdfTranslucent');l.new(r.outputs[0],t.inputs[0]);x=n.new('ShaderNodeMixShader');x.inputs[0].default_value=.42;o=[q for q in n if q.type=='OUTPUT_MATERIAL'][0];l.new(b.outputs[0],x.inputs[1]);l.new(t.outputs[0],x.inputs[2]);l.new(x.outputs[0],o.inputs[0]);return m
_M={}
def marigold(par,loc,r,m,R):
    # m is one of two paints. The flower picks the matching pair of petal colours
    k=R.randrange(8);key=(k,m.name)
    if key not in _B:
        d=_build(k);c=m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value[1]
        if m.name not in _M:_M[m.name]=petal(m.name+'_p',(1.,.37,.012),(.62,.075,.002)) if c<.35 else petal(m.name+'_p',(1.,.66,.03),(.85,.27,.004))
        d.materials.append(_M[m.name]);_M.setdefault('stem',mat('genda_stem',color=(.16,.27,.05),rough=.6));d.materials.append(_M['stem'])
        for q in d.polygons[d['fp']:]:q.material_index=1
        _B[key]=d
    o=bpy.data.objects.new('genda',_B[key]);bpy.context.collection.objects.link(o);o.parent=par;o.location=loc;o.scale=(r,r,r*.95);o.rotation_euler=(R.uniform(-.5,1.5),R.uniform(-.5,.5),R.uniform(-3,3));return o

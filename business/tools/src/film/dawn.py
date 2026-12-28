# First Chai: the paper opens on a green ledge while the sun comes up.
# python dawn.py <wide|tall> <samples> <width> <first> <last> <step>   30 frames, 0 to 29
import sys,os
SH=sys.argv[1];SA=int(sys.argv[2]);WD=int(sys.argv[3]);A0,A1,AS=map(int,sys.argv[4:7]);OUT=sys.argv[7] if len(sys.argv)>7 else 'fd'
from trunk import *
import numpy as np
WI=SH=='wide';N=30;s=reset(SA,WD,round(WD*(9/16 if WI else 5/3)/2)*2);M=mats()
s.world.use_nodes=True;bg=s.world.node_tree.nodes['Background']
# the ledge: old green boards with worn paint
gr=worn('ledge',(.045,.20,.135),rust=(.20,.12,.06),amt=.55,rough=.42,scale=1.6)
for i in range(18):box(11,.40,.09,gr,None,(0,-3.0+i*.408,-.09),r=.012)
g=E()
PW,PH=1.5,1.96
def tex(path):
    m=mat('news',rough=.92,sss=.0);n,l,b=nodes(m);t=n.new('ShaderNodeTexImage');t.image=bpy.data.images.load(os.path.abspath(path));bk=n.new('ShaderNodeNewGeometry');mx=n.new('ShaderNodeMix');mx.data_type='RGBA'
    # the back of the sheet reads the right way up while it is folded over
    uv=n.new('ShaderNodeTexCoord');mp=n.new('ShaderNodeMapping');mp.inputs['Location'].default_value=(0,1,0);mp.inputs['Scale'].default_value=(1,-1,1);l.new(uv.outputs['UV'],mp.inputs[0]);w=n.new('ShaderNodeTexImage');w.image=bpy.data.images.load(os.path.abspath('g_paper2.png'));l.new(mp.outputs[0],w.inputs[0])
    l.new(bk.outputs['Backfacing'],mx.inputs[0]);l.new(t.outputs[0],mx.inputs[6]);l.new(w.outputs[0],mx.inputs[7]);l.new(mx.outputs[2],b.inputs['Base Color'])
    x=n.new('ShaderNodeTexNoise');x.inputs['Scale'].default_value=5;x.inputs['Detail'].default_value=5;l.new(uv.outputs['UV'],x.inputs[0]);bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.35;bp.inputs['Distance'].default_value=.03;l.new(x.outputs[0],bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal'])
    tr=n.new('ShaderNodeBsdfTranslucent');tr.inputs[0].default_value=(.75,.66,.5,1);ad=n.new('ShaderNodeMixShader');ad.inputs[0].default_value=.14;o=[q for q in n if q.type=='OUTPUT_MATERIAL'][0];l.new(b.outputs[0],ad.inputs[1]);l.new(tr.outputs[0],ad.inputs[2]);l.new(ad.outputs[0],o.inputs[0]);return m
NX,NY=30,80;vv=[];ff=[]
for j in range(NY+1):
    for i in range(NX+1):vv.append(((i/NX-.5)*PW,(j/NY-.5)*PH,0))
for j in range(NY):
    for i in range(NX):a=j*(NX+1)+i;ff.append((a,a+1,a+NX+2,a+NX+1))
paper=mesh('paper',vv,ff);uv=paper.data.uv_layers.new()
for lp in paper.data.loops:x,y,_=vv[lp.vertex_index];uv.data[lp.index].uv=(x/PW+.5,y/PH+.5)
setmat(paper,tex('g_paper.png'));pg=E(rot=(0,0,-.10),loc=(0,.02,.006));paper.parent=pg
def ease(u):u=min(1,max(0,u));return u*u*(3-2*u)
def bend(t):
    # the lower half lies on top of the upper half and swings open towards you
    P=np.zeros(((NY+1)*(NX+1),3));H=PH/2;ds=PH/NY;half=NY//2
    for i in range(NX+1):
        x=(i/NX-.5)*PW;lag=.10*(x/PW+.5);y=0.;z=.012;col=[(0.,.012)]
        for k in range(1,half+1):
            q=k/half;th=math.pi*(1-ease(t*1.42-.30*q*(1-t*.5)-lag));th=min(th,math.pi*.985);y-=math.cos(th)*ds;z+=math.sin(th)*ds;z=max(z,.004+.02*(th>1.6)) ;col.append((y,z))
        for j in range(NY+1):
            if j<=half:yy,zz=col[half-j]
            else:yy=(j-half)*ds;zz=.012*max(0,1-(j-half)/6)
            # a page never lies quite flat
            e=(abs(x)/PW*2)**4;zz+=.012*math.sin(x*4+1)*math.sin(j*.13)*.5+.02*e*abs(j/NY-.5)*2*(j>half or t>.95)+.010
            P[j*(NX+1)+i]=(x,yy,zz)
    paper.data.vertices.foreach_set('co',P.ravel());paper.data.update()
def clear(m):
    # light goes through the glass, so the chai inside is lit
    n,l=m.node_tree.nodes,m.node_tree.links;b=n['Principled BSDF'];o=[q for q in n if q.type=='OUTPUT_MATERIAL'][0];t=n.new('ShaderNodeBsdfTransparent');p=n.new('ShaderNodeLightPath');x=n.new('ShaderNodeMixShader');a=n.new('ShaderNodeMath');a.operation='MAXIMUM';l.new(p.outputs['Is Shadow Ray'],a.inputs[0]);l.new(p.outputs['Is Diffuse Ray'],a.inputs[1]);l.new(a.outputs[0],x.inputs[0]);l.new(b.outputs[0],x.inputs[1]);l.new(t.outputs[0],x.inputs[2]);l.new(x.outputs[0],o.inputs[0])
clear(M['glass'])
# a cutting glass of chai on a steel saucer
ch=E(loc=(1.05,.30,0) if WI else (.50,1.22,0),s=1.25);L([(0,.0),(.15,.0),(.24,.03),(.245,.036),(.15,.012),(0,.012)],M['steel'],ch)
gl=[];
for k in range(26):
    z=.015+k/25*.36;r=.088+.040*(k/25)**1.3;ring_=[]
    for a in range(96):
        an=a/96*2*math.pi;rr=r*(1+.030*(1 if .10<k/25<.62 else 0)*abs(math.cos(an*5)));ring_.append((rr*math.cos(an),rr*math.sin(an),z))
    gl.append(ring_)
inn=[[(x*.86,y*.86,max(.045,z)) for x,y,z in r] for r in gl][::-1];o=loft('glass',gl+inn,cap=True);setmat(o,M['glass']);o.parent=ch
tea=mat('tea',color=(.54,.235,.075),rough=.25,emit=(.5,.2,.05),es=.03);o=loft('tea',[[(x*.875,y*.875,z+.034) for x,y,z in r] for r in gl[2:21]]);setmat(o,tea);o.parent=ch;L([(0,.0),(.088,.0),(.095,.004),(.094,.008),(0,.004)],mat('foam',color=(.62,.36,.16),rough=.4),ch,(0,0,.338))
# two rusks, a pen, and marigold heads off the gate
ru=noise_rough(mat('rusk',color=(.52,.27,.09),rough=.9),.8,1.,14,10,.6,bump=.9,bscale=22);rp=E(loc=(1.10,-.42,0) if WI else (-.55,1.28,0),rot=(0,0,.5));box(.42,.17,.07,ru,rp,(0,0,0),r=.03);box(.42,.17,.07,ru,rp,(.05,.03,.07),(.05,.03,.35),r=.03)
pe=E(loc=(-1.02,-.35,.017) if WI else (.62,-1.12,.017),rot=(math.pi/2,0,.35));L([(0,-.30),(.0025,-.298),(.004,-.285),(.012,-.255),(.0125,.20),(0,.20)],mat('pen',color=(.75,.76,.74),coat=.6,rough=.25),pe,N=6);L([(0,.19),(.016,.19),(.0165,.20),(.0165,.32),(.012,.335),(0,.337)],mat('cap',color=(.01,.05,.42),coat=.8,rough=.2),pe,N=24);box(.007,.004,.12,mat('clip',color=(.01,.05,.42),coat=.8,rough=.2),pe,(0,.020,.20),r=.0015)
src=open('lane.py').read();a=src.index('def marigold');exec(src[a:src.index('def t1()')])
R=random.Random(5);mg=[mat('m1',color=(.85,.24,.012),rough=.75,sss=.15),mat('m2',color=(.90,.45,.015),rough=.75,sss=.15)]
for i,(x,y) in enumerate(((-1.25,.62),(-1.48,.40),(-1.12,.92),(1.75,.75)) if WI else ((-.72,-1.25),(-.55,-1.45),(.1,1.62),(-.72,1.75))):marigold(g,(x,y,.045),.075,mg[i%2],R)
# the window you can't see: iron bars with one curl, and leaves outside
bar=M['black'];wn=E(loc=(0,0,0))
sun=bpy.data.lights.new('sun','SUN');sun.angle=.012;so=bpy.data.objects.new('sun',sun);bpy.context.collection.objects.link(so)
for i in range(12):box(.05,.05,6,bar,wn,(-5.2+i*.62,-3.4,-1),r=.004)
for z in(.55,1.75,2.9):box(8,.05,.05,bar,wn,(-2,-3.4,z),r=.004)
for i in range(11):C([(-4.89+i*.62+.20*math.cos(a/10*math.pi*2),-3.4,1.15+.20*math.sin(a/10*math.pi*2)) for a in range(11)],.022,bar,wn)
lf=mat('leaf',color=(.02,.08,.02),rough=.7)
for i in range(70):
    x,z=R.uniform(-5.5,-2.6),R.uniform(1.4,3.6);a=R.uniform(0,6.3);l_=.20;c_,q_=math.cos(a),math.sin(a);o=mesh('lf',[(x,-3.9,z),(x+c_*l_-q_*.06,-3.9,z+q_*l_+c_*.06),(x+c_*l_*2.1,-3.85,z+q_*l_*2.1),(x+c_*l_+q_*.06,-3.9,z+q_*l_-c_*.06)],[(0,1,2,3)],False);setmat(o,lf)
sky=area((-2,-3,4),(0,0,0),4,60,(.45,.62,1.));lm=area((2.2,1.6,2.2),(.6,.2,0),1.2,10,(1,.70,.45))
if WI:c_=cam((-.56,-3.0,3.25),(-.48,-.06,.0),41,5.6,(0,-.1,.02))
else:c_=cam((0,-1.75,4.9),(.0,.50,.0),50,5.6,(0,0,.02))
for i in range(A0,A1+1,AS):
    p=os.path.abspath('%s/%s/d%02d.png'%(OUT,SH,i))
    if os.path.exists(p):continue
    t=i/(N-1);bend(t);k=ease(t);so.rotation_euler=(math.radians(80-32*k),0,math.radians(-66+30*k));sun.energy=.15+5.6*k**1.2;sun.color=(1,.40+.44*k,.13+.55*k);bg.inputs[0].default_value=(.10+.4*k,.18+.38*k,.46+.14*k,1);bg.inputs[1].default_value=.20+.28*k;sky.data.energy=34+40*k;s.view_settings.exposure=.25+.05*k
    os.makedirs(os.path.dirname(p),exist_ok=True);shoot(p);print('dawn',SH,i,flush=True)

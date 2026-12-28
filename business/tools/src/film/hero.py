# The covers of the four older tools. Same objects as on the wall, each in its own room.
# python hero.py <1|2|3|5> <wide|tall> <samples> <width>
import sys,os
K=int(sys.argv[1]);SH=sys.argv[2];SA=sys.argv[3];WD=int(sys.argv[4]);sys.argv=['lane.py',str(K),SA,str(WD),'lit','thing']
src=open('lane.py').read();exec(compile(src[:src.index('\nmark(wall,mkwall)')],'lane.py','exec'))
from genda import marigold
s.render.film_transparent=False;s.render.resolution_y=round(WD*(9/16 if SH=='wide' else 1.72)/2)*2;s.view_settings.exposure=.1
bg.inputs[1].default_value=.05
globals()['t%d'%K]();W3=SH=='wide';o=(cx,.1,NZ)
def P_(x,y,z):return(cx+x,y,NZ+z)
def spot(loc,look,e,size,col,soft=.05,blend=.5):
    d=bpy.data.lights.new('s','SPOT');d.energy=e;d.color=col;d.spot_size=size;d.spot_blend=blend;d.shadow_soft_size=soft;q=bpy.data.objects.new('s',d);bpy.context.collection.objects.link(q);q.location=P_(*loc);q.rotation_euler=(Vector(P_(*look))-Vector(P_(*loc))).to_track_quat('-Z','Y').to_euler();return q
def room(wallm,floorm,back=1.6):
    a=mesh('fl',[P_(-9,-6,0),P_(9,-6,0),P_(9,back,0),P_(-9,back,0)],[(0,1,2,3)],False);setmat(a,floorm)
    b=mesh('wl',[P_(-9,back,-.1),P_(9,back,-.1),P_(9,back,9),P_(-9,back,9)],[(0,1,2,3)],False);setmat(b,wallm)
def bokeh(n,cols,y=(4,7),z=(.2,4),seed=4,r=.028):
    R=random.Random(seed);ms=[mat('bk%d'%i,color=c,emit=c,es=e) for i,(c,e) in enumerate(cols)]
    for i in range(n):
        q=lathe('b',[(0,-r),(r*.7,-r*.7),(r,0),(r*.7,r*.7),(0,r)],10);q.location=P_(R.uniform(-5,5),R.uniform(*y),R.uniform(*z));setmat(q,R.choice(ms))
if K==1:
    room(plaster('rani',(.34,.012,.10),(.46,.022,.14),(.58,.05,.20),(.40,.10,.12),.0),noise_rough(mat('silk',color=(.42,.018,.11)),.3,.5,5,8,.6),2.2)
    s.view_settings.exposure=.22;spot((-2.2,-2.4,2.6),(0,.1,.45),430,.75,(1,.72,.46),.12);spot((-.6,-1.6,3.0),(-1.0,2.0,1.4),520,1.5,(1,.66,.40),.3,.9);area(P_(-2.6,-2.6,1.6),P_(-1,1,.3),2.2,46,(1,.55,.55));area(P_(2.4,-1.2,1.4),P_(0,.1,.5),1.4,26,(1,.35,.55));area(P_(-.5,2.0,2.2),P_(0,.1,.6),.8,22,(1,.6,.25))
    R=random.Random(9);o1=mat('h1',color=(.85,.24,.012),rough=.75,sss=.15);o2=mat('h2',color=(.90,.45,.015),rough=.75,sss=.15);g=E(loc=P_(0,0,0))
    for i in range(46):
        a=R.uniform(-2.8,1.6);marigold(g,(a,R.uniform(-.5,1.4)-(.3 if abs(a)<.7 else 0),.035),.06,(o1,o2)[i%2],R)
    # strings of flowers hanging far behind
    for j in range(9):
        x=-3.2+j*.8+R.uniform(-.1,.1)
        for i in range(R.randint(8,13)):marigold(g,(x+R.uniform(-.01,.01),1.9,2.55-i*.115),.08,(o1,o2)[(i//3)%2],R)
    C_=((-.62,-3.6,.86),(-.62,.1,.56)) if W3 else ((.0,-3.9,1.05),(.06,.1,.93));cam(P_(*C_[0]),P_(*C_[1]),58 if W3 else 52,3.2,P_(0,-.05,.5))
if K==2:
    room(plaster('neela',(.02,.06,.24),(.03,.09,.34),(.06,.15,.46),(.4,.4,.4),.0),noise_rough(mat('desk',color=(.045,.10,.30),coat=.3),.35,.6,5,8,.5),1.9)
    # daylight through a barred window
    sun=bpy.data.lights.new('sun','SUN');sun.energy=5.2;sun.color=(1,.90,.74);sun.angle=.010;q=bpy.data.objects.new('sun',sun);bpy.context.collection.objects.link(q);q.rotation_euler=(math.radians(50),0,math.radians(-48))
    for i in range(9):box(.05,.05,7,M['black'],None,P_(-4.6+i*.62,-3.2,-.5),r=.004)
    box(9,.06,.09,M['black'],None,P_(-2.4,-3.2,2.1),r=.004);box(5,.05,6,M['black'],None,P_(3.6,-3.25,1.2),r=.004)
    area(P_(1.5,-3,3),P_(0,0,.3),3,46,(.6,.75,1.))
    pp=E(loc=P_(-1.02,-.18,.004),rot=(0,0,.32));pic('g_pp',.40,.40*480/760,pp,(0,0,0),(0,0,0),.4,bend=.006);r=E(loc=P_(-1.5,.22,0),rot=(0,0,-.22));box(1.0,.09,.008,M['steel'],r,(0,0,0),r=.002)
    for i in range(31):box(.003,.03 if i%5 else .045,.001,M['black'],r,(-.47+i*.031,-.025,.0085),r=.0002)
    C_=((-.66,-3.3,1.55),(-.62,.0,.36)) if W3 else ((-.1,-4.0,1.7),(-.06,.0,.86));cam(P_(*C_[0]),P_(*C_[1]),56 if W3 else 50,4,P_(0,.05,.45))
if K==3:
    room(plaster('sarson',(.50,.24,.012),(.62,.32,.02),(.74,.42,.05),(.5,.3,.1),.0),noise_rough(mat('tb',color=(.40,.17,.02)),.3,.55,5,8,.5),1.15)
    spot((-1.7,-3.4,1.5),(.35,.5,.62),620,.42,(1,.86,.66),.012,.12);area(P_(2.6,-1.8,1.6),P_(0,.1,.5),1.2,16,(1,.42,.2));area(P_(-3,-1,2.6),P_(-1,1,.6),2.4,34,(1,.72,.4))
    C_=((-.70,-3.5,.80),(-.66,.1,.62)) if W3 else ((.0,-3.9,.95),(0.06,.1,1.05));cam(P_(*C_[0]),P_(*C_[1]),56 if W3 else 50,3.6,P_(0,.05,.6))
if K==5:
    sk=bpy.data.materials.new('sky');sk.use_nodes=True;n=sk.node_tree.nodes;l=sk.node_tree.links;n.clear();tc=n.new('ShaderNodeNewGeometry');sp=n.new('ShaderNodeSeparateXYZ');l.new(tc.outputs['Position'],sp.inputs[0]);mr=n.new('ShaderNodeMapRange');mr.inputs[1].default_value=NZ-.2;mr.inputs[2].default_value=NZ+5;l.new(sp.outputs[2],mr.inputs[0]);cr=n.new('ShaderNodeValToRGB');e=cr.color_ramp.elements;e[0].color=(1.,.36,.07,1);e[1].color=(.05,.05,.20,1)
    for p,c in((.22,(.95,.20,.06,1)),(.5,(.42,.08,.12,1))):q=e.new(p);q.color=c
    em=n.new('ShaderNodeEmission');em.inputs[1].default_value=1.15;ou=n.new('ShaderNodeOutputMaterial');l.new(mr.outputs[0],cr.inputs[0]);l.new(cr.outputs[0],em.inputs[0]);l.new(em.outputs[0],ou.inputs[0])
    b=mesh('sky',[P_(-14,12,-3),P_(14,12,-3),P_(14,12,9),P_(-14,12,9)],[(0,1,2,3)],False);setmat(b,sk)
    a=mesh('pl',[P_(-9,-6,0),P_(9,-6,0),P_(9,1.5,0),P_(-9,1.5,0)],[(0,1,2,3)],False);setmat(a,noise_rough(mat('plat',color=(.15,.10,.08)),.28,.75,3.2,12,.7,bump=.4,bscale=20));ye=worn('yl',(.80,.50,.02),amt=.4);box(18,.16,.006,ye,None,P_(0,1.2,0),r=.001)
    # a train waiting on the far side
    tb=worn('tb2',(.02,.10,.26),amt=.2);cr_=worn('tc',(.62,.52,.36),amt=.2);wn=mat('win',color=(1,.62,.25),emit=(1,.55,.18),es=1.5)
    box(16,1.2,.62,tb,None,P_(-1,3.4,-.35),r=.04);box(16,1.2,.50,cr_,None,P_(-1,3.4,.27),r=.04);box(16,1.24,.20,tb,None,P_(-1,3.4,.77),r=.06)
    for i in range(30):
        x=-8+i*.52;box(.34,.05,.27,wn,None,P_(x,2.79,.38),r=.03);box(.38,.03,.02,M['steel'],None,P_(x,2.765,.36),r=.004)
        for j in range(4):box(.36,.012,.010,M['black'],None,P_(x,2.755,.44+j*.05),r=.002)
    for i in range(6):box(.46,.05,1.05,tb,None,P_(-7.4+i*3.12,2.77,-.3),r=.03)
    # platform lamps, out of focus
    for i,x in enumerate((-4.2,-1.9,2.1,4.4)):
        box(.05,.05,2.5,M['black'],None,P_(x,5.4,0),r=.01);q=lathe('b',[(0,-.09),(.07,-.06),(.09,0),(.07,.06),(0,.09)],14);q.location=P_(x,5.35,2.5);setmat(q,mat('lm%d'%i,color=(1,.7,.4),emit=(1,.62,.28),es=30.))
    sd=bpy.data.lights.new('sun','SUN');sd.energy=2.6;sd.color=(1,.50,.22);sd.angle=.03;q=bpy.data.objects.new('sun',sd);bpy.context.collection.objects.link(q);q.rotation_euler=(math.radians(66),0,math.radians(-42));area(P_(-1,-4,3),P_(0,0,.6),2.5,70,(1,.74,.52));area(P_(3,2,2.4),P_(0,.1,.8),1.6,40,(1,.4,.2))
    C_=((-.78,-4.3,.62),(-.74,.1,.72)) if W3 else ((.0,-6.2,.62),(.03,.1,1.22));cam(P_(*C_[0]),P_(*C_[1]),56 if W3 else 50,1.1,P_(0,-.05,.7))
os.makedirs('h',exist_ok=True);shoot(os.path.abspath('h/%d_%s.png'%(K,SH)))

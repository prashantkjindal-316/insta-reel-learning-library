# What is on each person's desk. python desk.py <samples> <size> [names]
import sys,os
import trunk
from trunk import *
OUT=os.environ.get('OUT','df');N=int(sys.argv[1]);W=int(sys.argv[2]);WHO=sys.argv[3:] or 'hr gap pen angry bank salary fees guarantee silent burnt app job'.split()
COL=dict(hr=(.05,.20,.36),gap=(.33,.06,.15),pen=(.62,.17,.03),angry=(.45,.035,.03),bank=(.06,.09,.20),salary=(.02,.24,.16),fees=(.02,.26,.17),guarantee=(.04,.13,.36),silent=(.62,.17,.03),burnt=(.14,.05,.18),app=(.30,.04,.12),job=(.48,.05,.04))
def torn(img,w,h,side,par,loc,rot):
    R=random.Random(5);n=22;ed=[(R.uniform(-.035,.035)*w+.05*w*math.sin(i*.9),(i/n-.5)*h) for i in range(n+1)]
    x=side*w/2;o=[]
    for i in range(n):
        a,b=ed[i],ed[i+1];o+=[((x,a[1]),(a[0],a[1]),(b[0],b[1]),(x,b[1]))]
    v=[(p[0],p[1],.03*((p[0]/w)**2)*4*w+.004*math.sin(p[1]*30)) for q in o for p in q];f=[tuple(range(i*4,i*4+4))[::side] for i in range(n)]
    m=mesh('torn',v,f,False);u=m.data.uv_layers.new(name='u')
    for l in m.data.loops:p=v[l.vertex_index];u.data[l.index].uv=(p[0]/w+.5,p[1]/h+.5)
    k=mat('torn',rough=.8);nn,l,b=nodes(k);t=nn.new('ShaderNodeTexImage');t.image=bpy.data.images.load(B+'tx/'+img+'.png',check_existing=True);l.new(t.outputs[0],b.inputs['Base Color']);setmat(m,k);m.parent=par;m.location=loc;m.rotation_euler=rot
def phone_(img,par,M,loc,rot):
    e=E(loc=loc,rot=rot,par=par);box(.62,1.22,.07,M['black'],e,r=.05,seg=6);box(.625,1.225,.02,M['steel'],e,(0,0,.025),r=.05);pic(img,.56,1.12,e,(0,0,.0725),(0,0,0),.12,emit=(1,1,1),es=0.)
    m=e.children[-1].data.materials[0];n,l,b=nodes(m);t=[q for q in n if q.type=='TEX_IMAGE'][0];l.new(t.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=.3
def mug(M,o,loc):
    e=E(loc=loc,par=o);w=mat('mugw',color=(.80,.76,.66),rough=.2,coat=.6);L([(.0,.02),(.17,.0),(.185,.02),(.19,.42),(.182,.43),(.172,.42),(.168,.05),(0,.05)],w,e);L([(0,.385),(.171,.385)],mat('chai',color=(.62,.27,.10),rough=.12,emit=(.45,.17,.05),es=.35),e)
    C([(.185+.12*math.sin(t/12*math.pi),0,.10+.24*t/12) for t in range(13)],.024,w,e)
def nib(M,o,loc,rot):
    e=E(loc=loc,rot=rot,par=o);L([(0,0),(.012,.002),(.05,.10),(.055,.12),(.062,.13),(.072,.45),(.072,.62),(.068,.66),(.074,.665),(.074,.70),(.068,.705),(.06,1.05),(.035,1.12),(0,1.13)],mat('lac',color=(.012,.012,.018),rough=.12,coat=1.),e);L([(.0735,.655),(.078,.66),(.078,.705),(.0735,.71)],M['brass'],e);L([(0,-.13),(.004,-.13),(.030,-.02),(.034,.02),(0,.03)],M['brass'],e,N=20);return e
def scene(k,M):
    o=E()
    if k=='hr':
        for i in range(7):pic('d_cv',.78,1.04,o,(-.16+.012*math.sin(i*2.3),.02*math.cos(i*3.1),.012+i*.014),(0,0,.12+.05*math.sin(i*4.)),.7,bend=.006)
        box(.26,.09,.07,M['black'],o,(-.22,.50,.06),(0,0,.12),r=.02);mug(M,o,(.52,.18,0))
    if k=='gap':
        e=E(rot=(math.radians(66),0,-.22),loc=(0,.05,.03),par=o);box(1.16,1.08,.03,M['red'],e,(0,.5,-.035));pic('d_cal',1.08,.945,e,(0,.49,.004),(0,0,0),.7)
        for i in range(11):C([(-.46+i*.092,1.0+.05*math.cos(a/10*6.3),.05*math.sin(a/10*6.3)-.01) for a in range(10)],.008,M['steel'],e,True)
    if k=='pen':
        nib(M,o,(-.42,-.36,.075),(math.radians(-90),0,math.radians(-52)));box(1.7,1.1,.02,mat('pad',color=(.05,.02,.012),rough=.6),o,(0,0,-.012),(0,0,.1),r=.04)
    if k=='angry':
        e=E(loc=(.03,0,.255),rot=(math.radians(-14),0,-.45),par=o);C([(.44*math.cos(a/40*math.pi),0,.44*math.sin(a/40*math.pi)) for a in range(41)],.030,M['black'],e);C([(.40*math.cos((4+a/40*32)/40*math.pi),0,.40*math.sin((4+a/40*32)/40*math.pi)) for a in range(41)],.045,mat('cush',color=(.05,.045,.045),rough=.85),e)
        for x in(-1,1):
            q=E(loc=(x*.44,0,-.05),rot=(0,x*math.pi/2,0),par=e);L([(0,.07),(.13,.07),(.16,.04),(.16,-.01),(0,-.01)],M['black'],q);L([(0,.076),(.07,.076),(.07,.06)],M['red'],q);L([(0,-.10),(.10,-.10),(.17,-.07),(.17,-.02),(.14,0),(0,0)],mat('foam',color=(.035,.03,.03),rough=.95),q)
        C([(-.46-.02*math.sin(t/20*3),-.02-.42*(t/20)**1.2,-.08-.05*math.sin(t/20*1.5)) for t in range(21)],.014,M['steel'],e);q=L([(0,-.07),(.045,-.05),(.055,0),(.045,.05),(0,.07)],mat('foam2',color=(.03,.03,.03),rough=.95),e,(-.478,-.44,-.13),(1.3,0,0))
    if k=='bank':
        box(1.15,.82,.16,mat('ledger',color=(.20,.02,.02),rough=.55),o,(0,.02,0),(0,0,.16),r=.02);box(1.10,.80,.12,M['cream'],o,(.012,-.012,.02),(0,0,.16),r=.004);box(.07,.84,.166,mat('rib',color=(.62,.02,.02),rough=.7),o,(.18,.04,-.001),(0,0,.16),r=.01)
        e=E(loc=(-.12,.02,.165),par=o,s=1.);L([(.0,0),(.30,0),(.30,.03),(.27,.045),(.26,.07),(.235,.17),(.16,.255),(.06,.29),(0,.293)],M['brass'],e);L([(0,.28),(.022,.28),(.022,.33),(.05,.335),(.05,.36),(0,.375)],M['steel'],e)
    if k=='salary':
        pic('d_sal',1.16,.79,o,(-.05,.10,.02),(0,0,.14),.7,bend=.01);nib(M,o,(.16,-.42,.075),(math.radians(-90),0,math.radians(-62)));e=E(loc=(.60,.42,0),par=o)
        for i in range(5):L([(0,0),(.115,0),(.12,.006),(.12,.026),(.115,.032),(0,.032)],M['brass'],e,(.012*math.sin(i*3),.012*math.cos(i*2),i*.033))
    if k=='fees':
        e=E(rot=(math.radians(16),0,-.2),loc=(0,-.12,.06),par=o);bd=mat('cal',color=(.10,.10,.105),rough=.45,coat=.2);box(.86,1.16,.10,bd,e,(0,.1,0),r=.05,seg=5);box(.72,.24,.02,mat('lcd',color=(.32,.40,.30),rough=.15,coat=.6),e,(0,.50,.092),r=.012);t=text('1,20,000',F+'khand-latin-700.woff2',.22,mat('ink',color=(.02,.03,.02)),loc=(.05,.50,.1135));t.parent=e
        for r in range(5):
            for c in range(4):box(.145,.115,.05,mat('kk',color=(.62,.10,.02),rough=.4) if c==3 else mat('kw',color=(.70,.67,.60),rough=.45),e,(-.27+c*.18,.24-r*.145,.085),r=.02)
    if k=='guarantee':
        pic('d_prom',.90,1.19,o,(-.06,.06,.02),(0,0,.12),.75,bend=.012);nib(M,o,(.26,-.50,.075),(math.radians(-90),0,math.radians(-34)))
    if k=='silent':phone_('d_chat',o,M,(0,.05,0),(0,0,-.22))
    if k=='app':phone_('d_app',o,M,(0,.05,0),(0,0,.2))
    if k=='burnt':
        torn('d_rec',1.35,1.0,-1,o,(-.09,.03,.02),(0,0,.10));torn('d_rec',1.35,1.0,1,o,(.10,-.02,.024),(0,0,-.13))
    if k=='job':
        e=E(rot=(0,0,.16),loc=(-.02,-.10,.02),par=o);box(.72,1.05,.025,mat('plastic',color=(.9,.9,.9),rough=.15,coat=.8),e,r=.03);pic('d_id',.66,.965,e,(0,0,.027),(0,0,0),.25);box(.12,.10,.03,M['steel'],e,(0,.56,0),r=.01);b=mat('lan',color=(.03,.14,.34),rough=.8)
        for x in(-1,1):C([(x*(.02+.36*math.sin(t/20*1.9)),.60+.42*t/20+(0 if x<0 else .03*math.sin(t/20*3)),.022+.02*(x>0)) for t in range(21)],.024,b,e)
for k in WHO:
    p=os.path.abspath(OUT+'/%s.png'%k);os.makedirs(OUT,exist_ok=True)
    if os.path.exists(p):continue
    s=reset(N,W,W);M=mats();M_=COL[k];s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(*[.35+c*.5 for c in M_],1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.35
    # one sheet of coloured paper that curves up behind
    pr=[(-6,0),(1.2,0)]+[(1.2+1.2*math.sin(a/12*math.pi/2),1.2-1.2*math.cos(a/12*math.pi/2)) for a in range(1,13)]+[(2.4,7)];v=[(x,y,z) for y,z in pr for x in(-8,8)];b=mesh('bg',v,[(i*2,i*2+1,i*2+3,i*2+2) for i in range(len(pr)-1)]);setmat(b,noise_rough(mat('bg',color=M_),.6,.8,5,8,.5))
    scene(k,M);area((-2.4,-1.2,2.6),(0,0,.1),.9,95,(1,.84,.64));area((2.6,-1.4,2.0),(0,0,.2),2.2,28,(.62,.78,1.));area((.6,2.,2.4),(0,0,.3),.8,40,(1,.9,.8))
    up={'angry':(.95,.33,2.75),'gap':(1.0,.46,2.9),'bank':(1.7,.14,3.0)}.get(k,(2.7,.02,2.1));lx,ly,ln=dict(hr=(.10,.07,75),gap=(0,.05,72),pen=(0,0,76),angry=(-.05,.02,78),bank=(0,.05,92),salary=(.08,.02,72),fees=(0,.02,76),guarantee=(.06,0,72),silent=(0,.05,88),burnt=(0,0,70),app=(0,.05,88),job=(0,.13,76))[k];cam((lx,ly-up[2],up[0]),(lx,ly+.02,up[1]),ln,5,(lx,0,up[1]));shoot(p)

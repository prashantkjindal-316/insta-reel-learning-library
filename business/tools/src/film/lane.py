# A lane wall at dusk. Blue lime plaster, six niches, one real thing in each, and a lamp over each one.
# python lane.py <0..6> <samples> <width> <dusk|lit> <wall|in|thing|all>
import sys,os
I=int(sys.argv[1]);SM=int(sys.argv[2]);W=int(sys.argv[3]);MODE=sys.argv[4];PART=sys.argv[5];Hh=round(W*3.4/3/2)*2
import trunk
from trunk import *
import trunk as TR
P=3.0;TOP=3.4;NZ=1.22
if I==6:
    import phone
    phone.MODE='wide';s,D=phone.build(SM,W,Hh);phone.pose(D,0);bpy.context.view_layer.update()
    for o in list(bpy.data.objects):
        if o.name.startswith(('counter',)) or o.type in('LIGHT','CAMERA'):bpy.data.objects.remove(o)
    KEEP=list(bpy.data.objects)
else:s=reset(SM,W,Hh);KEEP=[]
M=mats();s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA'
s.world=bpy.data.worlds.new('dusk');s.world.use_nodes=True;bg=s.world.node_tree.nodes['Background'];bg.inputs[0].default_value=(.16,.27,.62,1);bg.inputs[1].default_value=.30;s.view_settings.exposure=.35
def plaster(name,a,b2,c,peel=(.46,.40,.31),amt=.5):
    m=mat(name,rough=.92);n,l,b=nodes(m);t=n.new('ShaderNodeNewGeometry').outputs['Position']
    def noise(sc,det,ro=.6,v=None):x=n.new('ShaderNodeTexNoise');x.inputs['Scale'].default_value=sc;x.inputs['Detail'].default_value=det;x.inputs['Roughness'].default_value=ro;l.new(v or t,x.inputs['Vector']);return x.outputs[0]
    k=noise(.75,14,.68);r=n.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.32;e[0].color=(*a,1);e[1].position=.66;e[1].color=(*c,1);q=e.new(.5);q.color=(*b2,1);l.new(k,r.inputs[0])
    # brushed streaks down the wall, and places where the lime has come off
    mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(3.2,3.2,.5);l.new(t,mp.inputs[0]);st=noise(1.,8,.6,mp.outputs[0]);mx=n.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=.30;sr=n.new('ShaderNodeMapRange');sr.inputs[1].default_value=.3;sr.inputs[2].default_value=.62;sr.inputs[3].default_value=.5;sr.inputs[4].default_value=1.15;l.new(st,sr.inputs[0]);l.new(r.outputs[0],mx.inputs[6]);l.new(sr.outputs[0],mx.inputs[7])
    pn=noise(1.25,15,.74);pr=n.new('ShaderNodeMapRange');pr.inputs[1].default_value=.66-amt*.06;pr.inputs[2].default_value=.672-amt*.06;l.new(pn,pr.inputs[0]);px=n.new('ShaderNodeMix');px.data_type='RGBA';px.inputs[7].default_value=(*peel,1);l.new(pr.outputs[0],px.inputs[0]);l.new(mx.outputs[2],px.inputs[6]);l.new(px.outputs[2],b.inputs['Base Color'])
    b1=n.new('ShaderNodeBump');b1.inputs['Strength'].default_value=.75;b1.inputs['Distance'].default_value=.07;l.new(noise(1.7,15,.58),b1.inputs['Height']);bb=n.new('ShaderNodeBump');bb.inputs['Strength'].default_value=.8;bb.inputs['Distance'].default_value=.012;bb.invert=True;l.new(pr.outputs[0],bb.inputs['Height']);l.new(b1.outputs[0],bb.inputs['Normal']);l.new(bb.outputs[0],b.inputs['Normal']);return m
BLUE=plaster('neel',(.030,.085,.20),(.060,.150,.32),(.17,.28,.42));INN=plaster('lime2',(.40,.34,.25),(.52,.45,.34),(.62,.56,.45),(.30,.24,.18),.2);DADO=plaster('geru',(.10,.022,.014),(.17,.040,.022),(.23,.07,.04),(.05,.12,.30),.35)
if PART=='cream':BLUE=mat('cream',color=(.80,.74,.60),rough=.85)
cx=I*P;hx=.80
def arch(k=1.,n=98):
    """a cusped Indian arch, seen from the front"""
    a=[(cx-hx*k,NZ-(k-1)*.5),(cx-hx*k,NZ+.78)];z0=NZ+.78
    for i in range(n+1):
        u=i/n;ang=math.pi*(1-u);r=.90+.10*abs(math.sin(ang*7))**.62;x=math.cos(ang)*hx*k*r;z=math.sin(ang)*(.50+.10*max(0,1-abs(ang-math.pi/2)/.5)**1.6)*k*r;a.append((cx+x,z0+z))
    return a+[(cx+hx*k,NZ+.78),(cx+hx*k,NZ-(k-1)*.5)]
def flat(name,loops,y,bev,m,ext=0.):
    c=bpy.data.curves.new(name,'CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.bevel_depth=bev;c.bevel_resolution=3;c.extrude=ext
    for L_ in loops:
        q=c.splines.new('POLY');q.points.add(len(L_)-1);q.use_cyclic_u=True
        for p,(x,z) in zip(q.points,L_):p.co=(x,z,0,1)
    o=bpy.data.objects.new(name,c);bpy.context.collection.objects.link(o);o.rotation_euler=(math.pi/2,0,0);o.location=(0,y,0);c.materials.append(m);return o
rect=lambda x0,z0,x1,z1:[(x0,z0),(x1,z0),(x1,z1),(x0,z1)]
wall=[];inn=[];thing=[]
mark=lambda L_,f:(lambda a:(f(),L_.extend(o for o in bpy.data.objects if o not in a)))(set(bpy.data.objects))
def mkwall():
    x0,x1=cx-P*2,cx+P*2
    flat('w',[rect(x0,.55,x1,6)]+([arch()] if I else []),.02,.018,BLUE)
    flat('dado',[rect(x0,-1.5,x1,.55)],-.012,.006,DADO);box(P*4,.05,.05,DADO,None,(cx,-.02,.545),r=.015)
    if I:
        # a stone sill
        st=noise_rough(mat('stone',color=(.30,.22,.15)),.6,.9,4,12,.5,bump=.5,bscale=26);box(hx*2+.34,.30,.085,st,None,(cx,-.09,NZ-.068),r=.018)
    # the names are laid on later by names.py, so they can change language
    '''w,h=(1.95,1.17) if I==0 else (1.42,.426);o=pic('g_n%d'%I,w,h,None,(cx,-.004,2.28 if I==0 else 2.80),(math.pi/2,0,0),.8);m=o.data.materials[0];n,l,b=nodes(m);t=[x for x in n if x.type=='TEX_IMAGE'][0]
    g=n.new('ShaderNodeNewGeometry');x=n.new('ShaderNodeTexNoise');x.inputs['Scale'].default_value=5.5;x.inputs['Detail'].default_value=14;x.inputs['Roughness'].default_value=.72;l.new(g.outputs['Position'],x.inputs['Vector']);r=n.new('ShaderNodeMapRange');r.inputs[1].default_value=.335;r.inputs[2].default_value=.375;l.new(x.outputs[0],r.inputs[0]);k=n.new('ShaderNodeMath');k.operation='MULTIPLY';l.new(r.outputs[0],k.inputs[0]);l.new(t.outputs[1],k.inputs[1]);l.new(k.outputs[0],b.inputs['Alpha']);y=n.new('ShaderNodeBump');y.inputs['Strength'].default_value=.4;y.inputs['Distance'].default_value=.03;l.new(x.outputs[0],y.inputs['Height']);l.new(y.outputs[0],b.inputs['Normal'])
    '''
    # one black cable along the whole lane, with clips
    R=random.Random(2);C([(cx+(i/40-.5)*P*4,-.03,3.235) for i in range(41)],.011,M['black'],None);[box(.03,.03,.045,M['iron'],None,(cx+d,-.02,3.212),r=.006) for d in(-4.2,-3,-1.8,-1.2,0,1.2,1.8,3,4.2)]
    # the lamp: an iron arm and a green tin shade
    sh=worn('shade',(.015,.10,.065),amt=.35);e=E(loc=(cx,-.62,3.06),rot=(.16,0,0));C([(cx,-.02,3.23),(cx,-.10,3.31),(cx,-.40,3.36),(cx,-.60,3.33),(cx,-.62,3.24)],.014,M['iron'],None)
    L([(.03,.20),(.05,.19),(.06,.13),(.10,.10),(.24,.0),(.252,-.012),(.245,-.012),(.095,.085),(.05,.11),(0,.12)],sh,e)
    b=mat('bulb',color=(1,.8,.5),emit=(1,.55,.18) if MODE=='lit' else (0,0,0),es=26. if MODE=='lit' else 0,trans=0 if MODE=='lit' else .8,rough=.1);L([(0,.10),(.026,.09),(.03,.05),(.058,.01),(.058,-.02),(.036,-.05),(0,-.058)],b,e)
def mkin():
    A=[arch(1.12),arch(1.0),arch(1.0),arch(.985)];Y=[.022,.02,.05,.86];v=[];f=[];n=len(A[0])
    for a,y in zip(A,Y):v+=[(x,y,z if y<.8 else max(NZ,z)) for x,z in a]
    for r in range(3):
        for i in range(n):j=(i+1)%n;f.append((r*n+i,r*n+j,(r+1)*n+j,(r+1)*n+i))
    f.append(tuple(range(3*n,4*n)));o=mesh('niche',v,f,False);setmat(o,INN)
def E0(s=1.,x=0,y=.36,z=0,rz=0):return E(loc=(cx+x,y,NZ+z),rot=(0,0,rz),s=s)
def marigold(par,loc,r,m,R):
    # rings of small curled petals
    v=[];f=[]
    for k in range(5):
        N=[15,13,11,8,5][k];rr=r*[1.,.84,.66,.45,.22][k];zz=r*[.0,.26,.46,.60,.68][k]
        for i in range(N):
            a=(i+k*.5+R.uniform(-.15,.15))/N*2*math.pi;w=rr*math.pi/N*1.35;c,q=math.cos(a),math.sin(a);n0=len(v)
            for u,h,ww in((.35,-.10,.5),(.8,.03,1.),(1.05,.10+R.uniform(-.05,.05),.9),(1.02,.20,.3)):
                for sd in(-1,1):x=rr*u;v.append((c*x-q*w*ww*sd*.5,q*x+c*w*ww*sd*.5,zz+h*r))
            f+=[(n0+2*j,n0+2*j+1,n0+2*j+3,n0+2*j+2) for j in range(3)]
    o=mesh('genda',v,f);setmat(o,m);o.parent=par;o.location=loc;o.rotation_euler=(R.uniform(.9,1.9),R.uniform(-.5,.5),R.uniform(-1,1));return o
from genda import marigold
def t1():
    g=E0(1.);R=random.Random(3);k=E(par=g,loc=(-.02,.12,.475),rot=(math.radians(80),0,.10));pic('g_card',.64,.914,k,(0,0,.006),(0,0,0),.55,coat=.25,bend=.004);box(.65,.924,.01,mat('back',color=(.32,.02,.05),rough=.6),k,(0,0,-.007),r=.003)
    o1=mat('g1',color=(.85,.24,.012),rough=.75,sss=.15);o2=mat('g2',color=(.90,.45,.015),rough=.75,sss=.15);T=[]
    for i in range(25):
        u=i/24*2-1;q=max(0,1-(u*1.12)**2);T.append((-.02+max(-.36,min(.36,u*.40)),.10-.15*min(1,q*5)-.03*q,.955-.33*q**.8-(.10 if abs(u)>.97 else 0)))
    for i,p in enumerate(T):marigold(g,p,.056,(o1,o2)[i%5>2],R)
    for i in range(6):marigold(g,(-.40+.045*i+R.uniform(-.02,.02),-.20+R.uniform(-.05,.05),.03),.06,(o1,o2)[i%2],R)
    d=E(par=g,loc=(.40,-.17,0));L([(0,0),(.07,0),(.075,.012),(.03,.025),(.028,.05),(.08,.075),(.125,.115),(.128,.122),(.115,.115),(.06,.09),(0,.085)],M['brass'],d);L([(0,.10),(.105,.10)],mat('oil',color=(.5,.28,.04),trans=.6,rough=.05),d)
    fl=E(par=d,loc=(0,-.02,-.265),s=1.);L([(.028*(max(0,math.sin(math.pi*(i/28)**.62))**1.25)+.0004,.38+.13*i/28) for i in range(29)],TR.flame(),fl);C([(0,.0,.37),(0,.0,.395)],.005,M['black'],fl)
    l=bpy.data.lights.new('di','POINT');l.energy=1.6;l.color=(1,.42,.10);l.shadow_soft_size=.02;o=bpy.data.objects.new('di',l);bpy.context.collection.objects.link(o);o.parent=d;o.location=(0,-.03,.19)
def t2():
    g=E0(1.);k=E(par=g,loc=(-.06,.16,.49),rot=(math.radians(78),0,-.07));box(.98,.86,.02,M['wood'],k,(0,-.06,-.02),r=.008);pic('g_form',.90,.90*640/900,k,(0,-.08,.004),(0,0,0),.9,bend=.004)
    box(.26,.055,.022,M['steel'],k,(0,.31,.004),r=.008);C([(-.10,.32,.03),(-.10,.38,.03),(.10,.38,.03),(.10,.32,.03)],.008,M['steel'],k)
    p=E(par=g,loc=(.38,-.16,0),rot=(0,0,-.25));box(.34,.23,.045,worn('tin',(.02,.09,.24),amt=.5),p,(0,0,0),r=.012);box(.29,.18,.012,mat('pad',color=(.02,.03,.16),rough=.95),p,(0,0,.042),r=.004)
    q=E(par=g,loc=(-.42,-.18,0),rot=(0,0,.3));box(.20,.10,.05,M['black'],q,(0,0,0),r=.004);box(.21,.11,.04,M['wood'],q,(0,0,.045),r=.012);L([(0,.08),(.026,.08),(.022,.13),(.04,.17),(.052,.21),(.048,.25),(.03,.275),(0,.28)],M['wood'],q)
    e=E(par=g,loc=(-.03,-.27,.026),rot=(math.radians(90),0,math.radians(82)));L([(0,-.27),(.006,-.262),(.018,-.20),(.024,-.19),(.024,.02),(.027,.02),(.027,.20),(.018,.225),(0,.23)],M['black'],e,N=32);L([(.0275,.015),(.029,.02),(.029,.045),(.0275,.05)],M['brass'],e,N=32);L([(0,-.33),(.004,-.325),(.014,-.265),(0,-.26)],M['brass'],e,N=24)
def t3():
    g=E0(1.12);ch=noise_rough(mat('chr',color=(.80,.80,.81),metal=1.),.08,.26,8,9,.3);dk=mat('mesh',color=(.015,.014,.013),rough=.6)
    L([(0,0),(.20,0),(.215,.02),(.205,.045),(.12,.07),(.05,.085),(.036,.12),(.026,.16),(.026,.36),(.036,.37),(.05,.375),(.055,.40),(.05,.425),(.0,.43)],ch,g);h=E(par=g,loc=(0,0,.42),rot=(math.radians(-14),0,.30))
    pf=lambda t:(1-abs(2*(.045+.91*t)-1)**3.4)**(1/2.2)*(1.04-.14*abs(t-.55))
    def body(k,z0,z1,nm,n=22):
        r=[]
        for i in range(n+1):
            t=i/n;a=pf(t);r.append(sup(.225*k*a,.150*k*a,3.0,0,0,z0+(z1-z0)*t,72))
        o=loft('b',r);setmat(o,nm);o.parent=h;return o
    body(.955,.02,.60,dk)
    for i in range(13):
        fx=(i-6)/6.35;pts=[]
        for j in range(33):
            t=j/32;q=pf(t);pts.append((.227*q*fx,-.152*q*(1-abs(fx)**3.0)**(1/3.0),.0+.62*t))
        C(pts,.0135 if i!=6 else .024,ch,h)
    for z,w in((.27,.034),):
        q=pf(z/.62);o=loft('band',[sup(a*q,b*q,3.,0,0,z+d*w,72) for a,b,d in((.236,.160,-1),(.247,.172,-.6),(.247,.172,.6),(.236,.160,1))]);setmat(o,ch);o.parent=h
    o=loft('backm',[[(x,max(y,.0)+.002,z) for x,y,z in sup(.232*pf(i/16),.158*pf(i/16),3.,0,0,.62*i/16,72)] for i in range(17)]);setmat(o,ch);o.parent=h
    C([(.0,.19,.20),(.0,.24,.05),(.03,.27,-.18),(.12,.25,-.38),(.30,.20,-.408),(.55,.10,-.408),(.9,.30,-.408)],.013,M['black'],h).rotation_euler=(math.radians(14),0,0)
    for i,(x,y,r) in enumerate(((-.42,-.06,.32),(-.38,-.10,.18))):pic('g_form',.46,.33,g,(x,y,.006+i*.006),(0,0,r),.9,bend=.006)
def t4():
    g,hg,hs=trunk(M,3.5,2.0);g.scale=(.375,)*3;g.location=(cx,.40,NZ+.035);g.rotation_euler=(0,0,.10);hg.rotation_euler=(-.0,0,0);q=E(loc=(cx-.30,.44,NZ+.035+1.33*.375),rot=(0,0,.3),s=.50);TR.ghar(M,q)
def t5():
    g=E0(1.);co=noise_rough(mat('conc',color=(.42,.39,.34)),.8,.95,6,12,.5,bump=.5,bscale=30);k=E(par=g,loc=(0,.10,0),rot=(0,0,.07))
    for x in(-.52,.52):box(.10,.10,.98,co,k,(x,.04,0),r=.012)
    for z in(.45,.90):box(1.20,.05,.045,M['iron'],k,(0,.0,z),r=.006)
    y=worn('peela',(.86,.56,.012),amt=.32,rough=.42);box(1.30,.035,.60,y,k,(0,-.045,.395),r=.012);o=pic('g_sign',1.27,.5624,k,(0,-.0645,.695),(math.pi/2,0,0),.5);m=o.data.materials[0];n,l,b=nodes(m);t=[x for x in n if x.type=='TEX_IMAGE'][0]
    # only the black letters. The yellow underneath is the real enamel
    r=n.new('ShaderNodeSeparateColor');l.new(t.outputs[0],r.inputs[0]);q=n.new('ShaderNodeMapRange');q.inputs[1].default_value=.35;q.inputs[2].default_value=.15;l.new(r.outputs[0],q.inputs[0]);l.new(q.outputs[0],b.inputs['Alpha']);b.inputs['Base Color'].default_value=(.01,.01,.01,1);l.remove(b.inputs['Base Color'].links[0])
    # a guard's hand lamp with a green glass
    d=E(par=g,loc=(.50,-.26,0));bk=worn('lampb',(.02,.02,.022),amt=.4);L([(0,0),(.10,0),(.105,.015),(.10,.03),(.10,.23),(.105,.24),(.07,.27),(.05,.31),(.055,.32),(0,.33)],bk,d);C([(-.085,0,.22),(-.09,0,.38),(-.04,0,.44),(.04,0,.44),(.09,0,.38),(.085,0,.22)],.007,M['iron'],d)
    e=E(par=d,loc=(0,-.092,.135),rot=(math.pi/2,0,-.12));L([(.072,-.02),(.078,.0),(.078,.03),(.066,.034),(.064,.0)],M['brass'],e);L([(.0,.042),(.03,.038),(.066,.012),(.066,0),(0,0)],mat('hara',color=(.02,.8,.25),emit=(.02,1,.22),es=5.,coat=1.,rough=.1),e)
def t6():
    e=E0(.42,.02,.36,.026,.12)
    for o in KEEP:
        if o.name in bpy.data.objects and o.parent is None:o.parent=e
def clear(m):
    # light goes through the glass, so the chai inside is lit
    n,l=m.node_tree.nodes,m.node_tree.links;b=n['Principled BSDF'];o=[q for q in n if q.type=='OUTPUT_MATERIAL'][0];t=n.new('ShaderNodeBsdfTransparent');p=n.new('ShaderNodeLightPath');x=n.new('ShaderNodeMixShader');a=n.new('ShaderNodeMath');a.operation='MAXIMUM';l.new(p.outputs['Is Shadow Ray'],a.inputs[0]);l.new(p.outputs['Is Diffuse Ray'],a.inputs[1]);l.new(a.outputs[0],x.inputs[0]);l.new(b.outputs[0],x.inputs[1]);l.new(t.outputs[0],x.inputs[2]);l.new(x.outputs[0],o.inputs[0])
clear(M['glass'])
def chai(g,x,y,k=1.25):
    ch=E(par=g,loc=(x,y,0),s=k);L([(0,.0),(.15,.0),(.24,.03),(.245,.036),(.15,.012),(0,.012)],M['steel'],ch);gl=[]
    for k in range(26):
        z=.015+k/25*.36;r=.088+.040*(k/25)**1.3;q=[]
        for a in range(96):
            an=a/96*2*math.pi;rr=r*(1+.030*(1 if .10<k/25<.62 else 0)*abs(math.cos(an*5)));q.append((rr*math.cos(an),rr*math.sin(an),z))
        gl.append(q)
    o=loft('glass',gl+[[(x*.86,y*.86,max(.045,z)) for x,y,z in r] for r in gl][::-1],cap=True);setmat(o,M['glass']);o.parent=ch
    o=loft('tea',[[(x*.875,y*.875,z+.034) for x,y,z in r] for r in gl[2:21]]);setmat(o,mat('tea',color=(.72,.36,.14),rough=.25,emit=(.55,.22,.06),es=.10));o.parent=ch;L([(0,.0),(.088,.0),(.095,.004),(.094,.008),(0,.004)],mat('foam',color=(.62,.36,.16),rough=.4),ch,(0,0,.338))
def t7():
    g=E0(1.);k=E(par=g,loc=(-.10,.13,.385),rot=(math.radians(77),0,-.05));w=1.02
    for i in range(5):pic('g_half',w,w*980/1500,k,(.004*i-.01,-.004*i,-.007*i),(0,0,.006*(i%2)),.95,bend=.012)
    chai(g,.40,-.17,1.12);ru=noise_rough(mat('rusk',color=(.52,.27,.09),rough=.9),.8,1.,14,10,.6,bump=.9,bscale=22);q=E(par=g,loc=(-.40,-.20,0),rot=(0,0,.35));box(.40,.16,.065,ru,q,(0,0,0),r=.03);box(.40,.16,.065,ru,q,(.04,.03,.065),(0,0,.32),r=.03)
mark(wall,mkwall)
if I:mark(inn,mkin);mark(thing,[None,t1,t2,t3,t4,t5,t6,t7][I])
if I==6:thing+=KEEP
# light: what is left of the sky, and the lamp
area((cx-5,-6,5.5),(cx,0,1.4),4,120,(.42,.58,1.));area((cx+5,-7,2.2),(cx,0,1.2),3,22,(1,.55,.45))
if MODE=='lit':
    d=bpy.data.lights.new('lamp','SPOT');d.energy=270;d.color=(1,.60,.27);d.spot_size=1.75;d.spot_blend=.85;d.shadow_soft_size=.05;o=bpy.data.objects.new('lamp',d);bpy.context.collection.objects.link(o);o.location=(cx,-.66,3.0);o.rotation_euler=(Vector((0,.42,-1.4))).to_track_quat('-Z','Y').to_euler()
    a=area((cx,-1.5,2.7),(cx,.4,1.6),.5,17,(1,.62,.32));a.visible_glossy=False
d=bpy.data.cameras.new('c');d.lens=36*9/TOP;o=bpy.data.objects.new('c',d);bpy.context.collection.objects.link(o);o.location=(cx,-9,TOP/2);o.rotation_euler=(math.pi/2,0,0);s.camera=o
os.makedirs('g',exist_ok=True)
for part in(('wall','in','thing') if PART=='each' else (PART,)):
    if part=='cream':shoot(os.path.abspath('g/cream_%s.png'%MODE));break
    if part!='wall' and not I:continue
    if part!='all':
        for nm,L_ in(('wall',wall),('in',inn),('thing',thing)):
            for q in L_:
                try:q.visible_camera=nm==part
                except ReferenceError:pass
    p_=os.path.abspath(('g2' if os.environ.get('G2') else 'g')+'/%d_%s_%s.png'%(I,part,MODE))
    if PART=='each' and os.path.exists(p_):continue
    shoot(p_);print('lane',I,part,MODE,flush=True)

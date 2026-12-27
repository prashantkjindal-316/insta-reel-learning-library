import sys;sys.path.insert(0,'.')
from lib import *
B='/tmp/claude-0/s/190515381116/scratchpad/bl/'
def E(loc=(0,0,0),rot=(0,0,0),par=None,s=1):
    o=bpy.data.objects.new('e',None);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=rot;o.scale=(s,)*3;o.parent=par;return o
def box(w,d,h,m,par,loc=(0,0,0),rot=(0,0,0),r=.02,seg=3):
    x,y=w/2,d/2;o=mesh('box',[(-x,-y,0),(x,-y,0),(x,y,0),(-x,y,0),(-x,-y,h),(x,-y,h),(x,y,h),(-x,y,h)],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]);b=o.modifiers.new('b','BEVEL');b.width=min(r,w*.45,d*.45,h*.45);b.segments=seg;b.harden_normals=True;setmat(o,m);o.parent=par;o.location=loc;o.rotation_euler=rot;return o
def L(prof,m,par,loc=(0,0,0),rot=(0,0,0),N=64):
    o=lathe('lathe',prof,N);setmat(o,m);o.parent=par;o.location=loc;o.rotation_euler=rot;return o
def C(pts,r,m,par,cyc=False):
    o=curve('c',pts,r,m,cyc);o.parent=par;return o
def ring(R,z=0,n=64,ax='z'):
    P=[]
    for i in range(n):
        a=i/n*2*math.pi;c,s=R*math.cos(a),R*math.sin(a);P.append((c,s,z) if ax=='z' else (c,z,s) if ax=='y' else (z,c,s))
    return P
def pic(img,w,h,par,loc,rot,rough=.6,bend=0,trans=0,**k):
    N=24;v=[];f=[]
    for j in range(N+1):
        for i in range(N+1):
            x,y=i/N-.5,j/N-.5;v.append((x*w,y*h,bend*(x*x*4+.35*math.sin(y*7+x*3))))
    for j in range(N):
        for i in range(N):a=j*(N+1)+i;f.append((a,a+1,a+N+2,a+N+1))
    o=mesh('pic',v,f);u=o.data.uv_layers.new(name='u')
    for l in o.data.loops:x,y=v[l.vertex_index][:2];u.data[l.index].uv=(x/w+.5,y/h+.5)
    m=mat('pic',rough=rough,**k);n,l,b=nodes(m);t=n.new('ShaderNodeTexImage');t.image=bpy.data.images.load(B+'tx/'+img+'.png',check_existing=True);l.new(t.outputs[0],b.inputs['Base Color']);
    if trans:
        q=n.new('ShaderNodeBsdfTranslucent');l.new(t.outputs[0],q.inputs[0]);x=n.new('ShaderNodeMixShader');x.inputs[0].default_value=trans;l.new(b.outputs[0],x.inputs[1]);l.new(q.outputs[0],x.inputs[2]);l.new(x.outputs[0],n['Material Output'].inputs['Surface'])
    setmat(o,m);o.parent=par;o.location=loc;o.rotation_euler=rot;return o
def worn(name,col,rust=(.062,.024,.012),amt=.5,rough=.34,scale=3.2,metal=0.):
    """old enamel paint: rust where it was knocked, dust, dents"""
    m=mat(name,color=col,rough=rough,coat=.35,coatr=.18,metal=metal);n,l,b=nodes(m);t=n.new('ShaderNodeTexCoord');g=n.new('ShaderNodeNewGeometry')
    a=n.new('ShaderNodeTexNoise');a.inputs['Scale'].default_value=scale;a.inputs['Detail'].default_value=14;a.inputs['Roughness'].default_value=.72;l.new(t.outputs['Object'],a.inputs['Vector'])
    p=n.new('ShaderNodeMapRange');p.inputs['From Min'].default_value=.51;p.inputs['From Max'].default_value=.60;l.new(g.outputs['Pointiness'],p.inputs[0])
    s=n.new('ShaderNodeMath');s.operation='MULTIPLY_ADD';s.inputs[1].default_value=.34;l.new(p.outputs[0],s.inputs[0]);l.new(a.outputs[0],s.inputs[2])
    r=n.new('ShaderNodeMapRange');r.inputs['From Min'].default_value=.735-amt*.12;r.inputs['From Max'].default_value=.765-amt*.12;l.new(s.outputs[0],r.inputs[0])
    c=n.new('ShaderNodeTexNoise');c.inputs['Scale'].default_value=1.7;c.inputs['Detail'].default_value=6;l.new(t.outputs['Object'],c.inputs['Vector']);v=n.new('ShaderNodeMix');v.data_type='RGBA';v.inputs[6].default_value=(*[x*.62 for x in col],1);v.inputs[7].default_value=(*[min(1,x*1.25+.012) for x in col],1);l.new(c.outputs[0],v.inputs[0])
    x=n.new('ShaderNodeMix');x.data_type='RGBA';x.inputs[7].default_value=(*rust,1);l.new(v.outputs[2],x.inputs[6]);l.new(r.outputs[0],x.inputs[0]);l.new(x.outputs[2],b.inputs['Base Color'])
    q=n.new('ShaderNodeMapRange');q.inputs['To Min'].default_value=rough;q.inputs['To Max'].default_value=.85;l.new(r.outputs[0],q.inputs[0]);l.new(q.outputs[0],b.inputs['Roughness']);i=n.new('ShaderNodeMapRange');i.inputs['To Min'].default_value=.35;i.inputs['To Max'].default_value=0;l.new(r.outputs[0],i.inputs[0]);l.new(i.outputs[0],b.inputs['Coat Weight'])
    d=n.new('ShaderNodeTexNoise');d.inputs['Scale'].default_value=2.6;d.inputs['Detail'].default_value=2;l.new(t.outputs['Object'],d.inputs['Vector']);u=n.new('ShaderNodeBump');u.inputs['Strength'].default_value=.35;u.inputs['Distance'].default_value=.05;l.new(d.outputs[0],u.inputs['Height']);w=n.new('ShaderNodeBump');w.inputs['Strength'].default_value=.6;w.inputs['Distance'].default_value=.004;w.invert=True;l.new(r.outputs[0],w.inputs['Height']);l.new(u.outputs[0],w.inputs['Normal']);l.new(w.outputs[0],b.inputs['Normal']);return m
def mats():
    M={};M['brass']=noise_rough(mat('brass',color=(.62,.40,.13),metal=1.),.16,.42,9,9,.4,bump=.06);M['steel']=noise_rough(mat('steel',color=(.66,.67,.68),metal=1.),.13,.36,7,9,.3,bump=.05);M['iron']=noise_rough(mat('iron',color=(.06,.055,.05),metal=.8),.35,.6,12)
    M['red']=worn('redtin',(.40,.022,.016),amt=.45);M['blue']=worn('bluetin',(.012,.085,.24),amt=.52);M['in']=worn('inside',(.16,.24,.25),amt=.5,rough=.55);M['green']=worn('greentin',(.02,.13,.075),amt=.6)
    w=mat('teak',coat=.55,coatr=.12,rough=.4);n,l,b=nodes(w);t=n.new('ShaderNodeTexCoord');p=n.new('ShaderNodeMapping');p.inputs['Scale'].default_value=(1.2,9,9);x=n.new('ShaderNodeTexNoise');x.inputs['Scale'].default_value=2.6;x.inputs['Detail'].default_value=10;x.inputs['Distortion'].default_value=1.1;r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.34;r.color_ramp.elements[0].color=(.055,.018,.007,1);r.color_ramp.elements[1].position=.7;r.color_ramp.elements[1].color=(.27,.105,.036,1);l.new(t.outputs['Object'],p.inputs[0]);l.new(p.outputs[0],x.inputs['Vector']);l.new(x.outputs[0],r.inputs[0]);l.new(r.outputs[0],b.inputs['Base Color']);M['wood']=w
    M['cream']=noise_rough(mat('cream',color=(.74,.64,.44),coat=.4),.25,.45);M['black']=noise_rough(mat('blk',color=(.018,.016,.015),coat=.3),.3,.55);M['glass']=mat('gl',color=(.97,.99,.97),trans=1.,ior=1.45,rough=.015);M['fire']=mat('fire',color=(1,.5,.1),emit=(1,.36,.06),es=14.)
    f=mat('cloth',color=(.36,.31,.24),rough=.95);n,l,b=nodes(f);t=n.new('ShaderNodeTexCoord');k=n.new('ShaderNodeTexChecker');k.inputs['Scale'].default_value=70;k.inputs[1].default_value=(.20,.12,.06,1);k.inputs[2].default_value=(.27,.17,.085,1);l.new(t.outputs['Object'],k.inputs[0]);l.new(k.outputs[0],b.inputs['Base Color']);M['grille']=f;return M
# ---- the eight things. Each one stands on its own origin, facing -Y
def bachpan(M,p):
    g=E(par=p,rot=(math.radians(62),0,0),loc=(0,.12,.40));k=pic('kite',.86,.86,g,(0,0,0),(0,0,math.radians(45)),.7,trans=.35,bend=.02)
    C([(0,-.6,.012),(0,.6,.012)],.008,M['wood'],g);C([(-.60*math.cos(a)*1.0,.0+.16*math.sin(a),.014) for a in [i/20*math.pi for i in range(21)]],.006,M['wood'],g)
    # string roller, wound pink
    h=E(par=p,loc=(.40,-.32,.09),rot=(0,math.radians(90),math.radians(24)));L([(.0,-.30),(.03,-.30),(.035,-.18),(.03,-.13),(.085,-.125),(.085,-.105),(.03,-.10),(.03,.10),(.085,.105),(.085,.125),(.03,.13),(.035,.18),(.03,.30),(0,.30)],M['wood'],h)
    s=mat('string',color=(.75,.03,.16),rough=.8);C([(.066*math.cos(i*.9)+.0,.066*math.sin(i*.9),-.095+.19*(.5+.5*math.sin(i*.031))) for i in range(900)],.0042,s,h)
def flame():
    m=mat('flame',color=(0,0,0));n,l,b=nodes(m);out=[x for x in n if x.type=='OUTPUT_MATERIAL'][0]
    lw=n.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.5;p=n.new('ShaderNodeMath');p.operation='POWER';p.inputs[1].default_value=1.7;iv=n.new('ShaderNodeMath');iv.operation='SUBTRACT';iv.inputs[0].default_value=1;l.new(lw.outputs['Facing'],iv.inputs[1]);l.new(iv.outputs[0],p.inputs[0])
    t=n.new('ShaderNodeTexCoord');z=n.new('ShaderNodeSeparateXYZ');l.new(t.outputs['Generated'],z.inputs[0]);r=n.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=0;e[0].color=(.02,.05,.4,1);e[1].position=.16;e[1].color=(1,.33,.05,1);q=e.new(.45);q.color=(1,.52,.14,1);q=e.new(1);q.color=(1,.2,.02,1);l.new(z.outputs[2],r.inputs[0])
    em=n.new('ShaderNodeEmission');em.inputs[1].default_value=6.5;l.new(r.outputs[0],em.inputs[0]);tr=n.new('ShaderNodeBsdfTransparent');mx=n.new('ShaderNodeMixShader');l.new(p.outputs[0],mx.inputs[0]);l.new(tr.outputs[0],mx.inputs[1]);l.new(em.outputs[0],mx.inputs[2]);l.new(mx.outputs[0],out.inputs[0]);return m
def ghar(M,p):
    g=E(par=p);r=M['red'];L([(0,0),(.25,0),(.265,.02),(.27,.12),(.25,.17),(.17,.21),(.13,.225),(.13,.25),(.0,.25)],r,g);L([(.0,.25),(.105,.25),(.12,.29),(.10,.33),(.06,.35),(0,.35)],M['brass'],g)
    L([(.105,.32),(.15,.40),(.175,.50),(.165,.60),(.125,.70),(.105,.74)],M['glass'],g);o=L([(.10,.735),(.10,.325)],M['glass'],g);o.hide_render=True;o['keep']=1
    L([(.036*(max(0,math.sin(math.pi*(i/28)**.62))**1.25)+.0004,.352+.19*i/28) for i in range(29)],flame(),g);L([(.13,.73),(.15,.74),(.15,.78),(.11,.80),(.11,.86),(.13,.865),(.07,.93),(0,.94)],r,g)
    for s in(-1,1):C([(s*.24,0,.10),(s*.285,0,.20),(s*.27,0,.50),(s*.25,0,.70),(s*.19,0,.80),(s*.11,0,.82)],.018,r,g)
    for z in(.46,.6):C(ring(.19,z),.006,M['iron'],g)
    C([(.275*math.cos(a),.02+.10*math.sin(a),.52+.60*math.sin(a)) for a in [i/30*math.pi for i in range(31)]],.008,M['iron'],g);d=bpy.data.lights.new('fl','POINT');d.energy=5;d.color=(1,.5,.18);d.shadow_soft_size=.03;o=bpy.data.objects.new('fl',d);bpy.context.collection.objects.link(o);o.parent=g;o.location=(0,0,.47)
def school(M,p):
    g=E(par=p,rot=(math.radians(38),0,math.radians(8)),loc=(0,-.05,.27));pic('slate',.80,.56,g,(0,0,.016),(0,0,0),.75)
    for s in(-1,1):box(.95,.075,.045,M['wood'],g,(0,s*.31,-.005),r=.012);box(.075,.62,.045,M['wood'],g,(s*.435,0,-.004),r=.012)
    ch=mat('chalk',color=(.8,.79,.75),rough=.95)
    for a,b,c in((.30,-.42,.3),(.12,-.47,-.5)):L([(0,0),(.018,0),(.020,.13),(.0,.132)],ch,p,(a,b,.05),(math.radians(90),0,c),20)
def radio(M,p):
    g=E(par=p,rot=(0,0,math.radians(-7)));box(1.02,.34,.62,M['wood'],g,r=.055,seg=5);box(.95,.02,.55,M['cream'],g,(0,-.172,.035),r=.012);box(.40,.02,.40,M['grille'],g,(-.235,-.178,.11),r=.008)
    for i in range(9):box(.40,.012,.008,M['brass'],g,(-.235,-.192,.145+i*.041),r=.003)
    pic('radio',.42,.176,g,(.225,-.1845,.415),(math.radians(90),0,0),.35,coat=.6);box(.45,.012,.205,M['brass'],g,(.225,-.176,.312),r=.004)
    for x in(.09,.225,.36):
        k=E(par=g,loc=(x,-.18,.17),rot=(math.radians(90),0,0));L([(.056,0),(.056,.03),(.046,.05),(0,.052)],M['wood'],k);L([(.030,.05),(.030,.057),(0,.058)],M['brass'],k)
    C([(.40,.08,.6),(.62,.12,1.16)],.007,M['steel'],g);L([(0,0),(.013,.004),(.013,.02),(0,.024)],M['steel'],g,(.62,.12,1.15))
def kaam(M,p):
    g=E(par=p,rot=(0,0,math.radians(10)));z=0
    for i in range(3):L([(0,z),(.255,z),(.272,z+.02),(.275,z+.17),(.283,z+.18),(.283,z+.20),(.262,z+.205),(0,z+.205)],M['steel'],g);z+=.207
    L([(.285,z),(.287,z+.03),(.26,z+.06),(.15,z+.085),(.05,z+.092),(.04,z+.12),(0,z+.125)],M['steel'],g)
    for s in(-1,1):box(.012,.05,.80,M['brass'],g,(s*.298,0,.0),r=.004);box(.03,.09,.05,M['brass'],g,(s*.303,0,.60),r=.008)
    C([(-.298,0,.79),(-.27,0,.87),(-.15,0,.915),(.15,0,.915),(.27,0,.87),(.298,0,.79)],.017,M['brass'],g);C([(-.30,0,.0),(-.2,0,-.0),(.2,0,-.0),(.30,0,.0)],.012,M['brass'],g)
def shaadi(M,p):
    R=random.Random(3);gl=[mat('b%d'%i,color=c,rough=.06,trans=.55,ior=1.5,coat=.6) for i,c in enumerate([(.62,.006,.02),(.62,.006,.02),(.01,.30,.12),(.55,.004,.05)])];gd=M['brass']
    for k,(x,y,rt,n) in enumerate([(-.15,0,(0,math.radians(78),.25),16),(.27,-.12,(math.radians(6),0,0),6)]):
        q=E(par=p,loc=(x,y,.225 if k==0 else .02),rot=rt)
        for i in range(n):
            z=(i-n/2)*.026 if k==0 else i*.026;m=gd if i%5 in(0,4) else gl[(i//5+k)%4];C(ring(.212+R.uniform(-.002,.002),z),.0115 if m is not gd else .0135,m,q)
    b=E(par=p,loc=(.27,-.12,.0));L([(0,0),(.09,0),(.11,.03),(.10,.09),(.075,.10),(0,.10)],M['brass'],b);L([(0,.10),(.074,.10),(.05,.14),(.015,.16),(0,.162)],mat('sind',color=(.55,.01,.008),rough=.9),b)
def hum(M,p):
    g=E(par=p,loc=(0,-.02,.17),rot=(math.radians(72),math.radians(0),math.radians(-38)));w=mat('lac',color=(.60,.02,.015),coat=.9,coatr=.05);y=mat('lacy',color=(.75,.36,.02),coat=.9,coatr=.05);gr=mat('lacg',color=(.015,.22,.09),coat=.9,coatr=.05)
    # turned and lacquered wood, the Channapatna way
    L([(0,-.46),(.03,-.455),(.04,-.42),(.028,-.38),(.026,-.20),(.035,-.17),(.03,-.14)],w,g);L([(.03,-.14),(.06,-.12),(.03,-.10)],y,g);S=[(math.sin(a)*.175,.07-math.cos(a)*.175) for a in [i/40*math.pi for i in range(41)]]
    L(S[2:14],gr,g);L(S[13:18],y,g);L(S[17:25],w,g);L(S[24:29],y,g);L(S[28:],gr,g)
    for z in(-.005,.145):C(ring(.166,z),.007,M['black'],g)
    # a pair of baby shoes would be too sweet. A steel tumbler and spoon it is
    L([(0,0),(.075,0),(.08,.02),(.095,.17),(.101,.176),(.096,.18),(.088,.17),(.072,.02),(0,.015)],M['steel'],p,(.34,-.10,0))
def seekh(M,p):
    for i,(x,y,z,r) in enumerate([(-.03,.05,.02,.35),(.05,.02,.045,-.22),(0,-.02,.075,.06)]):pic('let',.72,.51,p,(x,y,z),(math.radians(5),0,r),.85,bend=.018)
    g=E(par=p,loc=(.12,-.20,.115),rot=(math.radians(90),math.radians(4),math.radians(66)));L([(0,-.27),(.006,-.262),(.018,-.20),(.024,-.19),(.024,.02),(.027,.02),(.027,.20),(.018,.225),(0,.23)],M['black'],g,N=32);L([(.0275,.015),(.029,.02),(.029,.045),(.0275,.05)],M['brass'],g,N=32);box(.010,.012,.16,M['brass'],g,(0,-.031,.03),r=.003)
MAKE=dict(bachpan=bachpan,ghar=ghar,school=school,radio=radio,kaam=kaam,shaadi=shaadi,hum=hum,seekh=seekh)
def room(s,M):
    s.world.use_nodes=True;bg=s.world.node_tree.nodes['Background'];bg.inputs[0].default_value=(.40,.55,.75,1);bg.inputs[1].default_value=.24;s.view_settings.exposure=.42
    f=mesh('floor',[(-12,-9,0),(12,-9,0),(12,2.6,0),(-12,2.6,0)],[(0,1,2,3)],False);m=noise_rough(mat('oxide',color=(.19,.032,.018),coat=.35,coatr=.2),.22,.5,1.6,10,.8);n,l,b=nodes(m);t=n.new('ShaderNodeTexCoord');x=n.new('ShaderNodeTexNoise');x.inputs['Scale'].default_value=1.1;x.inputs['Detail'].default_value=12;x.inputs['Roughness'].default_value=.7;l.new(t.outputs['Object'],x.inputs['Vector']);r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.3;r.color_ramp.elements[0].color=(.085,.013,.008,1);r.color_ramp.elements[1].position=.75;r.color_ramp.elements[1].color=(.205,.043,.027,1);l.new(x.outputs[0],r.inputs[0]);l.new(r.outputs[0],b.inputs['Base Color']);setmat(f,m)
    v=n.new('ShaderNodeTexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=.55;d=n.new('ShaderNodeTexNoise');d.inputs['Scale'].default_value=1.6;d.inputs['Detail'].default_value=8;l.new(t.outputs['Object'],d.inputs['Vector']);mx=n.new('ShaderNodeMix');mx.data_type='VECTOR';mx.inputs[0].default_value=.32;l.new(t.outputs['Object'],mx.inputs[4]);l.new(d.outputs[1],mx.inputs[5]);l.new(mx.outputs[1],v.inputs['Vector']);q=n.new('ShaderNodeMapRange');q.inputs['From Max'].default_value=.0035;l.new(v.outputs[0],q.inputs[0]);bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.35;bp.inputs['Distance'].default_value=.004;l.new(q.outputs[0],bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal'])
    w=mesh('wall',[(-12,2.6,0),(12,2.6,0),(12,2.6,9),(-12,2.6,9)],[(0,1,2,3)],False);m=mat('lime',rough=.95);n,l,b=nodes(m);t=n.new('ShaderNodeTexCoord');a=n.new('ShaderNodeTexNoise');a.inputs['Scale'].default_value=.8;a.inputs['Detail'].default_value=14;a.inputs['Roughness'].default_value=.68;l.new(t.outputs['Object'],a.inputs['Vector']);r=n.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.34;e[0].color=(.20,.34,.31,1);e[1].position=.62;e[1].color=(.34,.52,.46,1);k=e.new(.70);k.color=(.40,.38,.30,1);l.new(a.outputs[0],r.inputs[0]);l.new(r.outputs[0],b.inputs['Base Color']);y=n.new('ShaderNodeBump');y.inputs['Strength'].default_value=.5;y.inputs['Distance'].default_value=.03;l.new(a.outputs[0],y.inputs['Height']);l.new(y.outputs[0],b.inputs['Normal']);setmat(w,m)
    d=bpy.data.lights.new('sun','SUN');d.energy=8.5;d.color=(1,.75,.50);d.angle=.012;o=bpy.data.objects.new('sun',d);bpy.context.collection.objects.link(o);v=Vector((.72,.46,-.62));o.rotation_euler=v.to_track_quat('-Z','Y').to_euler()
    # the window it comes through, with iron bars
    W=mat('shade',color=(.05,.04,.03),rough=1);h=E(loc=Vector((-.15,-.1,.6))-v.normalized()*7,rot=v.to_track_quat('-Z','Y').to_euler());P=lambda a,b,c,d:setmat(mesh('gobo',[(a,b,0),(c,b,0),(c,d,0),(a,d,0)],[(0,1,2,3)],False),W)
    X,Y=2.05,1.85;pl=[P(-20,-20,-X,20),P(X,-20,20,20),P(-X,Y,X,20),P(-X,-20,X,-Y),P(-X,.06,X,.16)]+[P(x-.035,-Y,x+.035,Y) for x in(-1.4,-.7,0,.7,1.4)]
    for q in pl:q.parent=h;q.visible_camera=False;q.visible_glossy=False;q.visible_diffuse=False;q.visible_transmission=False
    area((-5.5,-3.2,4.4),(0,0,.8),2.6,95,(.70,.82,1));area((3.6,-5,3.4),(0,0,.6),3,30,(1,.80,.62))
    return h
def trunk(M,W,D,H=1.12):
    """a tin trunk, open at the top, with a lid on its hinge"""
    g=E();tk=.03;b=M['blue'];x,y=W/2,D/2
    def side(w,h,loc,rot,rib=True):
        # pressed tin: a raised panel in each wall
        N=(int(w*22),int(h*22));vs=[];fs=[]
        for j in range(N[1]+1):
            for i in range(N[0]+1):
                u,v=i/N[0],j/N[1];dx=min(u,1-u)*w;dz=min(v,1-v)*h;q=min(dx,dz);z=.030*max(0,min(1,(q-.13)/.045)) if rib else 0;z-=.022*max(0,1-abs(q-.27)/.028) if rib else 0;vs.append(((u-.5)*w,-z,v*h))
        for j in range(N[1]):
            for i in range(N[0]):a=j*(N[0]+1)+i;fs.append((a,a+1,a+N[0]+2,a+N[0]+1))
        o=mesh('side',vs,fs);s=o.modifiers.new('s','SOLIDIFY');s.thickness=tk;s.offset=-1;s.use_rim=True;o.data.materials.append(b);o.parent=g;o.location=loc;o.rotation_euler=rot;return o
    side(W,H,(0,-y,0),(0,0,0));side(W,H,(0,y,0),(0,0,math.pi));side(D,H,(-x,0,0),(0,0,-math.pi/2));side(D,H,(x,0,0),(0,0,math.pi/2));box(W,D,.03,M['in'],g,(0,0,.01))
    for sx in(-1,1):
        for sy in(-1,1):
            for z in(0,H-.20):box(.20,.20,.20,M['brass'],g,(sx*(x-.085),sy*(y-.085),z),r=.03);
            box(.10,.10,.10,M['iron'],g,(sx*(x-.15),sy*(y-.15),-.08))
    rim=[(-x,-y,H),(x,-y,H),(x,y,H),(-x,y,H)];C([(-x-.01,-y-.01,H),(x+.01,-y-.01,H),(x+.01,y+.01,H),(-x-.01,y+.01,H)],.022,b,g,True)
    for sx in(-1,1):
        C([(sx*(x+.045),-.20,.70),(sx*(x+.09),-.19,.62),(sx*(x+.10),-.12,.55),(sx*(x+.10),.12,.55),(sx*(x+.09),.19,.62),(sx*(x+.045),.20,.70)],.022,M['iron'],g);box(.04,.56,.13,M['brass'],g,(sx*(x+.03),0,.65),r=.01)
    # the sari everything lies on
    N=70;vs=[];fs=[];R=random.Random(5);wv=[(R.uniform(2,8),R.uniform(-6,6),R.uniform(0,6),R.uniform(.010,.026)) for _ in range(9)]
    for j in range(N+1):
        for i in range(N+1):
            u,v=(i/N-.5)*(W-.07),(j/N-.5)*(D-.07);e=min(W/2-.035-abs(u),D/2-.035-abs(v));z=.70+sum(a*math.sin(p*u+q*v+c) for p,q,c,a in wv)+.16*max(0,1-e/.13)**2;vs.append((u,v,z))
    for j in range(N):
        for i in range(N):a=j*(N+1)+i;fs.append((a,a+1,a+N+2,a+N+1))
    o=mesh('sari',vs,fs);uv=o.data.uv_layers.new(name='u')
    for l in o.data.loops:p=vs[l.vertex_index];uv.data[l.index].uv=(p[0]*.62+.5,(p[1]+D/2)*.62*.999)
    m=mat('sari',rough=.42,spec=.6);n,l,bs=nodes(m);t=n.new('ShaderNodeTexImage');t.image=bpy.data.images.load(B+'tx/sari.png');l.new(t.outputs[0],bs.inputs['Base Color']);bs.inputs['Sheen Weight'].default_value=.5;setmat(o,m);o.parent=g
    # lid
    hg=E(par=g,loc=(0,y+.01,H+.01));ld=E(par=hg,loc=(0,-y-.01,0));d=.17;w2,d2=W+.06,D+.06
    for rr,mm,off in((0,b,0),):
        top=[];N1,N2=60,40
        for j in range(N2+1):
            for i in range(N1+1):
                u,v=i/N1,j/N2;px,py=(u-.5)*w2,(v-.5)*d2;q=min(min(u,1-u)*w2,min(v,1-v)*d2);z=d+.05*(1-(2*u-1)**2)*(1-(2*v-1)**2)+.026*max(0,min(1,(q-.16)/.05))-.02*max(0,1-abs(q-.34)/.03);top.append((px,py,z))
        fs=[]
        for j in range(N2):
            for i in range(N1):a=j*(N1+1)+i;fs.append((a,a+1,a+N1+2,a+N1+1))
        o=mesh('top',top,fs);s=o.modifiers.new('s','SOLIDIFY');s.thickness=.02;s.offset=-1;o.data.materials.append(b);o.data.materials.append(M['in']);s.material_offset=1;s.material_offset_rim=0;o.parent=ld
    X,Y=w2/2,d2/2
    for a,l1,l2 in(((0,-Y),w2,0),((0,Y),w2,0),((-X,0),0,d2),((X,0),0,d2)):box(l1 or .022,l2 or .022,d+.005,b,ld,(a[0],a[1],0),r=.006)
    C([(-X,-Y,d),(X,-Y,d),(X,Y,d),(-X,Y,d)],.018,b,ld,True)
    for sx in(-1,1):
        for sy in(-1,1):box(.21,.21,.12,M['brass'],ld,(sx*(X-.09),sy*(Y-.09),d-.09),r=.03)
    hs=[]
    for hx in((-.27*W,.27*W) if W>2.6 else (0,)):
        box(.20,.02,.30,M['brass'],g,(hx,-y-.045,H-.42),r=.008);k=E(par=ld,loc=(hx,-Y-.012,.06));box(.13,.018,.34,M['brass'],k,(0,-.012,-.30),r=.008);C([(-.05,-.045,-.24),(-.05,-.09,-.24),(.05,-.09,-.24),(.05,-.045,-.24)],.013,M['iron'],g if False else k);hs.append(k)
    pic('../lid',W*.86,D*.72,ld,(0,.04,d-.005),(math.pi,0,0),.9) if os.path.exists(B+'lid.png') else None
    return g,hg,hs
SPOTS={'wide':dict(ghar=(-1.28,.50),bachpan=(-.42,.52),radio=(.42,.44),kaam=(1.32,.45),school=(-1.12,-.36),shaadi=(-.22,-.42),seekh=(.58,-.40),hum=(1.32,-.42)),'tall':dict(ghar=(-.55,1.18),bachpan=(.42,1.15),radio=(-.42,.42),kaam=(.68,.42),school=(-.46,-.42),shaadi=(.52,-.34),seekh=(-.48,-1.16),hum=(.52,-1.12))}
CFG={'wide':dict(W=3.5,D=2.0,c0=((-1.7,-9.6,2.5),(-.12,0,1.72),47),c1=((.0,-4.75,5.6),(0,.22,1.30),39)),'tall':dict(W=2.1,D=3.3,c0=((-1.6,-9.4,3.0),(-.05,0,2.05),52),c1=((0,-4.5,7.9),(0,.22,1.12),53))}
def build(mode,samples,w,h):
    s=reset(samples,w,h);M=mats();room(s,M);c=CFG[mode];g,hg,hs=trunk(M,c['W'],c['D']);D={'hinge':hg,'hasp':hs,'things':{},'W':c['W'],'D':c['D']}
    for k,(x,y) in SPOTS[mode].items():o=E(loc=(x,y,.74),s=.98 if mode=='wide' else .92);MAKE[k](M,o);D['things'][k]=o
    a,b,f=c['c0'];D['cam']=cam(a,b,f,4.,(0,-c['D']/2,.8));D['cfg']=c;return s,D
def pose(D,t):
    sm=lambda a,b,x:(lambda q:q*q*q*(q*(6*q-15)+10))(max(0,min(1,(x-a)/(b-a))));c=D['cfg']
    for k in D['hasp']:k.rotation_euler=(-1.5*sm(0,.12,t),0,0)
    o=.035*sm(.08,.2,t)+.965*sm(.2,.78,t);
    for k,q in D['things'].items():q.location.z=.74-.62*(1-sm(.22,.62,t));q.hide_render=t<.16;[setattr(ch,'hide_render',t<.16) for ch in q.children_recursive if ch.type!='LIGHT' and not ch.get('keep')]
    D['hinge'].rotation_euler=(-math.radians(104)*o,0,0);u=sm(.12,1,t);a,b,f=c['c0'];a1,b1,f1=c['c1'];p=Vector(a).lerp(Vector(a1),u);q=Vector(b).lerp(Vector(b1),u);cm=D['cam'];cm.location=p;cm.rotation_euler=(q-p).to_track_quat('-Z','Y').to_euler();cm.data.lens=f+(f1-f)*u;cm.data.dof.focus_distance=((Vector((0,-c['D']/2,.8)).lerp(Vector((0,-.1,.9)),u))-p).length;cm.data.dof.aperture_fstop=4+4*u
def proj(D,s):
    from bpy_extras.object_utils import world_to_camera_view as W
    bpy.context.view_layer.update();f=lambda p:[round(v,5) for v in (lambda c:(c.x,1-c.y))(W(s,D['cam'],Vector(p)))];w,y=D['W'],-D['D']/2-.032
    return [f((-w*.42,y,.72 if D['W']>3 else .70)),f((w*.42,y,.72 if D['W']>3 else .70)),f((w*.42,y,.12)),f((-w*.42,y,.12))]
if __name__=='__main__':
    import time
    m=sys.argv[3];W=(960,540) if m=='wide' else (540,900);s,D=build(m,int(sys.argv[2]),*W);pose(D,float(sys.argv[4]));t=time.time();shoot(os.path.abspath(sys.argv[1]));print('took',time.time()-t)

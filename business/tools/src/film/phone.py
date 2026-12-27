import sys;sys.path.insert(0,'.')
from lib import *
B='/tmp/claude-0/s/190515381116/scratchpad/bl/'
REST=-.17;MODE='wide'
CAMS={'wide':lambda s:cam((-2.0,-8.8,2.05),(-1.05,0,1.12),62,.75,(0,-.5,.95)),'tall':lambda s:cam((-1.6,-9.2,2.1),(-.10,0,1.62),66,.75,(0,-.5,.95))}
def build(samples=48,w=1280,h=720):
    s=reset(samples,w,h);random.seed(4);D={}
    # world: almost nothing, a cold blue
    s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.02,.03,.06,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.35
    red=noise_rough(mat('bakelite',color=(.36,.006,.008),coat=.9,coatr=.06,spec=.5),.13,.3,5,9,.6,bump=.05,bscale=160)
    chrome=noise_rough(mat('chrome',color=(.82,.84,.86),metal=1.),.06,.2,14,8,.2);black=noise_rough(mat('black',color=(.012,.011,.011),coat=.4),.25,.5,20)
    ivory=noise_rough(mat('ivory',color=(.72,.66,.52),coat=.5,sss=.05),.22,.4,8);ink=mat('ink',color=(.02,.016,.014),rough=.5)
    # body: a lofted shell, waisted, front leaning back
    prof=[(0,.98,.80,0,5),(.03,1.05,.86,0,5),(.10,1.08,.885,0,5),(.17,1.065,.875,.0,4.6),(.24,1.0,.82,.02,4.4),(.36,.90,.73,.055,4.2),(.52,.80,.62,.10,4),(.68,.72,.52,.145,3.8),(.82,.665,.44,.185,3.6),(.92,.64,.40,.205,3.6),(.99,.60,.365,.215,3.6),(1.03,.52,.30,.22,3.4),(1.045,.40,.22,.22,3)]
    body=loft('body',[sup(a,b,n,0,cy,z) for z,a,b,cy,n in prof])
    parts=[body]
    for x in(-.44,.44):
        parts.append(loft('ped',[sup(.17,.27,3.4,x,.22,.95),sup(.15,.25,3.4,x,.22,1.10),sup(.145,.245,3.2,x,.22,1.17)]))
        for y in(-.215,.215):parts.append(loft('horn',[sup(.135,.055,3,x,.22+y,1.1),sup(.13,.052,3,x,.22+y*1.06,1.26),sup(.115,.045,3,x,.22+y*1.12,1.36),sup(.08,.03,2.6,x,.22+y*1.14,1.39)]))
    ph=join(parts,'phone');mold(ph,.0125,9);setmat(ph,red)
    seam=curve('seam',[(x*1.004,y*1.004,.185) for x,y,_ in sup(1.062,.872,4.7)],.0045,black,True)
    for x in(-.8,.8):
        for y in(-.62,.62):o=lathe('foot',[(.11,-.05),(.13,-.04),(.13,.02)],24);o.location=(x,y,0);setmat(o,black)
    for x in(-.44,.44):o=lathe('plunger',[(.052,1.1),(.052,1.235),(.045,1.25),(.0,1.252)],32);o.location=(x,.22,0);setmat(o,chrome);D.setdefault('pl',[]).append(o)
    # dial: sits on the leaning front
    f=bpy.data.objects.new('dial',None);bpy.context.collection.objects.link(f);f.location=(0,-.555,.545);f.rotation_euler=(math.radians(90-27),0,0)
    def on(o,m,par=f):setmat(o,m);o.parent=par;return o
    on(lathe('collar',[(.52,-.12),(.515,-.01),(.50,.03),(.485,.045),(.47,.04),(.46,.015),(.0,.012)],96),red)
    on(lathe('plate',[(.455,.012),(.455,.03),(.45,.035),(.0,.035)],96),ivory)
    wh=bpy.data.objects.new('wheel',None);bpy.context.collection.objects.link(wh);wh.parent=f;D['wheel']=wh
    disc=lathe('disc',[(.425,.082),(.438,.088),(.442,.097),(.438,.107),(.425,.112),(.2,.122),(.19,.13),(.0,.131)],128)
    cut=[]
    for i in range(10):
        a=math.radians(58+i*29.5);c=lathe('h',[(.0605,-.02),(.0605,.3)],40);c.location=(math.cos(a)*.325,math.sin(a)*.325,0);cut.append(c)
        n=text(str((i+1)%10),B+'anek-latin-800.ttf',.082,ink,loc=(math.cos(a)*.325,math.sin(a)*.325,.0365));n.parent=f
        r=curve('rim',[(math.cos(a)*.325+.0625*math.cos(t/40*2*math.pi),math.sin(a)*.325+.0625*math.sin(t/40*2*math.pi),.1165) for t in range(40)],.0042,chrome,True);r.parent=wh
    cj=join(cut,'cut');bpy.context.view_layer.update();m=disc.modifiers.new('b','BOOLEAN');m.object=cj;m.operation='DIFFERENCE';m.solver='EXACT';cj.hide_render=True;cj.parent=wh;on(disc,chrome,wh)
    on(lathe('hub',[(.158,.12),(.158,.142),(.152,.148),(.0,.15)],64),ivory,wh);c=text('फ़ोन',B+'anek-devanagari-800.ttf',.105,mat('redink',color=(.32,.008,.008),rough=.5),loc=(0,.012,.1515));c.parent=wh
    st=curve('stop',[(.47,-.2,.05),(.44,-.19,.13),(.375,-.165,.142),(.345,-.15,.13)],.014,chrome);st.parent=f
    # handset, moulded in one piece
    hs=[];N=40
    P=[(-1.0,1.36),(-.9,1.485),(-.7,1.60),(-.4,1.675),(0,1.70),(.4,1.675),(.7,1.60),(.9,1.485),(1.0,1.36)]
    def cat(t):
        t*=len(P)-1;i=min(int(t),len(P)-2);u=t-i;g=lambda k:P[max(0,min(len(P)-1,k))];q=[]
        for c in(0,1):p0,p1,p2,p3=g(i-1)[c],g(i)[c],g(i+1)[c],g(i+2)[c];q.append(.5*(2*p1+(p2-p0)*u+(2*p0-5*p1+4*p2-p3)*u*u+(3*p1-p0-3*p2+p3)*u**3))
        return q
    rings=[]
    for i in range(N+1):
        t=i/N;x,z=cat(t);x2,z2=cat(min(1,t+.01));x1,z1=cat(max(0,t-.01));dx,dz=x2-x1,z2-z1;L=math.hypot(dx,dz);nx,nz=-dz/L,dx/L;e=abs(t-.5)*2;h2=.092+.05*e**3;w2=.135+.075*e**3
        rings.append([(x+nx*h2*math.copysign(abs(math.sin(a))**.8,math.sin(a)),w2*math.copysign(abs(math.cos(a))**.8,math.cos(a)),z+nz*h2*math.copysign(abs(math.sin(a))**.8,math.sin(a))) for a in [k/48*2*math.pi for k in range(48)]])
    hs.append(loft('grip',rings))
    cup=[(.0,.17),(.12,.165),(.20,.13),(.245,.06),(.262,-.03),(.268,-.10),(.262,-.135)]
    for sx in(-1,1):o=lathe('cup',cup,64);o.location=(sx*1.0,0,1.315);o.rotation_euler=(0,sx*math.radians(12),0);hs.append(o)
    bpy.context.view_layer.update()
    hand=join(hs,'hand')
    hand.modifiers.clear();mold(hand,.0125,10);setmat(hand,red);H=bpy.data.objects.new('H',None);bpy.context.collection.objects.link(H);H.location=(0,.22,REST);D['hand']=H
    hand.matrix_world=Matrix.Identity(4) if False else hand.matrix_world
    bpy.context.view_layer.update();mw=hand.matrix_world.copy();hand.parent=H;hand.matrix_parent_inverse=Matrix.Identity(4);hand.matrix_local=mw
    for sx in(-1,1):
        g=bpy.data.objects.new('g',None);bpy.context.collection.objects.link(g);g.parent=H;g.location=(sx*1.0,0,1.315);g.rotation_euler=(0,sx*math.radians(12),0)
        on(lathe('ring',[(.262,-.133),(.270,-.142),(.270,-.185),(.262,-.198),(.245,-.206),(.0,-.214)],64),red,g);on(lathe('gap',[(.258,-.128),(.258,-.145)],64),black,g)
        for k in range(19):
            r,a=(0,0) if k==0 else (.07,k*math.pi/3) if k<7 else (.14,k*math.pi/6);on(lathe('hole',[(.011,-.21),(.011,-.2165),(.0,-.2165)],12),black,g).location=(r*math.cos(a),r*math.sin(a),0)
    D['cordm']=noise_rough(mat('cord',color=(.055,.004,.005),coat=.25),.35,.55,30)
    # the counter: old dark teak under lacquer, a little wet
    v=mesh('counter',[(-9,-6,-.06),(9,-6,-.06),(9,2.35,-.06),(-9,2.35,-.06)],[(0,1,2,3)],False);wd=mat('wood',coat=.7,coatr=.07);n,l,b=nodes(wd)
    t=n.new('ShaderNodeTexCoord');mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.45,5.5,1);l.new(t.outputs['Object'],mp.inputs['Vector']);x=n.new('ShaderNodeTexNoise');x.inputs['Scale'].default_value=2.4;x.inputs['Detail'].default_value=12;x.inputs['Distortion'].default_value=1.4;l.new(mp.outputs[0],x.inputs['Vector']);r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.36;r.color_ramp.elements[0].color=(.010,.0042,.002,1);r.color_ramp.elements[1].position=.72;r.color_ramp.elements[1].color=(.085,.032,.012,1);l.new(x.outputs[0],r.inputs[0]);l.new(r.outputs[0],b.inputs['Base Color'])
    y=n.new('ShaderNodeTexNoise');y.inputs['Scale'].default_value=1.1;y.inputs['Detail'].default_value=7;l.new(t.outputs['Object'],y.inputs['Vector']);q=n.new('ShaderNodeMapRange');q.inputs['From Min'].default_value=.42;q.inputs['From Max'].default_value=.6;q.inputs['To Min'].default_value=.04;q.inputs['To Max'].default_value=.3;l.new(y.outputs[0],q.inputs[0]);l.new(q.outputs[0],b.inputs['Coat Roughness']);bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.12;bp.inputs['Distance'].default_value=.01;l.new(x.outputs[0],bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal']);b.inputs['Roughness'].default_value=.42;setmat(v,wd)
    # wet window, 2.4 behind
    gl=mat('water',color=(1,1,1),trans=1.,ior=1.333,rough=.0);dr=[]
    bm=lathe('drop',[(1,0),(.97,.16),(.86,.36),(.66,.52),(.4,.62),(.0,.66)],20,False);bm.rotation_euler=(math.radians(90),0,0);me=bm.data;bpy.data.objects.remove(bm);me.materials.append(gl)
    for i in range(5200):
        big=random.random();r=.006+.030*big**6 if i>110 else random.uniform(.03,.062);o=bpy.data.objects.new('d',me);bpy.context.collection.objects.link(o);X,Z=random.uniform(-6.4,6),random.uniform(0,5.2);o.location=(X,2.4,Z);o.rotation_euler=(math.radians(90),0,0);o.scale=(r*random.uniform(.8,1.1),r*random.uniform(1,1.45),r)
    for i in range(26):
        X=random.uniform(-6,6);z=random.uniform(1.6,5);L=random.uniform(.5,1.7);pts=[];n=int(L/.045)
        for k in range(n):
            X+=random.uniform(-.006,.006);z-=.045
            if random.random()<.62:
                o=bpy.data.objects.new('d',me);bpy.context.collection.objects.link(o);r=random.uniform(.008,.019);o.location=(X,2.4,z);o.rotation_euler=(math.radians(90),0,0);o.scale=(r,r*random.uniform(1.2,2.4),r)
        o=bpy.data.objects.new('d',me);bpy.context.collection.objects.link(o);r=random.uniform(.045,.07);o.location=(X,2.4,z-.05);o.rotation_euler=(math.radians(90),0,0);o.scale=(r*.9,r*1.5,r)
    # the street, far out of focus
    cols=[(1,.42,.09),(1,.5,.16),(1,.12,.04),(.1,.75,.42),(1,.72,.34),(.12,.32,1),(1,.06,.16)];wt=[6,5,3,1.6,5,1.2,1.4]
    es=[]
    for c in cols:
        m=bpy.data.materials.new('e');m.use_nodes=True;n=m.node_tree.nodes;n.clear();e=n.new('ShaderNodeEmission');e.inputs[0].default_value=(*c,1);e.inputs[1].default_value=random.choice([2.2,3.6,5.5]);o=n.new('ShaderNodeOutputMaterial');m.node_tree.links.new(e.outputs[0],o.inputs[0]);es.append(m)
    ico=lathe('p',[(0,-1),(.5,-.86),(.86,-.5),(1,0),(.86,.5),(.5,.86),(0,1)],16,False).data;bpy.data.objects.remove(bpy.data.objects['p'])
    for i in range(210):
        k=random.choices(range(len(cols)),wt)[0];yy=random.uniform(13,46);mm=ico.copy();mm.materials.append(es[k]);o=bpy.data.objects.new('l',mm);bpy.context.collection.objects.link(o);o.location=(random.uniform(-.72,.62)*yy*.62,yy,2.15-(yy+8.6)*.137+yy*(.045+.012*random.gauss(0,1)*1.0+.17*random.random()**2.6));o.scale=(yy*.0034*random.uniform(.5,1.7),)*3
    wall=mesh('far',[(-60,60,-12),(60,60,-12),(60,60,30),(-60,60,30)],[(0,1,2,3)],False);fm=mat('farm',color=(0,0,0),emit=(.020,.020,.040),es=1.);setmat(wall,fm);n,l,b=nodes(fm);t=n.new('ShaderNodeTexCoord');x=n.new('ShaderNodeSeparateXYZ');r=n.new('ShaderNodeValToRGB');q=n.new('ShaderNodeMapRange');q.inputs['From Min'].default_value=-7;q.inputs['From Max'].default_value=14;l.new(t.outputs['Object'],x.inputs[0]);l.new(x.outputs[2],q.inputs[0]);l.new(q.outputs[0],r.inputs[0]);e=r.color_ramp.elements;e[0].position=.0;e[0].color=(.085,.030,.018,1);e[1].position=1;e[1].color=(.010,.012,.030,1);k=e.new(.35);k.color=(.040,.022,.034,1);l.new(r.outputs[0],b.inputs['Emission Color'])
    # light: a warm tube over the shoulder, a long cold strip, and the street behind
    area((3.4,-1.2,4.6),(0,0,.8),1.0,210,(1,.72,.44),3.2);area((-3.6,1.7,2.9),(0,0,1.1),.5,260,(.36,.56,1),3.4);area((-1.4,-4.6,4.8),(0,0,.7),1.5,48,(1,.84,.70));area((3.2,2.0,1.6),(.3,.1,.9),.8,150,(1,.34,.12),1.6)
    gm=mat('glass',color=(.96,.985,.975),trans=1.,ior=1.46,rough=.02);R=[(0,0),(.19,.0),(.205,.02),(.215,.12),(.225,.3),(.245,.62),(.252,.72)]
    def flute(r,z,i,N=96):return r*(1+(.035 if .08<z<.5 else 0)*math.cos(i/N*2*math.pi*12))
    out=[[(flute(r,z,i)*math.cos(i/96*2*math.pi),flute(r,z,i)*math.sin(i/96*2*math.pi),z) for i in range(96)] for r,z in R]
    inn=[[(r*math.cos(i/96*2*math.pi),r*math.sin(i/96*2*math.pi),z) for i in range(96)] for r,z in [(.232,.72),(.224,.62),(.2,.3),(.188,.10),(.17,.07),(.0005,.065)]]
    g=loft('glass',out+inn);setmat(g,gm);tea=lathe('tea',[(.0,.068),(.168,.073),(.1885,.105),(.2005,.3),(.2155,.52),(.212,.528),(.0,.524)],64);tm=mat('tea',color=(.62,.27,.09),rough=.15,sss=.0,emit=(.40,.12,.03),es=.10);setmat(tea,tm)
    for o in(g,tea):o.location=(-2.0,1.05,-.055);o.scale=(1.05,1.05,1.05)
    D['cam']=CAMS[MODE](s)
    return s,D
def cord(D,u=0,turns=46):
    H=D['hand'];bpy.context.view_layer.update();a=H.matrix_world@Vector((-1.03,0,1.10));a0=Vector((-1.03,.22,.93));V=Vector
    p0=[a0,a0+V((-.10,-.02,-.36)),V((-1.62,-.10,.10)),V((-1.95,.30,.07)),V((-1.55,.95,.07)),V((-.95,1.1,.09)),V((-.62,.82,.14))]
    p1=[a,a+V((-.05,.05,-.8)),V((-1.75,.0,.95)),V((-1.85,.35,.16)),V((-1.5,.9,.07)),V((-.95,1.05,.09)),V((-.62,.82,.14))]
    pts=[p.lerp(q,u) for p,q in zip(p0,p1)];pts[0]=a
    def cr(t):
        t*=len(pts)-1;i=min(int(t),len(pts)-2);u=t-i;g=lambda k:pts[max(0,min(len(pts)-1,k))];p0,p1,p2,p3=g(i-1),g(i),g(i+1),g(i+2);return .5*(2*p1+(p2-p0)*u+(2*p0-5*p1+4*p2-p3)*u*u+(3*p1-p0-3*p2+p3)*u**3)
    N=turns*22;out=[];nrm=Vector((0,1,0))
    raw=[cr(i/(4*N)) for i in range(4*N+1)];acc=[0]
    for i in range(4*N):acc.append(acc[-1]+(raw[i+1]-raw[i]).length)
    even=[];k=0
    for i in range(N+1):
        d=acc[-1]*i/N
        while k<4*N-1 and acc[k+1]<d:k+=1
        even.append(raw[k])
    for i in range(N):
        t=i/(N-1);c=even[i];T=(even[min(N,i+3)]-even[max(0,i-3)]).normalized();nrm=(nrm-T*nrm.dot(T)).normalized();bn=T.cross(nrm);e=min(1,min(t,1-t)*22);w=t*turns*2*math.pi;out.append(c+(nrm*math.cos(w)+bn*math.sin(w))*.062*e)
    if D.get('cord'):bpy.data.objects.remove(D['cord'])
    D['cord']=curve('cord',[tuple(p) for p in out],.0195,D['cordm'],False,3)
def pose(D,t):
    """t 0 resting, 1 lifted and gone, focus on the rain"""
    sm=lambda a,b,x:(lambda q:q*q*q*(q*(6*q-15)+10))(max(0,min(1,(x-a)/(b-a))));u=sm(0,.72,t);H=D['hand'];H.location=(.10*u,.22-1.5*u*u,REST+3.1*u);H.rotation_euler=(-.35*u,-.42*math.sin(min(1,u*1.25)*math.pi/2),.25*u)
    for p in D['pl']:p.location.z=-.075*(1-sm(.02,.16,t))
    c=D['cam']
    if 'c0' not in D:D['c0']=(c.location.copy(),c.rotation_euler.to_quaternion(),c.data.dof.focus_distance)
    l,q,f=D['c0'];k=sm(.1,1,t);c.location=l+Vector((-.12,.95,.16))*k;fw=q@Vector((0,0,-1));win=(2.4-c.location.y)/fw.y;c.data.dof.focus_distance=f-.95*k+(win-f+.95*k)*sm(.35,1,t);cord(D,u)
def shake(D,i):
    r=random.Random(i);H=D['hand'];H.location=(r.uniform(-.010,.010),.22+r.uniform(-.006,.006),REST+r.uniform(.004,.03));H.rotation_euler=(r.uniform(-.012,.012),r.uniform(-.016,.016),r.uniform(-.008,.008));cord(D)
if __name__=='__main__':
    import time
    MODE=sys.argv[3] if len(sys.argv)>3 else 'wide';W=(960,540) if MODE=='wide' else (540,900);s,D=build(int(sys.argv[2]),*W);pose(D,float(sys.argv[4]));t=time.time();shoot(os.path.abspath(sys.argv[1]));print('took',time.time()-t)

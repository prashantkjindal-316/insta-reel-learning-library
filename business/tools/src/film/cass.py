# a real cassette, seen from straight above. 400 by 252, the same numbers the page draws on
import sys,os
from lib import *
W=int(sys.argv[1]);s=reset(int(sys.argv[2]),W,round(W*.63));s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA';s.view_settings.exposure=.3
s.world.use_nodes=True;bg=s.world.node_tree.nodes['Background'];bg.inputs[0].default_value=(.55,.62,.7,1);bg.inputs[1].default_value=.55
X=lambda x:(x-200)/100;Y=lambda y:(126-y)/100
def shape(name,loops,z,ext,bev,m):
    c=bpy.data.curves.new(name,'CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=ext;c.bevel_depth=bev;c.bevel_resolution=4
    for L in loops:
        q=c.splines.new('POLY');q.points.add(len(L)-1);q.use_cyclic_u=True
        for p,(x,y) in zip(q.points,L):p.co=(X(x),Y(y),0,1)
    o=bpy.data.objects.new(name,c);bpy.context.collection.objects.link(o);o.location=(0,0,z);c.materials.append(m);return o
def rr(x0,y0,x1,y1,r,n=10):
    P=[]
    for cx,cy,a in((x1-r,y0+r,-90),(x1-r,y1-r,0),(x0+r,y1-r,90),(x0+r,y0+r,180)):
        for i in range(n+1):t=math.radians(a+90*i/n);P.append((cx+r*math.cos(t),cy+r*math.sin(t)))
    return P
circ=lambda x,y,r,n=64:[(x+r*math.cos(i/n*2*math.pi),y+r*math.sin(i/n*2*math.pi)) for i in range(n)]
P=noise_rough(mat('shell',color=(.030,.026,.024),coat=.25,coatr=.25),.32,.6,5,10,.5,bump=.12,bscale=60)
paper=noise_rough(mat('paper',color=(.80,.71,.52),rough=.9),.8,.95,3,8,.4,bump=.25,bscale=34);n,l,b=nodes(paper);t=n.new('ShaderNodeTexCoord');x=n.new('ShaderNodeTexNoise');x.inputs['Scale'].default_value=1.4;x.inputs['Detail'].default_value=12;r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.3;r.color_ramp.elements[0].color=(.60,.47,.28,1);r.color_ramp.elements[1].position=.62;r.color_ramp.elements[1].color=(.83,.75,.57,1);l.new(t.outputs['Object'],x.inputs[0]);l.new(x.outputs[0],r.inputs[0]);l.new(r.outputs[0],b.inputs['Base Color'])
steel=noise_rough(mat('st',color=(.55,.54,.52),metal=1.),.2,.45);dark=mat('dk',color=(.004,.004,.004),rough=.9)
part=sys.argv[3]
if part=='shell':
    win=rr(86,88,314,172,42,18);slot=rr(150,96,250,164,8)
    shape('a',[rr(4,4,396,248,15),slot,circ(134,130,17.5),circ(266,130,17.5)],0,.16,.022,P)
    shape('bev',[win,rr(91,93,309,167,37,18)],.183,.004,.006,P)
    # the paper label sits a hair above, with the window cut out of it
    shape('lab',[rr(22,18,378,184,5),win],.186,.0015,.0012,paper)
    shape('foot',[[(90,248),(107,199),(293,199),(310,248)],circ(136,226,7),circ(264,226,7),rr(166,221,178,233,1),rr(222,221,234,233,1)],.20,.03,.014,P)
    for i in range(9):shape('g%d'%i,[rr(28+i*4.6,196,29.8+i*4.6,240,.8)],.184,.004,.003,P);shape('h%d'%i,[rr(333+i*4.6,196,334.8+i*4.6,240,.8)],.184,.004,.003,P)
    for a,c in((14,12),(386,12),(14,240),(386,240),(200,210)):
        z=.235 if c==210 else .186
        o=shape('sc',[circ(a,c,4.6,32)],z,.004,.006,steel);shape('sx',[rr(a-3.4,c-.55,a+3.4,c+.55,.3)],z+.012,.0005,0,dark);shape('sy',[rr(a-.55,c-3.4,a+.55,c+3.4,.3)],z+.012,.0005,0,dark)
else:
    w=noise_rough(mat('hub',color=(.78,.74,.66),coat=.4,coatr=.2),.25,.45);T=[]
    for i in range(6):
        a=i*60;T+=[(200+r*math.cos(math.radians(a+d)),126+r*math.sin(math.radians(a+d))) for d,r in((0,72),(9,72),(11,48),(19,48),(21,72),(30,72),(40,72),(50,72))]
    shape('h',[circ(200,126,112,128),T],0,.14,.03,w);shape('h2',[circ(200,126,112,128),circ(200,126,92,128)],.17,.02,.02,w)
area((-3.2,3.0,3.6),(0,0,0),1.5,190,(1,.82,.60));area((3.5,1.5,4),(0,0,0),3,45,(.7,.85,1));area((0,-4,2.2),(0,0,0),2.5,30,(1,.9,.8))
o=cam((0,0,9),(0,0,0),50,22);o.data.type='ORTHO';o.data.ortho_scale=4.;o.data.dof.use_dof=False;o.rotation_euler=(0,0,0);shoot(os.path.abspath('f/cass_%s.png'%part))

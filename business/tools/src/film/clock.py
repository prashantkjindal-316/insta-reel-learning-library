# the press photo on the sample front page: an old station clock on a peeling wall
import sys
sys.argv=['lane.py','1','40','1000','lit','thing'];src=open('lane.py').read();exec(compile(src[:src.index('\nmark(wall,mkwall)')],'lane.py','exec'))
s.render.film_transparent=False;s.render.resolution_x=1000;s.render.resolution_y=640
w=mesh('w',[(-6,1,-4),(6,1,-4),(6,1,4),(-6,1,4)],[(0,1,2,3)],False);setmat(w,plaster('pw',(.35,.33,.28),(.5,.47,.4),(.62,.58,.5),(.12,.08,.06),.9))
g=E(loc=(.25,.75,0),rot=(math.pi/2,0,.0));ir=worn('ir',(.03,.03,.03),amt=.7)
L([(0,-.2),(1.02,-.2),(1.10,-.12),(1.12,.0),(1.10,.10),(1.0,.14),(.96,.10),(.94,.02)],ir,g,N=96);L([(0,0),(.95,0),(.95,.005),(0,.02)],noise_rough(mat('fc',color=(.78,.73,.60),coat=.3),.2,.5),g,loc=(0,0,.03),N=96)
bk=mat('bk',color=(.01,.01,.01),rough=.5)
for i in range(60):
    a=i/60*2*math.pi;b=box(.028 if i%5==0 else .008,.10 if i%5==0 else .05,.004,bk,g,(.86*math.sin(a),.86*math.cos(a),.05),(0,0,-a),r=.001)
R_='XII I II III IIII V VI VII VIII IX X XI'.split()
for i,t in enumerate(R_):
    a=i/12*2*math.pi;o=text(t,F+'rozha-one-latin-400.woff2' if 0 else 'rozha.ttf',.19,bk,.002,(.68*math.sin(a),.68*math.cos(a),.052),(0,0,-a));o.parent=g
def hand(l,w,a,z):
    o=mesh('h',[(-w,-.16,0),(w,-.16,0),(w*.9,l*.7,0),(w*2.4,l*.76,0),(0,l,0),(-w*2.4,l*.76,0),(-w*.9,l*.7,0)],[(0,1,2,3,4,5,6)],False);m=o.modifiers.new('s','SOLIDIFY');m.thickness=.012;setmat(o,bk);o.parent=g;o.location=(0,0,z);o.rotation_euler=(0,0,-a)
hand(.52,.024,math.radians(215),.075);hand(.80,.016,math.radians(60),.092);L([(0,.05),(.05,.05),(.05,.105),(0,.115)],M['brass'],g)
C([(.25,.9,1.0),(.25,.7,1.35),(.25,.95,1.7)],.05,ir,None);C([(-2.2,.98,1.4),(-.9,.96,1.25),(-.2,.9,1.05)],.02,ir,None)
sd=bpy.data.lights.new('sun','SUN');sd.energy=6;sd.angle=.01;q=bpy.data.objects.new('sun',sd);bpy.context.collection.objects.link(q);q.rotation_euler=(math.radians(52),0,math.radians(-52));area((0,-4,2),(0,0,0),3,60)
cam((-1.0,-4.4,-1.2),(-.25,.7,.05),50,8);shoot(os.path.abspath('g_clock.png'))

import sys,os
import phone
from phone import *
phone.MODE='wide';s,D=phone.build(18,1600,1000)
for o in bpy.data.objects:
    if o.type in('MESH','CURVE','FONT') and not o.name.startswith('counter'):o.hide_render=True
o=cam((0,-1.2,6),(0,-1.2,0),40,8);o.rotation_euler=(0,0,0)
for a in(area((-2.5,1.4,2.2),(0,-1.2,0),1.2,90,(1,.55,.22)),area((3.2,-2.6,2.4),(0,-1.2,0),1.4,45,(.2,.75,.7))):a.visible_glossy=False
for o in bpy.data.objects:
    if o.type=='LIGHT':o.visible_glossy=False
shoot(os.path.abspath('f/counter.png'))

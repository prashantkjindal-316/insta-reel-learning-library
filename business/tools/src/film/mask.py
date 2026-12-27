import sys,os
import phone
from phone import *
for m in ('wide','tall'):
    phone.MODE=m;W=(800,450) if m=='wide' else (400,666);s,D=phone.build(10,*W);s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA'
    for o in bpy.data.objects:
        if o.name.split('.')[0] in('d','l','far'):o.hide_render=True
    for n,t in(('m0',0),('m1',1)):pose(D,t);shoot(os.path.abspath('f/%s_%s.png'%(m,n)))

import bpy,math,random,sys,os
from mathutils import Vector,Matrix,Euler
import numpy as np
F='/home/user/insta-reel-learning-library/business/tools/fonts/'
def reset(eng_samples=48,w=1280,h=720):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    import addon_utils
    addon_utils.enable('cycles',default_set=True)
    s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.samples=eng_samples;c.use_adaptive_sampling=True;c.adaptive_threshold=.03
    c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=8;c.transmission_bounces=6;c.glossy_bounces=4;c.diffuse_bounces=2;c.caustics_reflective=False;c.caustics_refractive=False;c.sample_clamp_indirect=6
    s.render.resolution_x=w;s.render.resolution_y=h;s.render.resolution_percentage=100;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.render.use_persistent_data=True
    w=bpy.data.worlds.new('w');s.world=w;return s
def mesh(name,v,f,smooth=True):
    m=bpy.data.meshes.new(name);m.from_pydata([tuple(map(float,p)) for p in v],[],f);m.validate();m.update()
    o=bpy.data.objects.new(name,m);bpy.context.collection.objects.link(o)
    if smooth:
        for p in m.polygons:p.use_smooth=True
    return o
def loft(name,rings,cap=True,closed=False):
    n=len(rings[0]);v=[p for r in rings for p in r];f=[];R=len(rings)
    for i in range(R-1+(1 if closed else 0)):
        for j in range(n):
            a=i*n+j;b=i*n+(j+1)%n;k=((i+1)%R)*n;f.append((a,b,k+(j+1)%n,k+j))
    if cap and not closed:
        f.append(tuple(range(n-1,-1,-1)));f.append(tuple(range((R-1)*n,R*n)))
    return mesh(name,v,f)
def sup(a,b,n,cx=0,cy=0,z=0,N=96):
    out=[]
    for i in range(N):
        t=i/N*2*math.pi;c,s=math.cos(t),math.sin(t);out.append((cx+a*math.copysign(abs(c)**(2/n),c),cy+b*math.copysign(abs(s)**(2/n),s),z))
    return out
def lathe(name,prof,N=64,cap=True):
    return loft(name,[[(r*math.cos(i/N*2*math.pi),r*math.sin(i/N*2*math.pi),z) for i in range(N)] for r,z in prof],cap)
def join(objs,name):
    c=bpy.context;[o.select_set(False) for o in c.scene.objects]
    for o in objs:o.select_set(True)
    c.view_layer.objects.active=objs[0]
    for o in objs:
        c.view_layer.objects.active=o
    c.view_layer.objects.active=objs[0];bpy.ops.object.join();objs[0].name=name;return objs[0]
def mold(o,vox=.014,it=8):
    m=o.modifiers.new('r','REMESH');m.mode='VOXEL';m.voxel_size=vox;m.use_smooth_shade=True
    s=o.modifiers.new('s','SMOOTH');s.iterations=it;s.factor=.5;return o
def mat(name,**k):
    m=bpy.data.materials.new(name);m.use_nodes=True;b=m.node_tree.nodes.get('Principled BSDF')
    for a,v in k.items():
        i=b.inputs[{'color':'Base Color','rough':'Roughness','metal':'Metallic','trans':'Transmission Weight','ior':'IOR','coat':'Coat Weight','coatr':'Coat Roughness','emit':'Emission Color','es':'Emission Strength','sss':'Subsurface Weight','spec':'Specular IOR Level','alpha':'Alpha'}[a]]
        i.default_value=(*v,1) if isinstance(v,tuple) and len(v)==3 else v
    return m
def nodes(m):return m.node_tree.nodes,m.node_tree.links,m.node_tree.nodes['Principled BSDF']
def noise_rough(m,lo,hi,scale=6,detail=8,dist=.4,bump=0,bscale=90):
    n,l,b=nodes(m);t=n.new('ShaderNodeTexCoord');x=n.new('ShaderNodeTexNoise');x.inputs['Scale'].default_value=scale;x.inputs['Detail'].default_value=detail;x.inputs['Distortion'].default_value=dist
    r=n.new('ShaderNodeMapRange');r.inputs['From Min'].default_value=.35;r.inputs['From Max'].default_value=.7;r.inputs['To Min'].default_value=lo;r.inputs['To Max'].default_value=hi;l.new(t.outputs['Object'],x.inputs['Vector']);l.new(x.outputs[0],r.inputs['Value']);l.new(r.outputs[0],b.inputs['Roughness'])
    if bump:
        y=n.new('ShaderNodeTexNoise');y.inputs['Scale'].default_value=bscale;y.inputs['Detail'].default_value=4;q=n.new('ShaderNodeBump');q.inputs['Strength'].default_value=bump;q.inputs['Distance'].default_value=.004;l.new(t.outputs['Object'],y.inputs['Vector']);l.new(y.outputs[0],q.inputs['Height']);l.new(q.outputs[0],b.inputs['Normal'])
    return m
def setmat(o,m):
    o.data.materials.clear();o.data.materials.append(m);return o
def curve(name,pts,r,m=None,cyc=False,res=5):
    c=bpy.data.curves.new(name,'CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=res;s=c.splines.new('POLY');s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts):p.co=(*q,1)
    s.use_smooth=True;s.use_cyclic_u=cyc;o=bpy.data.objects.new(name,c);bpy.context.collection.objects.link(o)
    if m:c.materials.append(m)
    return o
def text(t,font,size,m,ext=.0,loc=(0,0,0),rot=(0,0,0),bev=0):
    import tempfile
    c=bpy.data.curves.new('t','FONT');c.body=t;c.font=bpy.data.fonts.load(font);c.size=size;c.align_x='CENTER';c.align_y='CENTER';c.extrude=ext;c.bevel_depth=bev;o=bpy.data.objects.new('t',c);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=rot;c.materials.append(m);return o
def area(loc,look,size,power,col=(1,1,1),sy=None):
    d=bpy.data.lights.new('a','AREA');d.energy=power;d.color=col;d.size=size
    if sy:d.shape='RECTANGLE';d.size_y=sy
    o=bpy.data.objects.new('a',d);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
def cam(loc,look,lens=85,f=2.2,focus=None):
    d=bpy.data.cameras.new('c');d.lens=lens;d.dof.use_dof=True;d.dof.aperture_fstop=f;d.dof.aperture_blades=9;d.dof.focus_distance=(Vector(focus or look)-Vector(loc)).length
    o=bpy.data.objects.new('c',d);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler();bpy.context.scene.camera=o;return o
def shoot(path,anim=False):
    s=bpy.context.scene;s.render.filepath=path;s.render.image_settings.file_format='PNG';bpy.ops.render.render(write_still=True)

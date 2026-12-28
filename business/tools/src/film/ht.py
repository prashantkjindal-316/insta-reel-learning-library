# newsprint dots at 45 degrees
from PIL import Image,ImageOps;import numpy as np
im=ImageOps.autocontrast(ImageOps.grayscale(Image.open('g_clock.png').convert('RGB')),cutoff=1).resize((1544,988));a=(np.asarray(im)/255.)**.85;h,w=a.shape;y,x=np.mgrid[0:h,0:w];p=8.;u=(x+y)/p*np.pi/1.414;v=(x-y)/p*np.pi/1.414
d=(np.cos(u)*np.cos(v)+1)/2;o=np.clip((a-d*.92-.02)*5+.5,0,1)[...,None];c=np.array([26,22,17])*(1-o)+np.array([233,228,216])*o;Image.fromarray(c.astype('uint8')).save('g_ht.png')

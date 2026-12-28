# Each stretch of wall is lit on its own, so the edges don't quite agree. Meet halfway: a soft gain near each edge, row by row.
import os,numpy as np
from PIL import Image,ImageFilter
T='/home/user/insta-reel-learning-library/business/tools/film/lane/'
n=8 if os.path.exists('g/7_wall_dusk.png') else 7
A=[np.asarray(Image.open('g/%d_wall_dusk.png'%i).convert('RGBA')).astype('f4') for i in range(n)]
def col(a,right):
    s=a[:,-14:] if right else a[:,:14];m=s[...,:3].mean(1)
    k=np.exp(-np.linspace(-2.5,2.5,121)**2);k/=k.sum();return np.stack([np.convolve(np.pad(m[:,c],60,'edge'),k,'valid') for c in range(3)],1)+4
E=[(col(a,0),col(a,1)) for a in A];W=A[0].shape[1];x=np.arange(W)/W;r=lambda u:np.clip(1-u/.24,0,1)**2*(3-2*np.clip(1-u/.24,0,1))
for i,a in enumerate(A):
    g=np.ones((a.shape[0],W,3),'f4')
    if i:g*=1+((((E[i-1][1]+E[i][0])/2)/E[i][0])-1)[:,None]*r(x)[None,:,None]
    if i<n-1:g*=1+((((E[i][1]+E[i+1][0])/2)/E[i][1])-1)[:,None]*r(1-x)[None,:,None]
    o=a.copy();o[...,:3]=np.clip(a[...,:3]*g,0,255);im=Image.fromarray(o.astype('u1'),'RGBA');im=im.convert('RGB') if i==0 else im;im.save(T+'%d_wall_dusk.webp'%i,quality=78,alpha_quality=90,method=6)
print('ok',n)

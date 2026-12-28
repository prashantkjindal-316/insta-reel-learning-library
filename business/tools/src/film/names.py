# The painted names. One render of the wall in plain cream gives the real lamp light, and each name is cut out of it. So the paint can change language and still sit in the same light.
import os,sys
import numpy as np
from PIL import Image,ImageFilter
T='/home/user/insta-reel-learning-library/business/tools/film/lane/' if len(sys.argv)<2 else sys.argv[1]
R=np.random.default_rng(3)
def noise(w,h):
    a=np.zeros((h,w));k=1.
    for c in(28,14,7,3.5,1.8):
        a+=k*np.asarray(Image.fromarray(R.random((int(h/c)+3,int(w/c)+3)).astype('f4')).resize((w,h),3));k*=.62
    a-=a.min();return a/a.max()
for m in('lit','dusk'):
    C=np.asarray(Image.open('g/cream_%s.png'%m).convert('RGB')).astype('f4')/255;H=C.shape[0];u=H/3.4
    for i in range(8):
        w,h,z=(1.95,1.17,2.28) if i==0 else (1.42,.426,2.80);w=round(w*u);h=round(h*u);x=round(C.shape[1]/2-w/2);y=round((3.4-z)*u-h/2);L=C[y:y+h,x:x+w]
        for l,k in(('en','e'),('hi','n')):
            t=np.asarray(Image.open('tx/g_%s%d.png'%(k,i)).convert('RGBA').resize((w,h),1)).astype('f4')/255;n=noise(w,h)
            col=np.clip(L*(t[...,:3]/np.array([.98,.94,.82]))**1.15*(.94+.12*n[...,None]),0,1);a=t[...,3]*np.clip((n-.17)/.05,0,1)*.96
            Image.fromarray((np.dstack([col,a])*255).astype('u1'),'RGBA').save(T+'n%d_%s_%s.webp'%(i,l,m),quality=84,alpha_quality=88,method=6)
    for i in range(8):
        w,h,z=(1.95,1.17,2.28) if i==0 else (1.42,.426,2.80)
print(sum(os.path.getsize(T+f) for f in os.listdir(T) if f[0]=='n')//1000,'KB', 'n0',[(1-1.95/3)/2*100,(3.4-2.28-.585)/3.4*100,65],'n',[(1-1.42/3)/2*100,(3.4-2.8-.213)/3.4*100,142/3])

import os,glob
from PIL import Image
T='/home/user/insta-reel-learning-library/business/tools/film/trunk/'
for k,size in(('wide',(1440,810)),('tall',(800,1333))):
    src={os.path.basename(p)[:-4]:p for p in glob.glob('fk/%s/o*.png'%k)}
    for n,p in(('o00','k_%s_0.png'%k),('o39','k_%s_1.png'%k)):src.setdefault(n,p)
    for n,p in src.items():
        im=Image.open(p).convert('RGB');im=im if im.size==size else im.resize(size,Image.LANCZOS);im.save(T+k+'/'+n+'.webp',quality=84 if n in('o00','o39') else 72,method=6)
    print(k,len(src),sum(os.path.getsize(f) for f in glob.glob(T+k+'/*.webp'))//1000,'KB')

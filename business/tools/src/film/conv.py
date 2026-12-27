import os,glob,sys
from PIL import Image
T='/home/user/insta-reel-learning-library/business/tools/film/phone/'
for k,size in(('wide',(1600,900)),('tall',(800,1333))):
    os.makedirs(T+k,exist_ok=True)
    src={os.path.basename(p)[:-4]:p for p in glob.glob('f/%s/*.png'%k)}
    for n,p in(('l00','p_%s_0.png'%k),('l35','p_%s_1.png'%k)):
        if n not in src and os.path.exists(p):src[n]=p
    for n,p in src.items():
        try:Image.open(p).convert('RGB').resize(size,Image.LANCZOS).save(T+k+'/'+n+'.webp',quality=86 if n in('l00','l35') else 74,method=6)
        except Exception as e:print(n,e)
    for n in('m0','m1'):
        a=Image.open('f/%s_%s.png'%(k,n)).split()[-1];z=Image.new('L',a.size,0);Image.merge('RGBA',(z,z,z,a)).save(T+k+'/'+n+'.webp',quality=60,method=6)

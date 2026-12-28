# covers: h/<k>_<wide|tall>.png to tools/film/cover
import os,sys
from PIL import Image
T='/home/user/insta-reel-learning-library/business/tools/film/cover/';os.makedirs(T,exist_ok=True)
for k in(1,2,3,5):
    for f in('wide','tall'):
        for d in('h','ht'):
            p='%s/%d_%s.png'%(d,k,f)
            if os.path.exists(p):Image.open(p).convert('RGB').save(T+'%d_%s.webp'%(k,f),quality=80,method=6);print(p,os.path.getsize(T+'%d_%s.webp'%(k,f))//1000);break

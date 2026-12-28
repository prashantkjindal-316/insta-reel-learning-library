import os
from PIL import Image
T='/home/user/insta-reel-learning-library/business/tools/film/dawn/';tot=0
for k in('wide','tall'):
    os.makedirs(T+k,exist_ok=True)
    for i in range(30):
        for d in('fd','fdt2'):
            p='%s/%s/d%02d.png'%(d,k,i)
            if os.path.exists(p):
                q=T+'%s/d%02d.webp'%(k,i);Image.open(p).convert('RGB').save(q,quality=70 if i<29 else 80,method=6);tot+=os.path.getsize(q);break
print(tot//1000,'KB')

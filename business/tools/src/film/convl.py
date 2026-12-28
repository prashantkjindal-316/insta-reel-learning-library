import os,glob
from PIL import Image
T='/home/user/insta-reel-learning-library/business/tools/film/lane/';os.makedirs(T,exist_ok=True);n=0
for p in sorted(glob.glob('g/[0-7]_*_*.png')):
    b=os.path.basename(p)[:-4]
    if '_all_' in b:continue
    im=Image.open(p.replace('g/','g2/') if os.path.exists(p.replace('g/','g2/')) else p);im=im.convert('RGB') if b.startswith('0_') else im;im.save(T+b+'.webp',quality=76 if 'wall' in b else 82,alpha_quality=90,method=6);n+=1
print(n,sum(os.path.getsize(f) for f in glob.glob(T+'*'))//1000,'KB')

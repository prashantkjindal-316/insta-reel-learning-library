import glob,os
from PIL import Image
T='/home/user/insta-reel-learning-library/business/tools/film/desk/'
src={os.path.basename(p):p for d in('df','dg') for p in sorted(glob.glob(d+'/*.png'))}
for n,p in src.items():Image.open(p).convert('RGB').resize((400,400),3).save(T+n[:-4]+'.webp',quality=82,method=6)
print(len(src),sum(p.startswith('dg') for p in src.values()),'final',sum(os.path.getsize(f) for f in glob.glob(T+'*'))//1000,'KB')

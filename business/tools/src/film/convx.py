import os,glob
from PIL import Image
T='/home/user/insta-reel-learning-library/business/tools/film/'
for p in glob.glob('f/t_*.png'):
    im=Image.open(p).convert('RGB');im.save(T+'things/'+os.path.basename(p)[2:-4]+'.webp',quality=80,method=6)
for n in('wall','floor'):
    if os.path.exists('f/%s.png'%n):Image.open('f/%s.png'%n).convert('RGB').save(T+n+'.webp',quality=70,method=6)
if os.path.exists('f/counter.png'):Image.open('f/counter.png').convert('RGB').save(T+'phone/counter.webp',quality=70,method=6)
Image.open('f/cass_shell.png').save(T+'cass.webp',quality=84,method=6);h=Image.open('f/cass_hub.png');h.save(T+'hub.webp',quality=84,method=6)
print({os.path.basename(f):os.path.getsize(f)//1000 for f in glob.glob(T+'*.webp')+glob.glob(T+'things/*')})

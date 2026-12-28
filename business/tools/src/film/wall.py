import sys,os,subprocess
if len(sys.argv)<2:
    for a in('wall','floor'):subprocess.run([sys.executable,'wall.py',a])
    subprocess.run([sys.executable,'counter.py']);subprocess.run([sys.executable,'cass.py','1000','48','shell']);subprocess.run([sys.executable,'cass.py','360','48','hub']);sys.exit()
import trunk
from trunk import *
s=reset(20,1600,1000);M=mats();room(s,M)
if sys.argv[1]=='wall':cam((0,-4.6,1.9),(0,0,1.7),42,4)
else:
    o=cam((.4,-1.0,7.5),(.4,-1.0001,0),50,4);o.rotation_euler=(0,0,0)
shoot(os.path.abspath('f/%s.png'%sys.argv[1]))

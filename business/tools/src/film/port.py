import sys,os,time
import trunk
from trunk import *
k=sys.argv[1];n=int(sys.argv[2]);W=int(sys.argv[3])
s=reset(n,W,W//2);M=mats();room(s,M);o=E(loc=(0,0,0),rot=(0,0,dict(radio=.12,school=.1,seekh=-.2,ghar=0).get(k,0)));MAKE[k](M,o)
z,f=dict(bachpan=(.42,60),ghar=(.55,62),school=(.30,78),radio=(.42,66),kaam=(.45,68),shaadi=(.22,96),hum=(.24,92),seekh=(.14,96))[k]
hi=dict(school=1.7,seekh=2.6,shaadi=1.5,hum=1.5).get(k,1.25);d=4.6;fr=2*d*36/f/2
cam((-fr*.22-.35,-d,hi),(-fr*.215,0,z+fr*.02),f,2.0,(0,-.1,z));t=time.time();shoot(os.path.abspath('f/t_%s.png'%k));print(k,'took',round(time.time()-t))

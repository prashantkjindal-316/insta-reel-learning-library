import json
T='/home/user/insta-reel-learning-library/business/tools/film/trunk/pts.js'
o={}
for m in('wide','tall'):
    j=json.load(open('/tmp/claude-0/s/190515381116/scratchpad/bl/fk/%s.json'%m));o[m]={'plate':[[[round(v,4) for v in p] for p in f] for f in j['plate']],'spots':j['spots']}
open(T,'w').write('/* where the camera saw the name plate, frame by frame, and each thing in the last frame */\nwindow.TRUNK_PTS='+json.dumps(o,separators=(',',':'))+';\n')

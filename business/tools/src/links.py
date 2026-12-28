# Builds one folder per tool, so each can be opened as its own private page on claude.ai.
# python links.py <out folder> <links.json with {tool: url}>
import json,os,re,shutil,sys
T=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));O=sys.argv[1];U=json.load(open(sys.argv[2])) if len(sys.argv)>2 and os.path.exists(sys.argv[2]) else {}
JS=dict(index=['lane.js'],biodata=['cover.js'],formphoto=['cover.js'],practice=['cover.js'],jobs=['cover.js','jobs-data.js','jobs-feeds.js'],kahani=['kahani-questions.js','sandook-film.js'],phone=['film.js','phone-calls.js'],chai=['chai.js','dawn.js'])
FILM=dict(index=['lane'],biodata=['cover/1_'],formphoto=['cover/2_'],practice=['cover/3_','desk'],jobs=['cover/5_'],kahani=['trunk','things','floor','cass','hub'],phone=['phone'],chai=['dawn'])
for n in JS:
    d=os.path.join(O,n);os.makedirs(d,exist_ok=True);h=open(f'{T}/{n}.html').read();js={f:open(f'{T}/{f}').read() for f in JS[n]+['hindi.js']};css=open(T+'/cover.css').read() if 'cover.css' in h else ''
    def link(s):
        for k,u in U.items():s=re.sub(r'href="%s\.html"'%k,f'href="{u}" target="_blank" rel="noopener"',s)
        return s
    open(d+'/index.html','w').write(link(h))
    if css:open(d+'/cover.css','w').write(css)
    for f,s in js.items():open(d+'/'+f,'w').write(s)
    for f in set(re.findall(r'fonts/([\w.-]+\.woff2)',h+css+''.join(js.values()))):os.makedirs(d+'/fonts',exist_ok=True);shutil.copy(f'{T}/fonts/{f}',d+'/fonts/'+f)
    for r,_,fs in os.walk(T+'/film'):
        for f in fs:
            p=os.path.relpath(os.path.join(r,f),T+'/film')
            if any(p.startswith(x) for x in FILM[n]):os.makedirs(os.path.dirname(f'{d}/film/{p}'),exist_ok=True);shutil.copy(os.path.join(r,f),f'{d}/film/{p}')

# Builds one folder per tool, so each can be opened as its own private page on claude.ai.
# The page itself stays small. Fonts, scripts and pictures sit beside it and only load when they are needed.
# python links.py <out folder> <links.json with {tool: url}>
import json,os,re,shutil,sys
T=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));O=sys.argv[1];U=json.load(open(sys.argv[2])) if len(sys.argv)>2 and os.path.exists(sys.argv[2]) else {}
ALL=['index','biodata','formphoto','practice','jobs','kahani','phone','chai']
# pictures whose names are put together while the page runs
FILM=dict(index=['lane'],formphoto=['cover/2_'],practice=['cover/3_','desk'],jobs=['cover/5_'],kahani=['trunk','things','floor','cass','hub'],phone=['phone'],chai=['dawn'])
def link(s):
    for k,u in U.items():s=re.sub(r'href="%s\.html"'%k,f'href="{u}" target="_blank" rel="noopener"',s)
    return s
for n in ALL:
    d=os.path.join(O,n);shutil.rmtree(d,ignore_errors=True);os.makedirs(d);todo=[n+'.html'];done=set()
    while todo:
        f=todo.pop()
        if f in done or not os.path.isfile(f'{T}/{f}'):continue
        done.add(f);out=f'{d}/'+('index.html' if f==n+'.html' else f);os.makedirs(os.path.dirname(out),exist_ok=True)
        if f.endswith(('.html','.js','.css')):
            t=link(open(f'{T}/{f}').read());open(out,'w').write(t)
            todo+=re.findall(r'(?:film|fonts)/[\w./-]+\.(?:webp|woff2|json|glb)',t)+re.findall(r'["\']([\w-]+\.(?:js|css))["\']',t)
        else:shutil.copy(f'{T}/{f}',out)
    for r,_,fs in os.walk(T+'/film'):
        for f in fs:
            p=os.path.relpath(os.path.join(r,f),T)
            if any(p.startswith('film/'+x) for x in FILM.get(n,[])) and p not in done:done.add(p);out=f'{d}/{p}';os.makedirs(os.path.dirname(out),exist_ok=True);shutil.copy(f'{T}/{p}',out)
    print(n,len(done),'files, page',os.path.getsize(d+'/index.html')//1024,'KB, all',sum(os.path.getsize(os.path.join(r,f)) for r,_,fs in os.walk(d) for f in fs)//1024,'KB')

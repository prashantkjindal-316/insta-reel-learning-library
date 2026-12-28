# Fonts, scripts and fixed pictures are packed into the page. Only film frames stay as files.
# Builds one folder per tool, so each can be opened as its own private page on claude.ai.
# python links.py <out folder> <links.json with {tool: url}>
import base64,json,os,re,shutil,sys
T=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));O=sys.argv[1];U=json.load(open(sys.argv[2])) if len(sys.argv)>2 and os.path.exists(sys.argv[2]) else {}
JS=dict(index=['lane.js'],biodata=['cover.js'],formphoto=['cover.js'],practice=['cover.js'],jobs=['cover.js','jobs-data.js','jobs-feeds.js'],kahani=['kahani-questions.js','sandook-film.js'],phone=['film.js','phone-calls.js'],chai=['chai.js','dawn.js'])
FILM=dict(index=['lane'],biodata=['cover/1_'],formphoto=['cover/2_'],practice=['cover/3_','desk'],jobs=['cover/5_'],kahani=['trunk','things','floor','cass','hub'],phone=['phone'],chai=['dawn'])
for n in JS:
    d=os.path.join(O,n);os.makedirs(d,exist_ok=True);h=open(f'{T}/{n}.html').read();js={f:open(f'{T}/{f}').read() for f in JS[n]+['hindi.js']};css=open(T+'/cover.css').read() if 'cover.css' in h else ''
    def link(s):
        for k,u in U.items():s=re.sub(r'href="%s\.html"'%k,f'href="{u}" target="_blank" rel="noopener"',s)
        return s
    def data(p):return 'data:%s;base64,'%{'woff2':'font/woff2','webp':'image/webp'}[p.rsplit('.',1)[1]]+base64.b64encode(open(f'{T}/{p}','rb').read()).decode()
    h=link(h).replace('<link rel="stylesheet" href="cover.css">','<style>'+css+'</style>')
    h=re.sub(r'<script src="([\w./-]+\.js)"></script>',lambda m:'<script>'+open(f'{T}/{m[1]}').read().replace('</script','<\\/script')+'</script>',h)
    done=set();h=re.sub(r'((?:src|srcset|href)="|url\(["\']?)((?:film|fonts)/[\w./-]+\.(?:webp|woff2))',lambda m:(done.add(m[2]),m[1]+data(m[2]))[1],h).replace("font-src 'self' file:","font-src 'self' data: file:")
    open(d+'/index.html','w').write(h);rest=re.sub(r'data:[\w/]+;base64,[\w+/=]+','',h)
    for j in re.findall(r'<script[^>]* src="([\w./-]+\.js)"',h):os.makedirs(os.path.dirname(d+'/'+j),exist_ok=True);shutil.copy(f'{T}/{j}',d+'/'+j)
    for r,_,fs in os.walk(T+'/film'):
        for f in sorted(fs):
            p=os.path.relpath(os.path.join(r,f),T+'/film')
            if any(p.startswith(x) for x in FILM[n]) and p.endswith('.webp') and (n in('practice','kahani','phone','chai') and ('film/'+p not in done or 'film/'+p in rest or n!='practice')):os.makedirs(os.path.dirname(f'{d}/film/{p}'),exist_ok=True);shutil.copy(os.path.join(r,f),f'{d}/film/{p}')

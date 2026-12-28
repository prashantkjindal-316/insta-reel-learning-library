// The pages promise that nothing is sent away. This checks the promise. Run: node business/tests/privacy.test.js
const {chromium}=require('playwright'),path=require('path'),assert=require('assert'),fs=require('fs'),http=require('http');
const root=path.resolve(__dirname,'../tools'),TYPE={'.html':'text/html','.woff2':'font/woff2','.js':'text/javascript','.txt':'text/plain','.css':'text/css','.webp':'image/webp'};
(async()=>{
 const hits=[],srv=http.createServer((q,r)=>{hits.push(q.method+' '+q.url);const f=path.join(root,path.normalize(q.url.split('?')[0]));if(!f.startsWith(root)||!fs.existsSync(f)||fs.statSync(f).isDirectory()){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':TYPE[path.extname(f)]||'application/octet-stream'});r.end(fs.readFileSync(f))});
 await new Promise(r=>srv.listen(0,'127.0.0.1',r));const at='http://127.0.0.1:'+srv.address().port+'/',b=await chromium.launch();
 for(const n of['index','jobs','biodata','formphoto','practice','kahani','phone','chai'])for(const base of['file://'+root+'/',at]){
  for(const c of b.contexts())await c.close(); // one page at a time, so finished pages don't keep animating behind this one
  const p=await(await b.newContext()).newPage(),out=[],errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('request',r=>{const u=r.url();if(!u.startsWith(base)&&!/^(data|blob):/.test(u))out.push(u)});
  await p.goto(base+n+'.html');await p.evaluate(()=>document.fonts.load('400 20px Mukta','Aनाम').then(()=>document.fonts.ready));await p.waitForTimeout(300);
  assert.deepEqual(out,[],n+' called outside');assert.deepEqual(errs,[]);
  // our own copies of the letters really load
  assert(await p.evaluate(()=>[...document.fonts].some(f=>f.family.replace(/"/g,'')==='Mukta'&&f.status==='loaded')),n+' letters did not load from '+base);
  if(n==='index'||n==='jobs'){const got=await p.evaluate(u=>fetch(u+'leak-fetch',{method:'POST',body:'x',mode:'no-cors'}).then(()=>'sent',()=>'stopped'),at);assert.equal(got,'stopped');continue}
  // the note is there and opens
  await p.click('#priv summary');assert((await p.locator('#priv').innerText()).length>300);
  if(n==='practice')continue; // that one says openly that it sends your words to Claude
  // even a script that tries to send something away is stopped by the browser
  const got=await p.evaluate(async u=>{const o={};const t=(k,f)=>f().then(()=>o[k]='sent',()=>o[k]='stopped');
   await t('fetch',()=>fetch(u+'leak-fetch',{method:'POST',body:'x',mode:'no-cors'}));
   await t('xhr',()=>new Promise((y,j)=>{const x=new XMLHttpRequest();x.onload=y;x.onerror=j;x.open('POST',u+'leak-xhr');x.send('x')}));
   await t('image',()=>new Promise((y,j)=>{const i=new Image();i.onload=y;i.onerror=j;i.src=u.replace('127.0.0.1','localhost')+'leak-img?x'}));
   try{navigator.sendBeacon(u+'leak-beacon','x')}catch{}
   const f=document.createElement('form');f.action=u+'leak-form';f.method='post';document.body.append(f);f.submit();await new Promise(r=>setTimeout(r,300));return o},at);
  assert.deepEqual(got,{fetch:'stopped',xhr:'stopped',image:'stopped'});
 }
 assert.deepEqual(hits.filter(h=>h.includes('leak')),[],'something got out');
 // nothing typed is left behind in the browser
 for(const[n,id]of[['biodata','#f_name'],['formphoto','#w']]){const p=await(await b.newContext()).newPage();await p.goto(at+n+'.html');await p.fill(id,'321');await p.waitForTimeout(200);assert.equal(await p.evaluate(()=>localStorage.length+sessionStorage.length+document.cookie.length),0)}
 console.log('privacy: all checks passed');await b.close();srv.close()})().catch(e=>{console.error(e);process.exit(1)});

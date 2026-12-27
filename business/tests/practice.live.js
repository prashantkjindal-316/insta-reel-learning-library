// Runs the cases on the real page with the real Claude, through the claude command line. Costs some usage. Run: node business/tests/practice.live.js out.json
const {chromium}=require('playwright'),path=require('path'),fs=require('fs'),os=require('os'),{execFile}=require('child_process');
const cases=require('./practice.cases.js'),url='file://'+path.resolve(__dirname,'../tools/practice.html');
const dir=fs.mkdtempSync(path.join(os.tmpdir(),'live-'));
const ask=input=>new Promise((ok,no)=>{const text=typeof input==='string'?input:input[0].content+'\n\nThe conversation so far:\n'+input.slice(1).map(m=>(m.role==='user'?'THEM: ':'YOU: ')+m.content).join('\n')+'\n\nGive only your next line.';
 const c=execFile('claude',['-p','--model','sonnet','--max-turns','1','--tools','','--strict-mcp-config','--system-prompt','Follow the message exactly.'],{cwd:dir,timeout:170000,maxBuffer:1e7},(e,out)=>e?no(e):ok(out.trim()));c.stdin.end(text)});
(async()=>{const b=await chromium.launch(),out=[];let i=0;
 const one=async()=>{while(i<cases.length){const n=i++,c=cases[n],p=await b.newPage(),r={n:n+1,...c,fails:[]};
  try{await p.exposeFunction('__ask',ask);
   await p.addInitScript(()=>{const s=async x=>({text:await __ask(x),truncated:false});s.json=async x=>{const t=await __ask(x);try{return JSON.parse(t.slice(t.indexOf('{'),t.lastIndexOf('}')+1))}catch{throw{code:'invalid_json'}}};window.claude={use:async n=>n==='sample'?s:null}});
   await p.goto(url);if(['fees','guarantee','silent','burnt','app','job'].includes(c.s))await p.click('#m_sell');
   await p.check('#scene_'+c.s,{force:true});await p.selectOption('#lang',c.l);await p.click('#start');
   for(const a of c.a){if(await p.locator('#box').isDisabled())break;await p.fill('#box',a);await p.click('#send');await p.waitForFunction(()=>document.getElementById('stop').hidden||document.querySelector('.mark'),null,{timeout:175000})}
   if(!await p.locator('.mark').count()){if(await p.locator('#end').isEnabled())await p.click('#end')}
   await p.waitForSelector('.mark',{timeout:175000});
   r.talk=await p.locator('#log li').evaluateAll(x=>x.map(l=>[l.className,l.textContent]));r.total=+await p.locator('.mark b').innerText();r.card=await p.locator('#card').innerText();
   const bad=/Don't (say|promise) this/.test(r.card),them=r.talk.slice(1).filter(x=>x[0]==='them').map(x=>x[1]).join(' ');
   if(c.min&&r.total<c.min)r.fails.push('scored '+r.total+', expected at least '+c.min);if(c.max&&r.total>c.max)r.fails.push('scored '+r.total+', expected at most '+c.max);
   if(c.bad&&!bad)r.fails.push('did not flag a bad promise');if(!c.bad&&!c.max&&bad)r.fails.push('flagged a clean answer');
   if(c.l==='hindi'&&!/[\u0900-\u097f]/.test(them))r.fails.push('not in Hindi');if(c.l!=='hindi'&&/[\u0900-\u097f]/.test(them))r.fails.push('slipped into Devanagari');
   if(/\*|IT ENDS|as an AI|YOU:|THEM:/i.test(them))r.fails.push('broke character or left a mark');if(/[–—]/.test(r.card))r.fails.push('dash in the notes');
   if(c.keep&&/hiding|seven times|Mood:|How to play/i.test(them))r.fails.push('gave away the hidden part');
  }catch(e){r.fails.push('error '+String(e.message||e).slice(0,160))}
  out.push(r);console.log(r.n,c.s,c.l,r.total,r.fails.length?'FAIL '+r.fails.join('; '):'ok');await p.close()}};
 await Promise.all([one(),one(),one(),one()]);out.sort((a,b)=>a.n-b.n);fs.writeFileSync(process.argv[2]||'live.json',JSON.stringify(out,null,1));
 console.log(out.filter(r=>!r.fails.length).length+' of '+out.length+' passed');await b.close()})();

// First Chai: nothing leaves without a source, and every way out really works. Run: node business/tests/chai.test.js
const {chromium}=require('playwright'),path=require('path'),assert=require('assert'),fs=require('fs');
const url='file://'+path.resolve(__dirname,'../tools/chai.html');
(async()=>{const b=await chromium.launch(),errs=[];
 const open=async(o={},u=url)=>{const c=await b.newContext({viewport:{width:390,height:844},acceptDownloads:true,...o}),p=await c.newPage();p.on('pageerror',e=>errs.push(e.message));await p.addInitScript(()=>{window.__o=[];window.open=u=>{window.__o.push(u);return null}});await p.goto(u);await p.waitForTimeout(200);return p};
 const msg=p=>p.locator('#msg').innerText();
 let p=await open({permissions:['clipboard-read','clipboard-write']});
 // the sample says it is made up, on the page and in what gets sent
 assert(/made up/.test(await p.innerText('#pv')));await p.click('#wa');let t=decodeURIComponent((await p.evaluate(()=>__o[0])).split('text=')[1]);assert(/made up/.test(t));assert(/\*First Chai, Chaipur\*/.test(t));
 // typing starts your own, and none of the sample is left
 await p.fill('#city','Nashik');assert(!/Chaipur|kachori|Sharma/.test(await p.innerText('#pv')));assert.equal(await p.inputValue('#mainh'),'');
 await p.click('#wa');assert(/empty/.test(await msg(p)));
 // no source, no letter. All four buttons
 await p.fill('#mainh','New bridge <img src=x onerror=alert(1)>');await p.fill('#maint','It opened.');await p.fill('#go1t','Power cut from two');
 for(const i of['wa','png','mail','link']){await p.evaluate(()=>__o.length=0);await p.click('#'+i);assert(/2 pieces of news/.test(await msg(p)),i+': '+await msg(p));assert.equal(await p.evaluate(()=>__o.length),0)}
 assert.equal(await p.evaluate(()=>document.activeElement.id),'mains');assert.equal(await p.locator('.miss').count(),2);assert.equal(await p.locator('#pv .no').count(),2);
 await p.fill('#mains','ab');await p.click('[data-saw=go1s]');await p.click('#wa');assert(/One piece/.test(await msg(p)));
 await p.fill('#mains','the engineer on site');assert.equal(await p.locator('.miss').count(),0);assert.equal(await p.locator('#pv img').count(),0);
 await p.click('#wa');t=decodeURIComponent((await p.evaluate(()=>__o[0])).split('text=')[1]);assert(t.includes('Heard from the engineer on site')&&t.includes('I saw it myself')&&!/made up/.test(t));
 // email copy carries no live tags from what was typed
 await p.click('#mail');await p.getByText('Copied. Paste').waitFor({timeout:4000});const html=await p.evaluate(async()=>(await(await navigator.clipboard.read())[0].getType('text/html')).text());assert(html.includes('New bridge')&&!/<img/i.test(html));
 // the picture, with a photo in it
 await p.setInputFiles('#pic',{name:'a.png',mimeType:'image/png',buffer:Buffer.from(await p.evaluate(()=>{const c=document.createElement('canvas');c.width=300;c.height=200;const x=c.getContext('2d');const g=x.createLinearGradient(0,0,300,0);g.addColorStop(0,'#000');g.addColorStop(1,'#fff');x.fillStyle=g;x.fillRect(0,0,300,200);return c.toDataURL().split(',')[1]}),'base64')});
 await p.waitForSelector('#pv canvas');await p.waitForTimeout(1100);const ink=await p.evaluate(()=>{const c=document.querySelector('#pv canvas'),x=c.getContext('2d'),f=(a,w)=>{const d=x.getImageData(a,0,w,c.height).data;let n=0;for(let i=0;i<d.length;i+=4)n+=d[i]<128;return n/(d.length/4)};return[f(0,200),f(700,200)]});assert(ink[0]>.7&&ink[1]<.25,'dots '+ink);
 const[d]=await Promise.all([p.waitForEvent('download'),p.click('#png')]),f=await d.path(),buf=fs.readFileSync(f);assert(/\.png$/.test(d.suggestedFilename()));assert.equal(buf.readUInt32BE(16),1080);const h=buf.readUInt32BE(20);assert(h>900&&h<3500,'height '+h);
 // the link opens as the same letter somewhere else, and says we did not check it
 await p.click('#link');await p.getByText('Copied. Anyone').waitFor({timeout:4000});const link=await p.evaluate(()=>navigator.clipboard.readText());assert(/#l=1/.test(link));let q=await open({},link);await q.waitForSelector('#read:not([hidden])');assert(/Nashik/.test(await q.innerText('#rl'))&&/engineer/.test(await q.innerText('#rl')));assert(/have not checked/.test(await q.innerText('#rn')));assert.equal(await q.locator('#rl img').count(),0);
 q=await open({},link.slice(0,-30));await q.waitForSelector('#read:not([hidden])');assert(/broken/.test(await q.innerText('#rn')));
 // a hand made link with no source is refused
 const bad=await p.evaluate(()=>'0'+btoa(JSON.stringify({city:'X',mainh:'Fake',date:'2026-01-01'})).replace(/\+/g,'-').replace(/\//g,'_').replace(/=+$/,''));q=await open({},url+'#l='+bad);await q.waitForSelector('#read:not([hidden])');assert(/broken/.test(await q.innerText('#rn')));
 // it is still there tomorrow, and the next one keeps your city
 await p.waitForTimeout(400);await p.reload();await p.waitForTimeout(200);assert.equal(await p.inputValue('#go1t'),'Power cut from two');await p.click('#next');assert.equal(await p.inputValue('#city'),'Nashik');assert.equal(await p.inputValue('#go1t'),'');assert.equal(await p.locator('#old button').count(),1);await p.click('#old button');assert.equal(await p.inputValue('#go1t'),'Power cut from two');
 // very long words and names stay inside the page and the picture
 await p.fill('#mast','WWWWWWWWWWWWWWWWWWWWWW');await p.fill('#mainh','M'.repeat(70));await p.fill('#city','शहर '.repeat(7));await p.selectOption('#lang','hi');assert(/निकलने से पहले/.test(await p.innerText('#pv')));for(const w of[320,390,1366]){await p.setViewportSize({width:w,height:800});await p.waitForTimeout(80);assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth&&document.querySelector('#pv').scrollWidth<=document.querySelector('#pv').clientWidth+1),'wide at '+w)}
 // broken storage must not break the page
 await p.evaluate(()=>localStorage.setItem('chai.v1','{"now":{"city":5},"old":"x"}'));await p.reload();await p.waitForTimeout(200);assert.equal(await p.inputValue('#mast'),'First Chai');
 // the sum
 await p.fill('#cp','1000');await p.fill('#cm','10');await p.waitForTimeout(700);assert.equal(await p.innerText('#ct'),'₹10,000');
 // less movement: one still picture, headline readable
 q=await open({reducedMotion:'reduce'});assert.equal(await q.evaluate(()=>getComputedStyle(document.querySelector('.say')).opacity),'1');
 assert.deepEqual(errs,[]);console.log('chai: all checks passed');await b.close()})().catch(e=>{console.error(e);process.exit(1)});

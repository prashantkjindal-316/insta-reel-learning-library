// The Send button only ever sends the book you just saved. Run: node business/tests/kahani-send.test.js
const{chromium}=require('playwright'),path=require('path'),assert=require('assert');
const at='file://'+path.resolve(__dirname,'../tools/kahani.html');
(async()=>{const errs=[],b=await chromium.launch(),c=await b.newContext({viewport:{width:1100,height:760},reducedMotion:'reduce',acceptDownloads:true}),p=await c.newPage();p.on('pageerror',e=>errs.push(e.message));
 await p.addInitScript(()=>{window.__s=[];navigator.canShare=()=>true;navigator.share=async d=>{window.__s.push({text:d.text,name:d.files[0].name,body:await d.files[0].text()})}});
 await p.goto(at);await p.waitForSelector('#rack button');await p.waitForFunction(()=>!document.querySelector('#home').inert);
 const start=async w=>{await p.locator('#who label',{hasText:new RegExp('^'+w+'$')}).click();await p.click('#open')},go=async h=>{await p.evaluate(h=>location.hash=h,h);await p.waitForTimeout(250)},write=async(q,t)=>{await go(q);await p.waitForSelector('#one:not([hidden])');await p.fill('#txt',t);await p.waitForFunction(()=>/Kept/.test(document.querySelector('#saved').textContent))};
 const save=async()=>{await go('#kitaab');await Promise.all([p.waitForEvent('download'),p.locator('[data-do=keep]:visible').first().click()]);await p.waitForSelector('#send:not([hidden])')},shown=()=>p.locator('#send').isVisible();
 await start('Maa');await write('#q-radio-1','Maa ki baat');await go('#kitaab');assert(!await shown(),'nothing is saved yet');await save();await p.click('#send');await p.waitForFunction(()=>__s.length===1);let s=await p.evaluate(()=>__s[0]);assert(/Maa/.test(s.name)&&/Maa ki baat/.test(s.body));
 // a change after saving takes the button away, because the file is old now
 await write('#q-radio-2','Aur ek baat');await go('#kitaab');assert(!await shown(),'an old copy could still be sent');await save();
 // another person. Their page must not offer the first book, on screen or on paper
 await go('#sandook');await p.locator('[data-do=another]').first().evaluate(e=>e.click());await p.waitForTimeout(200);await start('Papa');await p.evaluate(()=>dispatchEvent(new Event('beforeprint')));assert(!/Maa ki baat/.test(await p.evaluate(()=>document.querySelector('#printbook').textContent)),'the printer still holds the first book');
 await write('#q-kaam-1','Papa ki baat');await go('#kitaab');assert(!await shown(),'the first book is offered under the second name');await save();await p.click('#send');await p.waitForFunction(()=>__s.length===2);s=await p.evaluate(()=>__s[1]);assert(/Papa/.test(s.name)&&/Papa/.test(s.text)&&/Papa ki baat/.test(s.body)&&!/Maa ki baat/.test(s.body));
 assert.deepEqual(errs,[]);console.log('kahani send: all checks passed');await b.close()})().catch(e=>{console.error(e);process.exit(1)});

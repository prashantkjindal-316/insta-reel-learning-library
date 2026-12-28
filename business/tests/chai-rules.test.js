// First Chai: the holes a careful reader found, one check each. Run: node business/tests/chai-rules.test.js
const {chromium}=require('playwright'),path=require('path'),assert=require('assert'),fs=require('fs');
const url='file://'+path.resolve(__dirname,'../tools/chai.html');
(async()=>{const b=await chromium.launch(),errs=[];
 const ctx=(o={})=>b.newContext({viewport:{width:1280,height:800},acceptDownloads:true,...o}),page=async(c,u=url)=>{const p=await c.newPage();p.on('pageerror',e=>errs.push(e.message));await p.addInitScript(()=>{window.__o=[];window.open=u=>{window.__o.push(u);return null}});await p.goto(u);await p.waitForTimeout(150);return p};
 const msg=p=>p.locator('#msg').innerText(),sent=async p=>decodeURIComponent((await p.evaluate(()=>__o[0]||'')).split('text=')[1]||''),kept=p=>p.evaluate(()=>JSON.parse(localStorage.getItem('chai.v1')));
 const photo=async p=>p.setInputFiles('#pic',{name:'a.png',mimeType:'image/png',buffer:Buffer.from(await p.evaluate(()=>{const c=document.createElement('canvas');c.width=300;c.height=200;const x=c.getContext('2d');x.fillStyle='#777';x.fillRect(0,0,300,200);return c.toDataURL().split(',')[1]}),'base64')});
 await Promise.all([
 (async()=>{const p=await page(await ctx()); // a photo is news too, and three dots are not a source
  await p.fill('#city','Nashik');await p.fill('#go1t','No water');for(const fake of['...','\u200b\u200b\u200b','ab','   ']){await p.fill('#go1s',fake);await p.click('#wa');assert(/nobody behind/.test(await msg(p)),'source '+JSON.stringify(fake))}
  assert.equal(await p.locator('.need').count(),1);await p.fill('#go1s','माँ');assert.equal(await p.locator('.need').count(),0);await photo(p);await p.waitForSelector('#pv canvas');await p.click('#png');assert(/nobody behind/.test(await msg(p)));assert.equal(await p.evaluate(()=>document.activeElement.id),'mains');
  // and the photo is still there after a reload, then leaves when it is taken out
  await p.fill('#mains','the ward office.');await p.waitForTimeout(400);await p.reload();await p.waitForSelector('#pv canvas');assert(/ward office\.$/m.test(await p.innerText('#pv')),'two full stops');await p.click('#nopic');await p.waitForTimeout(400);assert.equal((await kept(p)).pic,'')})(),
 (async()=>{const c=await ctx(),p=await page(c);await p.fill('#city','Nashik');await p.fill('#mainh','First');await p.waitForTimeout(400);const q=await page(c);assert.equal(await q.inputValue('#mainh'),'First'); // two tabs
  await p.click('#next');await p.fill('#mainh','Second');await p.waitForTimeout(500);assert.equal(await q.inputValue('#mainh'),'Second');await q.fill('#sky','Rain');await q.waitForTimeout(500);let s=await kept(q);assert.equal(s.now.mainh,'Second');assert.equal(s.now.sky,'Rain');assert.equal(s.old[0].mainh,'First');
  // both write in the same moment. Nothing is lost
  await Promise.all([p.evaluate(()=>{const e=document.querySelector('#mainh');e.value='From tab one';e.dispatchEvent(new Event('input',{bubbles:true}))}),q.evaluate(()=>{const e=document.querySelector('#mainh');e.value='From tab two';e.dispatchEvent(new Event('input',{bubbles:true}))})]);await p.waitForTimeout(700);s=JSON.stringify(await kept(p));assert(s.includes('From tab one')&&s.includes('From tab two')&&s.includes('"First"'),s.slice(0,600))})(),
 (async()=>{const p=await page(await ctx()); // changing the sample in the middle keeps the cursor there
  await p.evaluate(()=>{const e=document.querySelector('#mainh');e.focus();e.setSelectionRange(4,4)});await p.keyboard.type('old ');assert.equal(await p.inputValue('#mainh'),'The old bus stand clock runs again');
  // a draft with only the shop filled is still a draft
  await p.fill('#mainh','');await p.fill('#payn','Sharma Opticals');await p.click('#next');assert.equal(await p.locator('#old button').count(),1);await p.locator('#old button').focus();await p.keyboard.press('Enter');assert.equal(await p.inputValue('#payn'),'Sharma Opticals');assert.equal(await p.evaluate(()=>document.activeElement.id),'mainh');
  // the last words typed are kept even if you leave at once
  await p.fill('#mainh','Typed and gone');await p.goto('about:blank');await p.goto(url);assert.equal(await p.inputValue('#mainh'),'Typed and gone');
  // more than sixty letters, none dropped
  await p.evaluate(()=>{const s=JSON.parse(localStorage.getItem('chai.v1'));s.old=Array.from({length:75},(_,i)=>({...s.now,mainh:'Letter '+i}));localStorage.setItem('chai.v1',JSON.stringify(s))});await p.reload();await p.click('#next');await p.waitForTimeout(400);assert.equal((await kept(p)).old.length,76);await p.getByText('Show the older ones').click();assert.equal(await p.locator('#old button').count(),76)})(),
 (async()=>{const p=await page(await ctx()); // a Hindi letter reads as Hindi
  await p.selectOption('#lang','hi');assert.equal(await p.inputValue('#city'),'Chaipur');await p.fill('#city','नासिक');await p.fill('#mainh','सुबह पैदल चलिए');await p.click('[data-saw=mains]');await p.fill('#eatt','कचौरी');await p.fill('#eats','I ate there');await p.click('#wa');const t=await sent(p);assert(t.includes('मैंने ख़ुद देखा')&&t.includes('मैंने वहाँ खाया')&&!/I (saw|ate)|किसने बताया: मैंने/.test(t),t);
  await p.click('#hi');await p.fill('#eats','');await p.click('#wa');assert(/एक ख़बर के साथ/.test(await msg(p)),await msg(p));assert(/शब्द/.test(await p.innerText('#cnt')));assert.equal(await p.getAttribute('#mainh','placeholder'),'कुछ अच्छा, या जिसके बारे में लोग पूछेंगे');assert(/ज़रूरी/.test(await p.locator('.need').innerText()));await p.click('#hi');assert(/Something good/.test(await p.getAttribute('#mainh','placeholder')))})(),
 (async()=>{const c=await ctx(),p=await page(c); // storage somebody spoiled, and a page too tall to draw
  for(const bad of['{"now":1}','[]','7','{"now":{"city":5},"old":{"a":1},"pic":5}']){await p.evaluate(v=>localStorage.setItem('chai.v1',v),bad);await p.reload();await p.waitForTimeout(80);assert.equal(await p.inputValue('#mast'),'First Chai')}
  await p.fill('#city','X');await p.fill('#maint',Array(450).fill('a').join('\n'));await p.fill('#mains','the clerk');await p.click('#png');await p.getByText('too tall').waitFor({timeout:8000});
  // the picture is of the page you pressed the button on
  await p.fill('#maint','Short');const[d]=await Promise.all([p.waitForEvent('download'),p.evaluate(()=>{document.querySelector('#png').click();const e=document.querySelector('#mains');e.value='';e.dispatchEvent(new Event('input',{bubbles:true}))})]);assert(fs.statSync(await d.path()).size>9000);
  await p.evaluate(()=>scrollTo(0,document.querySelector('#room').offsetHeight*.55));await p.waitForFunction(()=>getComputedStyle(document.querySelector('.say')).visibility==='hidden',null,{timeout:6000})})()]);
 assert.deepEqual(errs,[]);console.log('chai rules: all checks passed');await b.close()})().catch(e=>{console.error(e);process.exit(1)});

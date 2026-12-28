// Run: node business/tests/biodata.test.js [screenshot folder]
// This one checks the form on the still version. The live 3D card has its own test, biodata3d.test.js.
const {chromium}=require('playwright'),path=require('path'),assert=require('assert'),fs=require('fs');
const url='file://'+path.resolve(__dirname,'../tools/biodata.html'),shots=process.argv[2];
(async()=>{const b=await chromium.launch(),errs=[];const page=async(w,h,dark)=>{const p=await(await b.newContext({reducedMotion:'reduce',viewport:{width:w,height:h},colorScheme:dark?'dark':'light',acceptDownloads:true})).newPage();p.on('pageerror',e=>errs.push(e.message));await p.goto(url);await p.waitForTimeout(700);return p};
 let p=await page(1200,900);if(shots)await p.screenshot({path:shots+'/bio-wide.png'});
 await p.click('#png');assert.match(await p.locator('#msg').innerText(),/sample/);
 // typing into the sample removes the sample family
 await p.fill('#f_name','Asha Rao');assert.equal(await p.inputValue('#f_father'),'');
 // both files save, and are what they say they are
 for(const[id,sig]of[['#png','\x89PNG'],['#pdf','%PDF']]){const[d]=await Promise.all([p.waitForEvent('download'),p.click(id)]);const f=await d.path(),x=fs.readFileSync(f);assert.equal(x.subarray(0,4).toString('latin1'),sig);if(shots)fs.copyFileSync(f,shots+'/bio'+(id==='#pdf'?'.pdf':'.png'))}
 // the rupee sign is drawn in our own letters, even when its font file arrives after you type
 await p.fill('#f_income','₹6,00,000 a year');await p.waitForTimeout(500);assert(await p.evaluate(()=>[...document.fonts].some(f=>f.unicodeRange.includes('U+20B9')&&f.status==='loaded')));
 {const now=await p.evaluate(()=>document.getElementById('page').toDataURL());await p.fill('#f_income','x');await p.fill('#f_income','₹6,00,000 a year');assert.equal(await p.evaluate(()=>document.getElementById('page').toDataURL()),now,'page was drawn before the letters came')}
 // empty name stops the save
 await p.fill('#f_name','');await p.click('#png');assert.match(await p.locator('#msg').innerText(),/name/);
 // clear needs two presses, then empties the page
 await p.fill('#f_name','X');await p.click('#fresh');assert.equal(await p.inputValue('#f_name'),'X');await p.waitForTimeout(800);await p.click('#fresh');assert.equal(await p.inputValue('#f_name'),'');
 // a bad photo is refused in plain words, a good one is used
 await p.setInputFiles('#photo',{name:'a.jpg',mimeType:'image/jpeg',buffer:Buffer.from('nope')});await p.waitForTimeout(200);assert.match(await p.locator('#msg').innerText(),/did not open/);
 const png=await p.evaluate(()=>{const c=document.createElement('canvas');c.width=600;c.height=800;const x=c.getContext('2d');x.fillStyle='#8ab';x.fillRect(0,0,600,800);x.fillStyle='#a76';x.beginPath();x.arc(300,300,150,0,7);x.fill();return c.toDataURL().split(',')[1]});
 // very long text, every field, every language and look: nothing runs off the page
 const long='Assistant professor of applied mathematics and computing at a government college, on deputation since 2021 with extra charge of the hostel and the library too';
 for(const[lang,look]of[['hi','genda'],['mr','saada'],['gu','rani'],['en','genda'],['en','banaras'],['hi','kamal'],['mr','neel'],['en','noor']]){const q=await page(1200,900);await q.fill('#f_name',lang==='en'?'Averyveryveryverylongsinglenamewithoutanyspacesatallinitforthistest':'अनन्या कुलकर्णी');for(const k of['pob','height','edu','work','income','comm','gotra','rashi','like','father','fwork','mother','mwork','sib','native','who','phone','addr'])await q.fill('#f_'+k,(lang==='en'?long:'पुणे, महाराष्ट्र').slice(0,140));await q.fill('#f_dob','1999-08-14');
  await q.selectOption('#lang',lang);await q.check('#look_'+look,{force:true});await q.setInputFiles('#photo',{name:'a.png',mimeType:'image/png',buffer:Buffer.from(png,'base64')});await q.waitForTimeout(400);
  const edge=await q.evaluate(()=>{const c=document.getElementById('page'),x=c.getContext('2d'),d=x.getImageData(1160,300,20,1200).data;let n=0;for(let i=0;i<d.length;i+=4)if(d[i]<120&&d[i+1]<90)n++;return n});assert.equal(edge,0,'text near the right edge in '+lang);
  if(shots)fs.writeFileSync(`${shots}/bio-${lang}.png`,Buffer.from((await q.evaluate(()=>document.getElementById('page').toDataURL())).split(',')[1],'base64'))}
 for(const w of[360,390,720,1200])for(const d of[0,1]){const q=await page(w,820,d);assert.equal(await q.evaluate(()=>document.documentElement.scrollWidth-innerWidth),0,'sideways scroll at '+w);if(shots&&w===390)await q.screenshot({path:`${shots}/bio-390-${d}.png`})}
 assert.deepEqual(errs,[]);// every look paints something different, and the last line stays inside the page
 {const p=await(await b.newContext({reducedMotion:'reduce',viewport:{width:1100,height:900}})).newPage();await p.addInitScript(()=>{window.__c='';Object.defineProperty(navigator,'clipboard',{value:{writeText:async t=>{window.__c=t}}})});await p.goto('file://'+path.resolve(__dirname,'../tools/biodata.html'));await p.waitForTimeout(400);
 const seen=new Set();for(const k of['rani','genda','saada','mor','jaali','raat','noor','banaras','kamal','kolam','neel','chapel']){await p.locator('#look_'+k).check({force:true});seen.add(await p.evaluate(()=>document.querySelector('#page').toDataURL('image/png').length))}assert.equal(seen.size,12);
 await p.click('#words');assert.match(await p.locator('#msg').innerText(),/sample/);assert.equal(await p.evaluate(()=>__c),'');
 await p.click('#fresh');await p.fill('#f_name','Meena Rao');await p.fill('#f_edu','BCom');await p.selectOption('#lang','hi');await p.click('#words');const c=await p.evaluate(()=>__c);assert(c.includes('*विवाह बायोडाटा*')&&c.includes('नाम: Meena Rao')&&c.includes('शिक्षा: BCom')&&!c.includes('Kulkarni'),c)}
 // nothing is kept unless they tick, the tick brings the words back tomorrow, and taking it off empties the browser. Broken or nasty kept data does no harm
 {const c=await b.newContext({reducedMotion:'reduce',viewport:{width:390,height:844}}),go=async()=>{const p=await c.newPage();p.on('pageerror',e=>errs.push(e.message));await p.goto(url);await p.waitForTimeout(400);return p},kept=p=>p.evaluate(()=>localStorage.getItem('biodata-v1'));
  let p=await go();await p.fill('#f_name','Farah Khan');assert.equal(await kept(p),null);p=await go();assert.notEqual(await p.inputValue('#f_name'),'Farah Khan');
  await p.fill('#f_name','Farah Khan');await p.check('#stay');await p.fill('#f_edu','BSc');await p.selectOption('#lang','hi');await p.focus('#look_mor');await p.waitForTimeout(100);await p.locator('#look_mor').check({force:true});p=await go();assert.equal(await p.inputValue('#f_name'),'Farah Khan');assert.equal(await p.inputValue('#f_edu'),'BSc');assert.equal(await p.inputValue('#lang'),'hi');assert(await p.isChecked('#look_mor'));assert(await p.isChecked('#stay'));assert(await p.isHidden('#fake'));
  await p.uncheck('#stay');assert.equal(await kept(p),null);
  for(const bad of['{','null','{"v":5}','{"v":{"name":{"a":1}},"look":"x","lang":"<b>","bless":7}']){await p.evaluate(x=>localStorage.setItem('biodata-v1',x),bad);p=await go();assert(await p.isVisible('#f_name'))}await c.close()}
 assert.deepEqual(errs,[]);
 console.log('biodata: all checks passed');await b.close()})().catch(e=>{console.error(e);process.exit(1)});

// Run: node business/tests/biodata3d.test.js   The live 3D card: it opens, it shows what you type, and the extras do what they say.
const{chromium}=require('playwright'),path=require('path'),assert=require('assert');const url='file://'+path.resolve(__dirname,'../tools/biodata.html');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']}),errs=[];
 const p=await b.newPage({viewport:{width:900,height:600}});p.on('pageerror',e=>errs.push(e.message));await p.goto(url);await p.waitForFunction(()=>window.__card?.info().tris>1000,null,{timeout:20000});assert(await p.evaluate(()=>document.documentElement.classList.contains('live')));
 const px=()=>p.evaluate(()=>document.getElementById('page').toDataURL());
 await p.waitForFunction(()=>window.__card.info().open>.95,null,{timeout:40000});
 // first look hides the private lines on the card and in the message
 const full=await px();await p.check('#first');assert.notEqual(await px(),full);await p.evaluate(()=>{window.__c='';Object.defineProperty(navigator,'clipboard',{value:{writeText:async t=>{window.__c=t}}})});
 await p.fill('#f_name','Meena Rao');await p.fill('#f_phone','9000000001');await p.fill('#f_addr','Lane 4');await p.fill('#f_income','6 lakh');await p.click('#words');let t=await p.evaluate(()=>__c);assert(t.includes('Meena Rao')&&!/9000000001|Lane 4|6 lakh/.test(t),t);
 await p.uncheck('#first');await p.click('#words');t=await p.evaluate(()=>__c);assert(/9000000001/.test(t)&&/Lane 4/.test(t)&&/6 lakh/.test(t));
 // the family's name lands on the card, and clearing takes it off
 const a=await px();await p.fill('#to','Sharma family, Pune');assert.notEqual(await px(),a);await p.click('#fresh');await p.click('#fresh');assert.equal(await p.inputValue('#to'),'');
 // if the graphics chip gives up, the flat card comes back
 await p.evaluate(()=>document.getElementById('card3d').getContext('webgl2').getExtension('WEBGL_lose_context').loseContext());await p.waitForFunction(()=>!document.documentElement.classList.contains('live'));
 assert.deepEqual(errs,[]);await p.close();
 // no 3D at all: the page still works
 const q=await b.newPage();q.on('pageerror',e=>errs.push(e.message));await q.addInitScript(()=>{HTMLCanvasElement.prototype.getContext=(g=>function(k,...a){return/webgl/.test(k)?null:g.call(this,k,...a)})(HTMLCanvasElement.prototype.getContext)});await q.goto(url);await q.waitForTimeout(1500);assert(!await q.evaluate(()=>document.documentElement.classList.contains('live')));await q.fill('#f_name','Asha');assert.deepEqual(errs,[]);
 console.log('biodata 3D: all checks passed');await b.close()})().catch(e=>{console.error(e);process.exit(1)});

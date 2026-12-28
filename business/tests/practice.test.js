// Main journey of the practice page, with a stand in for Claude. Run: node business/tests/practice.test.js [screenshot folder]
const {chromium}=require('playwright'),path=require('path'),assert=require('assert');
const url='file://'+path.resolve(__dirname,'../tools/practice.html'),shots=process.argv[2];
const mock=`window.__log=[];window.__mode='ok';
const sample=async(input,o={})=>{__log.push(input);await new Promise((r,j)=>{const t=setTimeout(r,150);o.signal?.addEventListener('abort',()=>{clearTimeout(t);j({code:'cancelled'})})});
 if(__mode!=='ok')throw{code:__mode,message:'x'};return{text:__mode2||'Achha, phir?',truncated:false}};window.__mode2='';
sample.json=async(i,o)=>{__log.push(i);if(__mode==='badscore')return{s:{}};if(__mode!=='ok')throw{code:__mode};
 const keys=/"s":\\{([^}]*)\\}/.exec(i)[1].match(/[a-z]+/g);return{s:Object.fromEntries(keys.map(k=>[k,7])),sum:'Good <img src=x onerror=window.__xss=1>',best:['a','b'],fix:['c','d','e'],bad:[['f','g']],next:'h'}};
window.claude={use:async n=>n==='sample'?sample:null};`;
(async()=>{
 const b=await chromium.launch(),errs=[];
 const page=async(w,h,opt={})=>{const c=await b.newContext({viewport:{width:w,height:h},colorScheme:opt.dark?'dark':'light'}),p=await c.newPage();p.on('pageerror',e=>errs.push(e.message));await p.route('**/mic3d.js',r=>r.abort());if(!opt.bare)await p.addInitScript(mock);await p.goto(url);await p.waitForTimeout(300);return p};
 let p=await page(1200,900);
 if(shots)await p.screenshot({path:shots+'/practice-wide.png',fullPage:true});
 assert.match(await p.locator('#info').innerText(),/sample/);assert(await p.locator('#send').isDisabled());
 assert.equal(await p.locator('.mark b').innerText(),'64');
 // full journey
 await p.click('#start');assert.equal(await p.locator('#log li').count(),1);assert(await p.locator('#end').isDisabled());
 for(const t of ['Pehla jawab','Doosra jawab']){await p.fill('#box',t);await p.press('#box','Enter');await p.waitForTimeout(400)}
 assert.equal(await p.locator('#log li').count(),5);
 // roles sent to Claude alternate and end on the user
 const sent=await p.evaluate(()=>__log.at(-1));assert.deepEqual(sent.map(m=>m.role),['user','assistant','user','assistant','user']);assert.match(sent[0].content,/Meera/);
 // double click on score marks once
 await p.dblclick('#end');await p.waitForTimeout(300);assert.equal(await p.locator('.mark b').innerText(),'70');assert.equal(await p.locator('#past li').count(),1);
 // you can say the marks are wrong: the list remembers it, and the note holds the talk only if you ask
 await p.click('#odd');assert.match(await p.locator('#past li').innerText(),/you disagreed/);await p.fill('#oddwhy','Too hard on my example');
 await p.evaluate(()=>{window.__copy=[];Object.defineProperty(navigator,'clipboard',{value:{writeText:async t=>{__copy.push(t)}}})});
 await p.click('#oddcopy');await p.check('#oddtalk');await p.click('#oddcopy');const notes=await p.evaluate(()=>__copy);assert.match(notes[0],/70 of 100[^]*Too hard on my example/);assert(!notes[0].includes('Pehla jawab'));assert(notes[1].includes('Me: Pehla jawab'));
 assert.equal(await p.evaluate(()=>window.__xss),undefined);assert.equal(await p.locator('#card img:not([src^="film/desk/"])').count(),0);
 // scores survive a reload, and can be cleared
 await p.reload();await p.waitForTimeout(200);assert.equal(await p.locator('#past li').count(),1);await p.click('#clear');assert.equal(await p.locator('#past li').count(),0);
 // a failure keeps the words and offers a retry
 await p.click('#start');await p.evaluate(()=>__mode='rate_limited');await p.fill('#box','Test');await p.click('#send');await p.waitForTimeout(400);
 assert.match(await p.locator('#err').innerText(),/limit/);assert(await p.locator('#again').isVisible());await p.evaluate(()=>__mode='ok');await p.click('#again');await p.waitForTimeout(400);assert.equal(await p.locator('#log li').count(),3);
 // stop
 await p.fill('#box','Ruko');await p.click('#send');await p.click('#stop');await p.waitForTimeout(100);assert(await p.locator('#again').isVisible());
 await p.click('#again');await p.waitForTimeout(300);
 // broken scorecard
 await p.evaluate(()=>__mode='badscore');await p.click('#end');await p.waitForTimeout(200);assert.match(await p.locator('#err').innerText(),/broken/);await p.evaluate(()=>__mode='ok');
 // natural ending scores by itself
 await p.click('#start');await p.fill('#box','Ek');await p.press('#box','Enter');await p.waitForTimeout(300);await p.evaluate(()=>__mode2='Dhanyavaad.\n[IT ENDS]');await p.fill('#box','Do');await p.press('#box','Enter');await p.waitForTimeout(700);
 assert.equal(await p.locator('.mark b').innerText(),'70');assert(!(await p.locator('#log').innerText()).includes('IT ENDS'));
 // hung up after a single answer: it can still be marked, and stars are stripped
 await p.click('#start');await p.evaluate(()=>__mode2='Bas, *rehne* do.\n[IT ENDS]');await p.fill('#box','Pata nahi');await p.press('#box','Enter');await p.waitForTimeout(700);assert.equal(await p.locator('.mark b').innerText(),'70');assert(!(await p.locator('#log').innerText()).includes('*'));
 // someone sounds unsafe: the practice stops, shows help and gives no marks
 await p.click('#start');await p.evaluate(()=>__mode2='Main sun rahi hoon.\n[NO MARKS]');for(const t of['Ek','Do']){await p.fill('#box',t);await p.press('#box','Enter');await p.waitForTimeout(400)}
 assert(await p.locator('#end').isDisabled());assert.match(await p.locator('#info').innerText(),/14416/);assert(await p.locator('#box').isEnabled());assert(!(await p.locator('#log').innerText()).includes('NO MARKS'));
 // sales side
 await p.click('#m_sell');assert.equal(await p.locator('#people label').count(),6);assert.match(await p.locator('#prompt').textContent(),/Sunita/);
 await p.check('#scene_guarantee',{force:true});await p.selectOption('#lang','hindi');await p.click('#start');assert.match(await p.locator('#log').innerText(),/गारंटी/);
 // no Claude: says so, does not pretend
 let q=await page(390,800,{bare:1});assert.match(await q.locator('#err').innerText(),/practice prompt/); // outside Claude the big button copies the prompt, and says what to do with it
 await q.evaluate(()=>{window.__c='';Object.defineProperty(navigator,'clipboard',{value:{writeText:async t=>{window.__c=t}}})});assert.equal(await q.locator('#start').innerText(),'Copy the practice prompt');await q.click('#start');await q.waitForTimeout(250);assert.match(await q.locator('#err').innerText(),/^Copied/);assert((await q.evaluate(()=>__c)).length>300);
 for(const w of [360,390,720,1200]){for(const dark of [0,1]){q=await page(w,820,{dark});assert.equal(await q.evaluate(()=>document.documentElement.scrollWidth-innerWidth),0,'sideways scroll at '+w);if(shots&&(w===390||w===720))await q.screenshot({path:`${shots}/practice-${w}-${dark?'dark':'light'}.png`,fullPage:true})}}
 assert.deepEqual(errs,[]);console.log('practice: all checks passed');await b.close();
})().catch(e=>{console.error(e);process.exit(1)});

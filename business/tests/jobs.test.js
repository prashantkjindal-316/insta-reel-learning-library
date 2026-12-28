// The station board. Run: node business/tests/jobs.test.js
const{chromium}=require('playwright'),path=require('path'),assert=require('assert'),fs=require('fs');
const root=path.resolve(__dirname,'../tools'),F=require('../tools/jobs-feeds.js');
const w={};new Function('window',fs.readFileSync(root+'/jobs-data.js','utf8'))(w);const J=w.JOBS;
(async()=>{
 // the list itself
 assert(J.jobs.length>100);for(const j of J.jobs){assert(/^https:\/\//.test(j.url),j.url);assert(j.title&&j.company&&j.cities.length);assert(!j.date||/^\d{4}-\d\d-\d\d$/.test(j.date)&&j.date<=J.taken)}assert.equal(new Set(J.jobs.map(j=>j.id)).size,J.jobs.length);
 const b=await chromium.launch(),c=await b.newContext({viewport:{width:1100,height:900}}),p=await c.newPage(),errs=[];p.on('pageerror',e=>errs.push(e.message));
 let mode='down';const asked=[];await c.route(/greenhouse|lever|ashby/,r=>{asked.push(r.request().url());if(mode==='down')return r.abort();if(mode==='evil')return r.fulfill({headers:{'access-control-allow-origin':'*'},contentType:'application/json',body:JSON.stringify(/greenhouse/.test(r.request().url())?{jobs:[{id:9,title:'<img src=x onerror=window.__bad=1> Sales Manager',absolute_url:'javascript:alert(1)',location:{name:'Pune, India'},first_published:new Date().toISOString()},{id:10,title:'Pune Sales Lead',absolute_url:'https://example.com/10',location:{name:'Pune, India'},first_published:new Date().toISOString()}]}:/lever/.test(r.request().url())?[]:{jobs:[]})})});
 await p.clock.install({time:new Date(J.taken+'T10:00:00')});await c.route('**/station3d.js',r=>r.abort());await p.goto('file://'+root+'/jobs.html');await p.clock.runFor(2000);
 const n=async()=>+(await p.locator('#count').textContent()).match(/^\d+/)[0];
 assert.equal(await n(),J.jobs.length);assert.equal(await p.locator('.row').count(),10);assert.equal(asked.length,0,'it asked before being told to');
 // the words settle back into the real title
 assert.equal((await p.locator('.row .t').first().textContent()),J.jobs[0].title);
 // filters agree with the list
 await p.locator('.coach',{hasText:'Razorpay'}).click();assert.equal(await n(),J.jobs.filter(j=>j.company==='Razorpay').length);
 await p.click('#clear');await p.selectOption('#city','Mumbai');assert.equal(await n(),J.jobs.filter(j=>j.cities.includes('Mumbai')).length);
 await p.click('#clear');await p.selectOption('#exp','starter');assert.equal(await n(),J.jobs.filter(j=>j.level==='starter').length);
 await p.click('#clear');const old=J.jobs.filter(j=>j.date&&(Date.parse(J.taken)-Date.parse(j.date))/864e5>90).length;assert.match(await p.locator('#count').textContent(),new RegExp(', '+old+' running late'));await p.click('[data-f=nolate]');assert.equal(await n(),J.jobs.length-old);
 await p.click('#clear');await p.fill('#q','zzzz');await p.clock.runFor(300);assert.match(await p.locator('#rows').innerText(),/No jobs match/i);
 // open one, apply, and the ticket is there after a reload
 await p.click('#clear');await p.locator('.row').first().click();assert.equal(await p.locator('.more a').getAttribute('href'),J.jobs[0].url);assert.equal(await p.locator('.more a').getAttribute('rel'),'noopener noreferrer');
 await p.locator('.more button').click();assert.equal(await p.locator('.tik').count(),1);await p.reload();await p.clock.runFor(2000);assert.equal(await p.locator('.tik').count(),1);assert.match(await p.locator('.tik').innerText(),/Applied on/);await p.locator('.tik button').click();assert.equal(await p.locator('.tik').count(),0);
 // ten more, and the keyboard lands on the first new one
 await p.click('#next');assert.equal(await p.locator('.row').count(),20);assert.equal(await p.evaluate(()=>[...document.querySelectorAll('.row')].indexOf(document.activeElement)),10);
 // no signal: the old list stays and it says so
 await p.click('#live');await p.waitForFunction(()=>/did not answer/.test(document.querySelector('#say').textContent));assert.equal(await n(),J.jobs.length);assert.equal(asked.length,F.COMPANIES.length);
 // a company list with something nasty in it can't run anything
 mode='evil';await p.click('#live');await p.waitForFunction(()=>/Fresh list/.test(document.querySelector('#say').textContent));await p.fill('#q','sales');await p.clock.runFor(400);assert.equal(await p.evaluate(()=>window.__bad),undefined);
 for(const r of await p.locator('.row').all()){await r.click();const h=await p.locator('.more a').getAttribute('href');assert(/^https:/.test(h),h)}
 assert.deepEqual(errs,[]);console.log('jobs: all checks passed');await b.close()})().catch(e=>{console.error(e);process.exit(1)});

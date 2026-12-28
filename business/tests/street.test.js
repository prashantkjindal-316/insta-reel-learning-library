// The front page, a walk along one wall. Scrolling, keys, a thumb, going into a tool, and what people get with less movement, no scripts or no pictures. Run: node business/tests/street.test.js
const{chromium}=require('playwright'),path=require('path'),fs=require('fs'),assert=require('assert');
const at='file://'+path.resolve(__dirname,'../tools/index.html'),ALL=['biodata','formphoto','practice','kahani','jobs','phone','chai'];
(async()=>{const errs=[],out=[],b=await chromium.launch();
 const open=async(o={})=>{const c=await b.newContext({viewport:{width:1280,height:760},...o}),p=await c.newPage();p.on('pageerror',e=>errs.push(e.message));p.on('request',r=>{const u=r.url();if(!/^(file|data|blob):/.test(u))out.push(u);else if(u.startsWith('file:')&&!fs.existsSync(decodeURIComponent(new URL(u).pathname)))errs.push('missing '+u)});await p.goto(at);return p};
 const here=(p,id)=>p.waitForFunction(i=>{const e=document.querySelector('.seg.here');return e&&e.id==='s-'+i&&e.classList.contains('on')},id,{timeout:15000}),off=p=>p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);
 await Promise.all([
 (async()=>{ // a laptop. Scroll the whole wall and every lamp comes on, in order
  const p=await open();await here(p,'top');for(const id of ALL){await p.mouse.move(600,400);const y=await p.evaluate(i=>{const l=document.querySelector('#lane'),n=[...document.querySelectorAll('.seg')].findIndex(s=>s.id==='s-'+i);return(l.offsetHeight-innerHeight)*n/7-scrollY},id);await p.mouse.wheel(0,y);await here(p,id);await p.waitForFunction(()=>Math.abs(Lane.x-Lane.to)<.001);
   const r=await p.locator(`#s-${id} .go`).boundingBox();assert(r.x>=0&&r.x+r.width<=1280&&r.y+r.height<=760,id+' button is off the screen');if(id!=='chai')assert(Math.abs(r.x+r.width/2-640)<8,id+' is not in the middle')}
  assert.equal(await p.locator('.seg.on').count(),8);assert.equal(await p.locator('#stops .y').count(),7);await p.keyboard.press('ArrowLeft');await here(p,'phone');await p.click('#stops a[href="#s-practice"]');await here(p,'practice');
  await p.locator('#s-practice .go').click();await p.waitForURL(/practice\.html$/);await p.goBack();await p.waitForFunction(()=>document.querySelector('.seg.here'));assert(+await p.evaluate(()=>getComputedStyle(document.querySelector('#dark')).opacity)<.1,'the page stayed dark after coming back')})(),
 (async()=>{ // only the Tab key
  const p=await open();await here(p,'top');const got=[];for(let i=0;i<14;i++){await p.keyboard.press('Tab');got.push(await p.evaluate(()=>document.activeElement.getAttribute('href')))}for(const id of ALL)assert(got.includes(id+'.html'),'Tab never reaches '+id);await p.locator('#s-kahani .go').focus();await p.keyboard.press('Shift+Tab');await p.keyboard.press('Tab');await here(p,'kahani')})(),
 (async()=>{ // small phones and tablets
  for(const v of[{width:360,height:640},{width:390,height:844},{width:820,height:1180}]){const p=await open({viewport:v,hasTouch:true,isMobile:true});await here(p,'top');await p.waitForLoadState('load');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(1200);await p.tap('#s-top .go');await here(p,'biodata');await p.waitForFunction(()=>Math.abs(Lane.x-1)<.002);await p.waitForTimeout(800);const r=await p.locator('#s-biodata .cap').boundingBox();assert(r.x>=-1&&r.x+r.width<=v.width+1&&r.y+r.height<=v.height,'the words fall off at '+v.width+' '+JSON.stringify(r));assert.equal(await off(p),0);await p.context().close()}})(),
 (async()=>{ // less movement: the same wall, one stretch under the other, all lamps on
  const p=await open({reducedMotion:'reduce'});assert(!await p.evaluate(()=>document.body.classList.contains('walk')));for(const id of ALL)assert(await p.locator(`#s-${id} .go`).isVisible());assert.equal(await off(p),0)})(),
 (async()=>{ // no scripts at all
  const p=await open({javaScriptEnabled:false,viewport:{width:390,height:700}});for(const id of ALL)assert(await p.locator(`#s-${id} .go[href="${id}.html"]`).isVisible(),id+' has no link')})()]);
 assert.deepEqual([...new Set(errs)],[]);assert.deepEqual(out,[]);console.log('street: all checks passed');await b.close()})().catch(e=>{console.error(e);process.exit(1)});

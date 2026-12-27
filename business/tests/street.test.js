// The 3D street. Real keys, real touches, the cow, going into a shop, and what people see with no 3D or less movement. Run: node business/tests/street.test.js
const{chromium}=require('playwright'),path=require('path'),assert=require('assert');
const at='file://'+path.resolve(__dirname,'../tools/index.html'),GL=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'];
(async()=>{const errs=[],out=[];
 const open=async(b,o)=>{const p=await(await b.newContext(o)).newPage();p.on('pageerror',e=>errs.push(e.message));p.on('request',r=>{if(!/^(file|data|blob):/.test(r.url()))out.push(r.url())});await p.goto(at);await p.waitForFunction(()=>document.body.matches('.live,.flat'),{timeout:60000});return p};
 const b=await chromium.launch({args:GL}),st=p=>p.evaluate(()=>({z:Gali.state.z,x:Gali.state.x,at:Gali.state.near&&Gali.state.near.id}));
 const until=(p,f,a)=>p.waitForFunction(f,a,{timeout:60000});
 await Promise.all([
 (async()=>{ // a laptop with keys
  const p=await open(b,{viewport:{width:640,height:420}}),z0=(await st(p)).z;await p.keyboard.down('ArrowUp');await until(p,z=>Gali.state.z<z-2,z0);
  // the cow is in the way, and stays there until you use the horn
  await until(p,()=>document.querySelector('#hint').classList.contains('on')&&/Cow/.test(document.querySelector('#hint').textContent));
  await p.keyboard.up('ArrowUp');await p.keyboard.press('h');await until(p,()=>Gali.state.cowSide);
  // it can't leave the road
  await p.keyboard.down('ArrowUp');await p.keyboard.down('ArrowLeft');await p.waitForTimeout(1500);await p.keyboard.up('ArrowUp');await p.keyboard.up('ArrowLeft');assert(Math.abs((await st(p)).x)<5,'left the road');
  // press a stop, the auto drives itself and the card comes up. The green button opens the shop
  await p.click('.stops [data-go=formphoto]');await until(p,()=>document.querySelector('#card').classList.contains('on')&&/Sahi/.test(document.querySelector('#card h2').textContent));
  await p.click('#card a');await p.waitForURL(/formphoto\.html$/,{timeout:60000});
  await p.click('.home');await p.waitForURL(/index\.html$/)})(),
 (async()=>{ // a phone with thumbs
  const p=await open(b,{viewport:{width:360,height:640},hasTouch:true,isMobile:true}),z0=(await st(p)).z;assert(await p.locator('.pads').isVisible());
  await p.locator('.pads [data-y="-1"]').dispatchEvent('pointerdown',{pointerId:1});await until(p,z=>Gali.state.z<z-1.5,z0);await p.locator('.pads [data-y="-1"]').dispatchEvent('pointerup',{pointerId:1});assert.equal(await p.evaluate(()=>Gali.pad.y),0);
  await p.tap('#padhorn');assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true)})(),
 (async()=>{ // less movement: one still picture, plain links
  const p=await open(b,{viewport:{width:800,height:500},reducedMotion:'reduce'}),a=await st(p);await p.waitForTimeout(700);assert.deepEqual(await st(p),a);assert.equal(await p.locator('.shop a[href$=".html"]').count()>=5,true);
  assert.equal(await p.locator('#kbn').textContent(),'19 KB')})(),
 (async()=>{ // an old phone with no 3D at all
  const o=await chromium.launch({args:['--disable-gpu','--disable-3d-apis','--disable-webgl','--disable-webgl2']}),p=await open(o,{viewport:{width:390,height:700}});assert(await p.evaluate(()=>document.body.classList.contains('flat')));
  for(const n of['biodata','formphoto','practice','kahani','jobs'])assert(await p.locator('.shop a[href="'+n+'.html"]').count(),n+' has no link');await o.close()})()]);
 assert.deepEqual(errs,[]);assert.deepEqual(out,[]);console.log('street: all checks passed');await b.close()})().catch(e=>{console.error(e);process.exit(1)});

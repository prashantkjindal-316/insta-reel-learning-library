// Run: node business/tests/formphoto3d.test.js   The desk: the dial weighs the file, and the stamp falls only when the file fits.
const{chromium}=require('playwright'),path=require('path'),assert=require('assert');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']}),errs=[];const go=async calm=>{const p=await(await b.newContext({viewport:{width:640,height:420},reducedMotion:calm?'reduce':'no-preference'})).newPage();p.on('pageerror',e=>errs.push(e.message));await p.goto('file://'+path.resolve(__dirname,'../tools/formphoto.html'));await p.waitForFunction(()=>window.__desk,null,{timeout:20000});return p};
 const pic=p=>p.evaluate(()=>{const c=document.createElement('canvas');c.width=900;c.height=400;const x=c.getContext('2d');x.fillStyle='#ddd';x.fillRect(0,0,900,400);x.lineWidth=10;x.beginPath();x.moveTo(100,250);for(let i=0;i<12;i++)x.lineTo(130+i*55,i%2?290:120);x.stroke();return c.toDataURL().split(',')[1]}),put=async p=>p.setInputFiles('#file',{name:'s.png',mimeType:'image/png',buffer:Buffer.from(await pic(p),'base64')}),I=p=>p.evaluate(()=>window.__desk.info());
 await Promise.all([0,1].map(async calm=>{const p=await go(calm);assert.equal((await I(p)).mark,0);await put(p);await p.waitForFunction(()=>window.__desk.info().mark===1,null,{timeout:25000});
  const i=await I(p);assert(i.ndT>.2&&i.ndT<.7,'needle '+i.ndT);
  // a rule that can't be met lifts the mark
  await p.fill('#w','0');await p.waitForFunction(()=>window.__desk.info().mark===0,null,{timeout:15000});await p.context().close()}));
 assert.deepEqual(errs,[]);console.log('formphoto 3D: all checks passed');await b.close()})().catch(e=>{console.error(e);process.exit(1)});

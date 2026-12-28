// The 3D desk has its own test, formphoto3d.test.js. Here it is switched off, so this also proves the page works without it.
// Run: node business/tests/formphoto.test.js [screenshot folder]
const {chromium}=require('playwright'),path=require('path'),assert=require('assert'),fs=require('fs'),{execFileSync}=require('child_process');
const url='file://'+path.resolve(__dirname,'../tools/formphoto.html'),shots=process.argv[2];
const info=f=>execFileSync('python3',['-I','-c','import sys\nfrom PIL import Image\ni=Image.open(sys.argv[1]);i.load();print(i.format,i.width,i.height,round(i.info.get("dpi",(0,0))[0]))',f]).toString().trim();
(async()=>{const b=await chromium.launch(),errs=[];const page=async(w,h,dark)=>{const p=await(await b.newContext({reducedMotion:'reduce',viewport:{width:w,height:h},colorScheme:dark?'dark':'light',acceptDownloads:true})).newPage();p.on('pageerror',e=>errs.push(e.message));await p.route('**/*3d.js',r=>r.abort());await p.goto(url);await p.waitForTimeout(500);return p};
 let p=await page(1200,900);assert(await p.locator('#save').isDisabled());
 const pics=await p.evaluate(()=>{const mk=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'));return c.toDataURL('image/png').split(',')[1]};
  return{face:mk(1500,2000,x=>{x.fillStyle='#cfe0ee';x.fillRect(0,0,1500,2000);const d=x.getImageData(0,0,1500,2000);for(let i=0;i<d.data.length;i++)if(i%4<3)d.data[i]+=((i*7919)%61)-30;x.putImageData(d,0,0);x.fillStyle='#a56b3f';x.beginPath();x.ellipse(750,800,330,430,0,0,7);x.fill();x.fillStyle='#233a66';x.fillRect(250,1300,1000,700)}),
  sign:mk(1600,700,x=>{const g=x.createLinearGradient(0,0,1600,700);g.addColorStop(0,'#d8d2c4');g.addColorStop(1,'#a8a294');x.fillStyle=g;x.fillRect(0,0,1600,700);x.strokeStyle='#1b2456';x.lineWidth=14;x.beginPath();x.moveTo(200,450);for(let i=0;i<9;i++)x.quadraticCurveTo(260+i*130,i%2?600:120,330+i*130,400);x.stroke()})}});
 const up=async(b64,n='a.png')=>{await p.setInputFiles('#file',{name:n,mimeType:'image/png',buffer:Buffer.from(b64,'base64')});await p.waitForFunction(()=>!document.getElementById('save').disabled,null,{timeout:15000})};
 const save=async()=>{const[d]=await Promise.all([p.waitForEvent('download'),p.click('#save')]);const f=await d.path();return[f,fs.statSync(f).size]};
 const set=async o=>{for(const[k,v]of Object.entries(o))await p.fill('#'+k,String(v));await p.waitForTimeout(250);await p.waitForFunction(()=>!document.getElementById('save').disabled||document.getElementById('out').dataset.ok==='0',null,{timeout:15000})};
 // it opens on the signature, because big exams now take the photo live
 assert.equal(await p.getAttribute('#k_sign','aria-pressed'),'true');await p.click('#k_photo');
 await up(pics.face);
 // many size rules: right pixels, inside the KB limits counted both ways (1000 and 1024), opens in another program
 for(const[w,h,min,max]of[[350,450,20,50],[200,230,20,50],[100,120,4,12],[600,800,50,100],[413,531,100,300],[120,140,40,100]]){await set({w,h,min,max});const[f,n]=await save();assert.equal(info(f),`JPEG ${w} ${h} 200`);assert(n>=min*1024&&n<=max*1000,`${w}x${h} came to ${n}`)}
 // tight window
 await set({w:350,h:450,min:20,max:21});{const[,n]=await save();assert(n>=20*1024&&n<=21*1024,'tight '+n)}
 // impossible and silly rules are refused in words
 await set({w:2500,h:3000,min:0,max:5});assert(await p.locator('#save').isDisabled());assert.match(await p.locator('#out').innerText(),/can't go under/);
 await set({w:350,h:450,min:60,max:50});assert.match(await p.locator('#out').innerText(),/less than/);await set({w:0,min:20,max:50});assert.match(await p.locator('#out').innerText(),/width and height/);
 // a phone photo of a whole page. The ink is found and fills the box. A page with no ink, or a speck, never gets the stamp
 {const q=await page(390,844),more=await q.evaluate(()=>{const mk=f=>{const c=document.createElement('canvas');c.width=1500;c.height=2000;f(c.getContext('2d'));return c.toDataURL('image/png').split(',')[1]},sheet=x=>{x.fillStyle='#5c3a24';x.fillRect(0,0,1500,2000);x.save();x.translate(750,1000);x.rotate(.1);const g=x.createLinearGradient(-500,0,500,0);g.addColorStop(0,'#e8e4da');g.addColorStop(1,'#96938c');x.fillStyle=g;x.fillRect(-520,-700,1040,1400)};
   return{page:mk(x=>{sheet(x);x.strokeStyle='#1b2456';x.lineWidth=6;x.beginPath();x.moveTo(-160,0);for(let i=0;i<9;i++)x.quadraticCurveTo(-140+i*36,i%2?50:-60,-120+i*36,0);x.stroke();x.restore()}),blank:mk(x=>{sheet(x);x.restore()})}});
  const put=async b64=>{await q.setInputFiles('#file',{name:'s.png',mimeType:'image/png',buffer:Buffer.from(b64,'base64')});await q.waitForTimeout(400);await q.waitForFunction(()=>!document.getElementById('save').disabled,null,{timeout:15000});return q.locator('#out').innerText()},stamp=()=>q.evaluate(()=>document.getElementById('ok').classList.contains('on'));
  assert.match(await put(more.page),/^Fits/);assert(await stamp());const[ink,grey]=await q.evaluate(()=>{const c=document.getElementById('c'),d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let l=1e9,r=0,g=0;for(let i=0;i<d.length;i+=4){if(d[i]<120){const x=i/4%c.width;l=Math.min(l,x);r=Math.max(r,x)}else if(d[i]<235)g++}return[(r-l)/c.width,g/(d.length/4)]});assert(ink>.7,'the ink fills only '+ink);assert(grey<.06,'the paper stayed grey '+grey);
  await q.uncheck('#crop');await q.waitForTimeout(400);await q.waitForFunction(()=>!document.getElementById('save').disabled);assert.match(await q.locator('#out').innerText(),/too small/);assert(!await stamp());await q.check('#crop');
  assert.match(await put(more.blank),/No ink/);assert(!await stamp());await q.context().close()}
 // centimetres
 await set({w:350,h:450,min:20,max:50});await p.selectOption('#unit','cm');await set({w:3.5,h:4.5,dpi:200});{const[f]=await save();assert.equal(info(f),'JPEG 276 354 200')}
 await p.selectOption('#unit','px');await set({w:350,h:450});
 // name and date, drag, zoom
 await p.check('#stamp');await p.fill('#nm','Asha Rao');await p.fill('#dt','2026-12-20');await p.fill('#zoom','1.3');const bx=await p.locator('#c').boundingBox();await p.mouse.move(bx.x+50,bx.y+50);await p.mouse.down();await p.mouse.move(bx.x+60,bx.y+90);await p.mouse.up();await p.waitForTimeout(400);
 {const[f]=await save();if(shots)fs.copyFileSync(f,shots+'/fp-photo.jpg')}if(shots)await p.screenshot({path:shots+'/fp-wide.png'});
 // signature: grey paper becomes white, ink stays
 await p.click('#k_sign');await up(pics.sign);{const[f,n]=await save();assert.equal(info(f),'JPEG 350 150 200');assert(n>=10240&&n<=20000);if(shots)fs.copyFileSync(f,shots+'/fp-sign.jpg');
  const o=execFileSync('python3',['-I','-c','import sys\nfrom PIL import Image\ni=Image.open(sys.argv[1]).convert("L");d=list(i.getdata());print(sum(v>245 for v in d)/len(d),min(d))',f]).toString().trim().split(' ').map(Number);assert(o[0]>.8&&o[1]<60,'signature '+o)}
 // the signature rules three big exams published for 2026, as coaching sites quote them (see ideas/evidence.md)
 for(const[name,o,cm,size]of[['SSC CGL main notice',{w:6,h:2,dpi:200,min:10,max:20},1,'472 157 200'],['SSC CGL annexure',{w:4,h:2,dpi:200,min:10,max:20},1,'315 157 200'],['RRB NTPC',{w:350,h:150,min:30,max:49},0,'350 150 200'],['RRB NTPC smallest',{w:140,h:60,min:30,max:49},0,'140 60 200'],['UPSC three signatures',{w:350,h:500,min:20,max:100},0,'350 500 200']]){
  await p.selectOption('#unit',cm?'cm':'px');await set(o);const[f,n]=await save();assert.equal(info(f),'JPEG '+size,name);assert(n>=o.min*1024&&n<=o.max*1000,name+' came to '+n)}
 await p.selectOption('#unit','px');await p.waitForTimeout(500);
 await p.setInputFiles('#file',{name:'a.jpg',mimeType:'image/jpeg',buffer:Buffer.from('nope')});await p.waitForTimeout(200);assert.match(await p.locator('#out').innerText(),/did not open/);
 for(const w of[360,390,720,1200])for(const d of[0,1]){const q=await page(w,820,d);assert.equal(await q.evaluate(()=>document.documentElement.scrollWidth-innerWidth),0);if(shots&&w===390)await q.screenshot({path:`${shots}/fp-390-${d}.png`,fullPage:true})}
 // ready sizes: every number from the list comes out as a real file, and the page says where the rule is from
 {const q=await page(1000,800),put=async b64=>{await q.setInputFiles('#file',{name:'a.png',mimeType:'image/png',buffer:Buffer.from(b64,'base64')});await q.waitForTimeout(300)},get=async()=>{await q.waitForTimeout(250);await q.waitForFunction(()=>!document.getElementById('save').disabled,null,{timeout:15000});const[d]=await Promise.all([q.waitForEvent('download'),q.click('#save')]),f=await d.path();return[info(f),fs.statSync(f).size,d.suggestedFilename()]};
  await q.selectOption('#exam','ibps');assert.match(await q.innerText('#src'),/own page, ibpsreg\.ibps\.in/);
  for(const[k,pic,size,min,max,name]of[['sign',pics.sign,'140 60',10,20,'signature.jpg'],['photo',pics.face,'200 230',20,50,'photo.jpg'],['thumb',pics.sign,'240 240',20,50,'thumb.jpg'],['decl',pics.sign,'800 400',50,100,'declaration.jpg']]){await q.click('#k_'+k);await put(pic);const[i,n,nm]=await get();assert.equal(i,'JPEG '+size+' 200');assert(n>=min*1024&&n<=max*1000,k+' came to '+n);assert.equal(nm,name);assert.equal(await q.locator('#checks .n').count(),0,k+' '+await q.innerText('#checks'))}
  await q.click('#k_both');{const[i,,nm]=await get();assert.equal(i,'JPEG 350 600 200');assert.equal(nm,'photo-signature.jpg');const dark=await q.evaluate(()=>{const c=document.getElementById('c'),n=(y,h)=>{const d=c.getContext('2d').getImageData(0,y,350,h).data;let k=0;for(let i=0;i<d.length;i+=4)if(d[i]<200)k++;return k};return[n(100,200),n(480,110)]});assert(dark[0]>5000&&dark[1]>200,'joined '+dark)}
  await q.selectOption('#exam','ssc');await q.click('#k_sign');assert.match(await q.innerText('#src'),/could not open the official notice/);assert.equal((await get())[0],'JPEG 472 157 200');await q.click('#k_photo');assert.match(await q.innerText('#src'),/no size for this one/);
  // signing on the screen, and the check list speaking up when the ink is cut
  await q.click('#k_sign');await q.click('#draw');const a=await q.locator('#pad').boundingBox();await q.mouse.move(a.x+50,a.y+90);await q.mouse.down();for(let i=0;i<20;i++)await q.mouse.move(a.x+50+i*20,a.y+90+(i%2?50:0));await q.mouse.up();await q.click('#padok');await get();assert.equal(await q.locator('#checks .n').count(),0);await q.fill('#zoom','3');await q.waitForTimeout(400);await q.waitForFunction(()=>!document.getElementById('checks').hidden);assert.match(await q.innerText('#checks .n'),/cut off/);await q.context().close()}
 assert.deepEqual(errs,[]);console.log('formphoto: all checks passed');await b.close()})().catch(e=>{console.error(e);process.exit(1)});

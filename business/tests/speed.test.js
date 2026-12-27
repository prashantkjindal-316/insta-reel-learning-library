// A slow phone on slow data. The marks are Google's: main content in 2.5 seconds, page jump of 0.1 or less. Run: node business/tests/speed.test.js
// Run it alone. Other tests at the same time make every page look slow.
// This is a laptop made slow, not a real cheap phone. That test is still owed.
const {chromium}=require('playwright'),path=require('path'),assert=require('assert'),fs=require('fs'),http=require('http'),zlib=require('zlib');
const root=path.resolve(__dirname,'../tools'),MAX={index:480,jobs:200,biodata:300,formphoto:120,practice:220,kahani:460};
(async()=>{const srv=http.createServer((q,r)=>{const f=path.join(root,path.normalize(q.url));if(!f.startsWith(root)||!fs.existsSync(f)||fs.statSync(f).isDirectory()){r.writeHead(404);return r.end()}const h=/\.(html|js)$/.test(f);r.writeHead(200,{'content-type':f.endsWith('.js')?'text/javascript':h?'text/html':'font/woff2',...(h?{'content-encoding':'gzip'}:{})});const d=fs.readFileSync(f);r.end(h?zlib.gzipSync(d):d)});
 await new Promise(r=>srv.listen(0,'127.0.0.1',r));const b=await chromium.launch();
 for(const n of Object.keys(MAX))for(const w of[390,1200]){const c=await b.newContext({viewport:{width:w,height:800}}),p=await c.newPage(),k=await c.newCDPSession(p);await k.send('Network.enable');await k.send('Network.emulateNetworkConditions',{offline:false,latency:300,downloadThroughput:50*1024,uploadThroughput:50*1024});await k.send('Emulation.setCPUThrottlingRate',{rate:4});
  await p.addInitScript(()=>{window.__l=0;window.__c=0;new PerformanceObserver(l=>{for(const e of l.getEntries())__l=e.startTime}).observe({type:'largest-contentful-paint',buffered:true});new PerformanceObserver(l=>{for(const e of l.getEntries())if(!e.hadRecentInput)__c+=e.value}).observe({type:'layout-shift',buffered:true})});
  let kb=0;k.on('Network.loadingFinished',e=>kb+=e.encodedDataLength/1024);await p.goto(`http://127.0.0.1:${srv.address().port}/${n}.html`,{waitUntil:'networkidle'});await p.waitForTimeout(500);
  const l=await p.evaluate(()=>__l),j=await p.evaluate(()=>__c);console.log(`${n} at ${w}: main content ${Math.round(l)} ms, jump ${j.toFixed(3)}, ${Math.round(kb)} KB`);assert(l>0&&l<=2500,n+' is slow');assert(j<=.1,n+' jumps');assert(kb<=MAX[n],n+' got heavier');await c.close()}
 console.log('speed: all checks passed');await b.close();srv.close()})().catch(e=>{console.error(e);process.exit(1)});

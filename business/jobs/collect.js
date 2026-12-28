// Reads the public job feeds and writes a fresh tools/jobs-data.js.
// Run it from the repo folder:  node business/jobs/collect.js
// If one company can't be read, its old lines are kept, so the board never goes empty.
const F=require("../tools/jobs-feeds.js"),fs=require("fs"),path=require("path");
const out=path.join(__dirname,"../tools/jobs-data.js");
(async()=>{
 let old={jobs:[]};try{const w={};new Function("window",fs.readFileSync(out,"utf8"))(w);old=w.JOBS}catch{}
 const got=await Promise.all(F.COMPANIES.map(async c=>{
  try{const r=await fetch(F.FEED[c.kind](c.id),{signal:AbortSignal.timeout(20000)});if(!r.ok)throw Error(r.status);const l=F.tidy(F.read(c,await r.json()));console.log(c.name,l.length);return{l,ok:1}}
  catch(e){const l=old.jobs.filter(j=>j.company===c.name);console.log(c.name,"could not be read, kept",l.length,"old lines.",e.message);return{l}}}));
 if(!got.some(g=>g.ok)){console.log("Nothing could be read, so nothing was changed.");process.exit(1)}
 const jobs=got.flatMap(g=>g.l).sort((a,b)=>b.date.localeCompare(a.date)||a.title.localeCompare(b.title));
 fs.writeFileSync(out,"// Made by business/jobs/collect.js. Public job lists, straight from company sites.\nwindow.JOBS="+JSON.stringify({taken:new Date().toISOString().slice(0,10),jobs}).replace(/\},\{"count"/g,'},\n{"count"')+";\n");
 console.log("Wrote",jobs.length,"jobs.");
})();

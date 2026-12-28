// Where the jobs come from, and how three kinds of feed become one list.
// These are public feeds the companies publish for their own career pages. No key, no login, no scraping.
// Used by jobs.html in the browser and by business/jobs/collect.js in Node.
(function(root){
const COMPANIES=[
 {name:"Razorpay",kind:"greenhouse",id:"razorpaysoftwareprivatelimited"},
 {name:"InMobi",kind:"greenhouse",id:"inmobi"},
 {name:"Druva",kind:"greenhouse",id:"druva"},
 {name:"Zenoti",kind:"greenhouse",id:"zenoti"},
 {name:"CRED",kind:"lever",id:"cred"},
 {name:"Meesho",kind:"lever",id:"meesho"},
 {name:"Paytm",kind:"lever",id:"paytm"},
 {name:"Sarvam",kind:"ashby",id:"sarvam"},
 {name:"Atlan",kind:"ashby",id:"atlan"},
 {name:"MongoDB",kind:"greenhouse",id:"mongodb"},
 {name:"Stripe",kind:"greenhouse",id:"stripe"},
 {name:"Databricks",kind:"greenhouse",id:"databricks"},
 {name:"Rubrik",kind:"greenhouse",id:"rubrik"},
 {name:"HighRadius",kind:"greenhouse",id:"highradius"},
 {name:"Zeta",kind:"lever",id:"zeta"},
 {name:"Tekion",kind:"ashby",id:"tekion"},
 {name:"HackerRank",kind:"greenhouse",id:"hackerrank"},
 {name:"Lyzr",kind:"ashby",id:"lyzr"},
 {name:"Mindtickle",kind:"lever",id:"mindtickle"},
 {name:"Glance",kind:"greenhouse",id:"glance"},
 {name:"OpenAI",kind:"ashby",id:"openai"},
 {name:"FamPay",kind:"lever",id:"fampay"},
 {name:"Groww",kind:"greenhouse",id:"groww"},
 {name:"Anthropic",kind:"greenhouse",id:"anthropic"},
 {name:"Turing",kind:"greenhouse",id:"turing"},
 {name:"ElevenLabs",kind:"ashby",id:"elevenlabs"},
 {name:"Coinbase",kind:"greenhouse",id:"coinbase"},
 {name:"Observe.AI",kind:"greenhouse",id:"observeai"},
 {name:"Smallest.ai",kind:"ashby",id:"smallest"},
 {name:"Figma",kind:"greenhouse",id:"figma"},
 {name:"Airbnb",kind:"greenhouse",id:"airbnb"},
 {name:"Pocket FM",kind:"lever",id:"pocketfm"},
 {name:"Giga",kind:"ashby",id:"gigaml"},
 {name:"Thoughtworks",kind:"ashby",id:"thoughtworks"},
 {name:"Notion",kind:"ashby",id:"notion"}
];
const FEED={
 greenhouse:id=>"https://boards-api.greenhouse.io/v1/boards/"+id+"/jobs",
 lever:id=>"https://api.lever.co/v0/postings/"+id+"?mode=json",
 ashby:id=>"https://api.ashbyhq.com/posting-api/job-board/"+id
};
// the same city is written many ways in these feeds
const CITY=[["Bengaluru",/bengaluru|bangalore|blr\b/i],["Mumbai",/mumbai|thane/i],["Delhi NCR",/delhi|noida|gurgaon|gurugram|faridabad|ghaziabad|\bncr\b/i],["Hyderabad",/hyderabad/i],["Pune",/\bpune\b/i],["Chennai",/chennai/i],["Kolkata",/kolkata/i],["Ahmedabad",/ahmedabad|gandhinagar/i],["Jaipur",/jaipur/i],["Lucknow",/lucknow/i],["Indore",/indore/i],["Kochi",/kochi|cochin/i],["Chandigarh",/chandigarh|mohali/i]];
const INDIA=/\bindia\b/i,REMOTE=/remote|work from home|anywhere/i;
// anything that says how junior it is in its own title. A guess from words, never from the pay or the text
const FRESH=/\b(intern|internship|trainee|fresher|graduate|apprentice|early careers?|entry level)\b/i;
const SENIOR=/\b(senior|sr|lead|principal|staff|head|director|vp|vice president|manager|architect|chief|avp|gm|ii|iii|iv)\b/i;
const FIELD=[["Sales",/sales|business development|\bbd\b|account (executive|manager)|field|merchant|onboarding|key account|collection|distribution|alliances|partnership/i],["Design",/design|\bux\b|\bui\b|creative|video|motion/i],["Data and AI",/data|machine learning|\bml\b|\bai\b|analyst|analytics|research|scientist/i],["Tech",/engineer|enginer|developer|software|devops|sde|architect|android|ios|backend|frontend|qa\b|security|database|sre\b|technical|programmer/i],["Product",/product/i],["Marketing",/marketing|brand|content|growth|social|seo|communication/i],["Money and law",/financ|account|audit|tax|legal|compliance|risk|treasury|credit|lending|company secretary/i],["People",/\bhr\b|human resource|talent|recruit|people/i],["Support and operations",/support|operations|service|customer|supply|logistic|warehouse|program|project|quality|fulfil/i]];
function field(t){const f=FIELD.find(x=>x[1].test(t));return f?f[0]:"Other"}
function cities(places){const o=[];for(const p of places)for(const[n,re]of CITY)if(re.test(p)&&!o.includes(n))o.push(n);return o}
function one(co,id,title,places,date,url,team,country,remote){
 title=String(title||"").replace(/\s+/g," ").trim();places=places.filter(Boolean).map(String);
 const c=cities(places),all=places.join(", ");
 const india=c.length>0||INDIA.test(all)||country==="IN"||country==="India";
 if(!title||!india||!/^https:\/\//.test(url||""))return null;
 if(/talent (community|pool)|future opportunit|general application|spontaneous/i.test(title))return null;
 const far=!!remote||REMOTE.test(all);
 return{id:co+":"+id,company:co,title,cities:c.length?c:[far?"Remote":"India"],remote:far,date:date&&!isNaN(date)?new Date(date).toISOString().slice(0,10):"",url,field:field(title+" "+(team||"")),level:FRESH.test(title)?"starter":SENIOR.test(title)?"senior":"open"};
}
function read(co,raw){
 let out=[];
 if(co.kind==="greenhouse")out=(raw.jobs||[]).map(j=>one(co.name,j.id,j.title,[j.location&&j.location.name],Date.parse(j.first_published||j.updated_at),j.absolute_url));
 if(co.kind==="lever")out=(Array.isArray(raw)?raw:[]).map(j=>{const c=j.categories||{};return one(co.name,j.id,j.text,c.allLocations&&c.allLocations.length?c.allLocations:[c.location],j.createdAt,j.hostedUrl,c.team,j.country,j.workplaceType==="remote")});
 if(co.kind==="ashby")out=(raw.jobs||[]).filter(j=>j.isListed!==false).map(j=>{const a=j.address&&j.address.postalAddress||{};return one(co.name,j.id,j.title,[j.location].concat((j.secondaryLocations||[]).map(x=>x.location)),Date.parse(j.publishedAt),j.jobUrl,j.department,a.addressCountry,j.isRemote)});
 return out.filter(Boolean);
}
// the same job posted once per city, or posted again, becomes one line
function tidy(list){
 const m=new Map();
 for(const j of list){const k=j.company+"|"+j.title.toLowerCase().replace(/[^a-z0-9]+/g," ").trim();const o=m.get(k);
  if(!o)m.set(k,Object.assign({count:1},j,{cities:j.cities.slice()}));
  else{o.count++;for(const c of j.cities)if(!o.cities.includes(c))o.cities.push(c);if(j.date>o.date){o.date=j.date;o.url=j.url;o.id=j.id}o.remote=o.remote||j.remote}}
 return[...m.values()].sort((a,b)=>b.date.localeCompare(a.date)||a.title.localeCompare(b.title));
}
const api={COMPANIES,FEED,read,tidy,CITY};
if(typeof module!=="undefined"&&module.exports)module.exports=api;else root.JobFeeds=api;
})(typeof self!=="undefined"?self:this);

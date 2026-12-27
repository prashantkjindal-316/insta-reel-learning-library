/* The film behind Phone Uthao. Real frames, rendered in Blender, played on a canvas.
   Rain and headlights are drawn live and kept behind the phone with a mask.
   window.Booth is what the page talks to. */
{
const cv=document.getElementById("booth"),cx=cv.getContext("2d",{alpha:false}),still=matchMedia("(prefers-reduced-motion: reduce)").matches;
const SHAKE=8,LIFT=36,S={ready:false,ring:false,up:0,want:0,trust:5,who:0,slam:0},$2=n=>String(n).padStart(2,"0");
let kind="",F={},M=[],gen=0;
const shape=()=>innerWidth/innerHeight>1.05?"wide":"tall";
const get=(src)=>new Promise((ok,no)=>{const i=new Image();i.decoding="async";i.onload=()=>i.decode?.().then(()=>ok(i),()=>ok(i))??ok(i);i.onerror=no;i.src=src});
async function load(){
 const k=shape();if(k===kind)return;kind=k;const g=++gen,dir="film/phone/"+k+"/";F={};M=[];
 try{const p=await get(dir+"l00.webp");if(g!==gen)return;F.l00=p;cv.width=p.naturalWidth;cv.height=p.naturalHeight;build();S.ready=true;draw(performance.now());document.body.classList.add("live");dispatchEvent(new Event("booth:ready"))}catch{dispatchEvent(new Event("booth:flat"));return}
 const last=get(dir+"l35.webp").then(i=>F.l35=i).catch(()=>{});M=await Promise.all([get(dir+"m0.webp"),get(dir+"m1.webp")]).catch(()=>[]);await last;if(g!==gen||still)return;
 const names=[...Array(SHAKE).keys()].map(i=>"s"+$2(i)).concat([...Array(LIFT-2).keys()].map(i=>"l"+$2(i+1)));
 await Promise.all([0,1,2,3,4,5].map(async()=>{while(names.length&&g===gen){const n=names.shift();try{const im=await get(dir+n+".webp");if(g===gen)F[n]=im}catch{}}}))}

/* the weather. Everything is in parts of the frame, so it fits both shapes */
let ov,ox,runs=[],cars=[],rnd=(a,b)=>a+Math.random()*(b-a);
const run=()=>({x:Math.random(),y:rnd(-.1,.45),r:rnd(.0032,.0064),v:0,w:rnd(.2,2.5),tr:[]}),COL=["255,226,178","255,208,140","255,70,44","255,190,110"];
function car(){const back=Math.random()<.42,far=Math.random();return{x:back?1.08:-.08,d:back?-1:1,s:rnd(.035,.075)*(1.5-far),y:rnd(0,1),r:.0105*(1.5-far*.7),c:back?COL[2]:COL[Math.random()*2|0],a:rnd(.34,.6),t:rnd(0,9)}}
function build(){ov=document.createElement("canvas");ov.width=cv.width;ov.height=cv.height;ox=ov.getContext("2d");runs=Array.from({length:kind==="wide"?26:15},run);cars=Array.from({length:7},()=>Object.assign(car(),{x:Math.random(),t:0}))}
const line=u=>kind==="wide"?.505-.0*u:.592;/* where the road sits */
function weather(img,dt,mask){
 const W=cv.width,H=cv.height,u=S.up;ox.globalCompositeOperation="source-over";ox.clearRect(0,0,W,H);
 ox.globalCompositeOperation="lighter";
 for(const c of cars){if(c.t>0){c.t-=dt;continue}c.x+=c.d*c.s*dt;if(c.x>1.1||c.x<-.1)Object.assign(c,car());
  const r=c.r*(kind==="wide"?W:W*1.55),y=(line(u)+c.y*.03-.02)*H;for(const o of[0,r*2.5]){const x=c.x*W+o,g=ox.createRadialGradient(x,y,r*.2,x,y,r);g.addColorStop(0,`rgba(${c.c},${c.a*.62})`);g.addColorStop(.86,`rgba(${c.c},${c.a})`);g.addColorStop(1,`rgba(${c.c},0)`);ox.fillStyle=g;ox.fillRect(x-r,y-r,r*2,r*2)}}
 ox.globalCompositeOperation="source-over";const base=kind==="wide"?.74:.70;
 for(const d of runs){d.w-=dt;if(d.w<0){d.v=Math.min(.42,d.v+dt*rnd(.05,.5));if(Math.random()<dt*1.6){d.v*=.12;d.w=rnd(.05,.7)}}else d.v*=.9;
  const y0=d.y;d.y+=d.v*dt;d.x+=Math.sin(d.y*90+d.r*9e3)*d.v*dt*.05;if(d.y-(d.tr.at(-1)?.y??-1)>.011&&d.y>y0)d.tr.push({x:d.x+rnd(-.0006,.0006),y:d.y-.004,r:d.r*rnd(.16,.42),l:rnd(2,5)});d.tr=d.tr.filter(t=>(t.l-=dt)>0);
  if(d.y>base){Object.assign(d,run(),{y:rnd(-.12,.1),tr:d.tr})}
  for(const t of d.tr)bead(img,t.x*W,t.y*H,t.r*W*(kind==="wide"?1:1.7)*Math.min(1,t.l),1.25);bead(img,d.x*W,d.y*H,d.r*W*(kind==="wide"?1:1.7),1.5+d.v*1.6)}
 if(mask){ox.globalCompositeOperation="destination-out";ox.drawImage(mask,0,0,W,H)}}
/* one drop bends the street upside down, the way a real one does */
function bead(img,x,y,r,k){if(r<.7)return;const W=cv.width,H=cv.height,h=r*k,s=r*11,sx=Math.max(0,Math.min(W-s*2,x-s)),sy=H*(kind==="wide"?.42:.55)-s*.65+(y/H-.4)*s*.5;ox.save();ox.beginPath();ox.ellipse(x,y,r,h,0,0,7);ox.clip();ox.translate(x,y);ox.scale(-1,-1);ox.drawImage(img,sx,sy,s*2,s*1.3,-r,-h,r*2,h*2);ox.restore();
 if(r>2.4){const g=ox.createRadialGradient(x,y-h*.2,r*.3,x,y,h);g.addColorStop(0,"rgba(0,0,8,0)");g.addColorStop(1,"rgba(0,0,8,.34)");ox.fillStyle=g;ox.beginPath();ox.ellipse(x,y,r,h,0,0,7);ox.fill();ox.fillStyle="rgba(255,240,220,.8)";ox.beginPath();ox.ellipse(x-r*.28,y+h*.42,r*.2,r*.15,0,0,7);ox.fill()}}

let was=0,lastShake=0,sh=0;
function draw(now){
 const dt=Math.min(.05,(now-was)/1000||0);was=now;const W=cv.width,H=cv.height;
 if(still)S.up=S.want;else if(S.up!==S.want){const v=dt/(S.want?1.55:.85);S.up=S.want?Math.min(1,S.up+v):Math.max(0,S.up-v);if(!S.up)S.slam=now}
 const p=S.up*(LIFT-1),a=Math.floor(p),A=F["l"+$2(a)]||(S.up>.5?F.l35:0)||F.l00,B=F["l"+$2(Math.min(LIFT-1,a+1))];
 let img=A,jx=0,jy=0;const beat=(now/1000)%2.6,on=!still&&S.ring&&!S.up&&(beat<.45||beat>.7&&beat<1.15);
 if(on){if(now-lastShake>34){sh=(sh+1+(Math.random()*(SHAKE-2)|0))%SHAKE;lastShake=now}img=F["s"+$2(sh)]||A;}
 if(S.slam&&now-S.slam<260){const q=1-(now-S.slam)/260;jy=Math.sin(now/14)*4*q}else S.slam=0;
 if(!img)return;cx.globalAlpha=1;cx.drawImage(img,jx,jy,W,H);if(!on&&B&&p>a){cx.globalAlpha=p-a;cx.drawImage(B,jx,jy,W,H);cx.globalAlpha=1}
 if(!still&&F.l00){const e=S.up?S.up===1?1:0:1;fade+=(e-fade)*Math.min(1,dt*(e?2:14));if(fade>.02&&M.length){weather(S.up===1?F.l35||img:F.l00,dt,M[S.up===1?1:0]);cx.globalAlpha=fade;cx.globalCompositeOperation="source-over";cx.drawImage(ov,0,0);cx.globalAlpha=1}}
}
let fade=0,seen=true;new IntersectionObserver(e=>seen=e[0].isIntersecting).observe(cv);
let odd=0;const tick=n=>{requestAnimationFrame(tick);if(!S.ready||!seen||document.hidden)return;if(n-odd<15&&S.up===S.want)return;odd=n;draw(n)};
window.Booth={state:S,ring:o=>{S.ring=o},lift:()=>{S.want=1;S.ring=false;if(still)draw(0)},dial:()=>{},hang:()=>{S.want=0;if(still)draw(0)},back:()=>{S.want=0;if(still)draw(0)},who:n=>{S.who=n},paper:()=>{},slips:()=>{},
 meter:m=>{S.trust=m.trust;cv.style.setProperty("--t",m.trust/10)}};
load();if(!still)requestAnimationFrame(tick);let rs;addEventListener("resize",()=>{clearTimeout(rs);rs=setTimeout(()=>{if(shape()!==kind){S.ready=false;load()}},250)});
}

/* The trunk in And Then What. Real frames rendered in Blender and played on a canvas. Works without a graphics chip.
   The name is painted on the tin with the same corners the camera saw (film/trunk/pts.js). */
{
const cv=document.getElementById("sandook"),cx=cv.getContext("2d",{alpha:false}),room=document.getElementById("room"),stage=document.getElementById("stage"),paints=[...document.querySelectorAll("#stage .nm")],spot=document.getElementById("spot"),still=matchMedia("(prefers-reduced-motion: reduce)").matches;
const PTS=window.TRUNK_PTS,N=40,IDS=["bachpan","ghar","school","radio","kaam","shaadi","hum","seekh"],BACK=["ghar","bachpan","radio","kaam"],S={ready:false,open:0,want:0,pick:null,name:""},D=v=>String(v).padStart(2,"0");
let kind="",F={},gen=0,TAG=null,k=1,ox=0,oy=0,seen=true,was=0,box=[1,1];
const shape=()=>innerWidth/innerHeight>.95&&innerWidth>820?"wide":"tall",io=x=>x<.5?2*x*x:1-(2-2*x)**2/2;
const get=src=>new Promise((ok,no)=>{const i=new Image();i.decoding="async";i.onload=()=>i.decode?i.decode().then(()=>ok(i),()=>ok(i)):ok(i);i.onerror=no;i.src=src});
async function load(){
 const kd=shape();if(kd===kind)return;kind=kd;const g=++gen,dir="film/trunk/"+kd+"/o";F={};
 try{const a=await get(dir+"00.webp");if(g!==gen)return;F[0]=a}catch{return document.body.classList.add("flat")}
 cv.width=F[0].naturalWidth;cv.height=F[0].naturalHeight;box=[cv.width,cv.height];stage.style.width=box[0]+"px";stage.style.height=box[1]+"px";S.ready=true;fit();draw(0);document.body.classList.add("live");dispatchEvent(new Event("sandook:ready"));
 await get(dir+(N-1)+".webp").then(i=>{if(g===gen){F[N-1]=i;draw(0)}}).catch(()=>{});if(still)return;
 const q=[];const thin=navigator.connection&&(navigator.connection.saveData||/2g/.test(navigator.connection.effectiveType));for(let s=8;s>=(thin?4:1);s/=2)for(let i=s;i<N-1;i+=s)if(!q.includes(i))q.push(i);
 await Promise.all([0,1,2,3,4,5].map(async()=>{while(q.length&&g===gen){const n=q.shift();try{const im=await get(dir+D(n)+".webp");if(g===gen)F[n]=im}catch{}}}))}
/* the picture fills the room, whatever its shape */
function fit(){const W=room.clientWidth,H=room.clientHeight,[w,h]=box;k=Math.max(W/w,H/h);ox=(W-w*k)*(kind==="wide"?.5:.5);oy=(H-h*k)*(kind==="wide"?.62:.8);stage.style.transform=`translate(${ox}px,${oy}px) scale(${k})`;tags()}
const toRoom=p=>[p[0]*box[0]*k+ox,p[1]*box[1]*k+oy];
function tags(){if(!TAG||!S.ready)return;const on=S.want&&S.open>.93&&!S.pick,W=room.clientWidth,R=IDS.map(id=>{const b=TAG[id],up=kind==="wide"&&BACK.includes(id),p=toRoom(PTS[kind].spots[id][up?1:0]),w=b.offsetWidth,h=b.offsetHeight;return{b,w,h,x:p[0]-w/2,y:up?p[1]-h-4:p[1]-(kind==="tall"?14:6)}});
 /* two labels that would sit on each other move apart, the short way */
 for(let n=0;n<14;n++){for(const a of R)for(const c of R){if(a===c)continue;const dx=(a.w+c.w)/2+5-Math.abs(a.x+a.w/2-c.x-c.w/2),dy=(a.h+c.h)/2+4-Math.abs(a.y+a.h/2-c.y-c.h/2);if(dx<=0||dy<=0)continue;if(dx<dy*2.2){const s=(a.x+a.w/2<c.x+c.w/2?-1:1)*dx/2;a.x+=s;c.x-=s}else{const s=(a.y+a.h/2<c.y+c.h/2?-1:1)*dy/2;a.y+=s;c.y-=s}}for(const a of R){a.x=Math.max(6,Math.min(W-a.w-6,a.x));a.y=Math.max(10,a.y)}}
 for(const{b,x,y}of R){b.style.transform=`translate(${x}px,${y}px)`;b.classList.toggle("on",!!on)}}
/* four corners to a css matrix */
function quad(p,w,h){const[[x0,y0],[x1,y1],[x2,y2],[x3,y3]]=p,dx1=x1-x2,dx2=x3-x2,dy1=y1-y2,dy2=y3-y2,sx=x0-x1+x2-x3,sy=y0-y1+y2-y3,d=dx1*dy2-dx2*dy1,g=(sx*dy2-dx2*sy)/d,H=(dx1*sy-sx*dy1)/d,a=x1-x0+g*x1,b=x3-x0+H*x3,c=y1-y0+g*y1,e=y3-y0+H*y3;return`matrix3d(${[a/w,c/w,0,g/w,b/h,e/h,0,H/h,0,0,1,0,x0,y0,0,1].join()})`}
function plate(f){const P=PTS[kind].plate,i=Math.floor(f),u=f-i,A=P[i],B=P[Math.min(N-1,i+1)],m=quad(A.map((q,j)=>[(q[0]+(B[j][0]-q[0])*u)*box[0],(q[1]+(B[j][1]-q[1])*u)*box[1]]),1000,kind==="wide"?330:420);for(const e of paints){e.style.transform=m;if(!e.classList.contains("wipe"))e.style.opacity=Math.max(0,1-S.open*3)}}
/* dust in the sun */
const rnd=(a,b)=>a+Math.random()*(b-a),dust=Array.from({length:64},()=>({x:Math.random(),y:Math.random(),z:Math.random()**2,a:rnd(0,7),s:rnd(.3,1)}));
function motes(t,dt){cx.globalCompositeOperation="lighter";const W=box[0],H=box[1];for(const d of dust){d.x+=(Math.sin(t*.13+d.a)*.006+.004)*d.s*dt;d.y+=(Math.cos(t*.17+d.a*2)*.007+.003)*d.s*dt;if(d.x>1.02)d.x=-.02;if(d.y>1.02)d.y=-.02;if(d.y<-.02)d.y=1.02;
  const beam=Math.max(0,1-Math.abs((d.x-.5)+(d.y-.5)*-.55)*2.7),r=(1+d.z*5)*W/1440,al=beam*(.16+.5*(1-d.z))*(.55+.45*Math.sin(t*d.s*1.3+d.a));if(al<.02)continue;const x=d.x*W,y=d.y*H,g=cx.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,`rgba(255,226,176,${al})`);g.addColorStop(d.z>.4?.7:.25,`rgba(255,216,160,${al*.6})`);g.addColorStop(1,"rgba(255,216,160,0)");cx.fillStyle=g;cx.fillRect(x-r,y-r,r*2,r*2)}
 if(S.open>.6){const p=PTS[kind].spots.ghar,x=(p[0][0]*.45+p[1][0]*.55)*W,y=(p[0][1]*.55+p[1][1]*.45)*H,r=W*(kind==="wide"?.07:.13)*(1+.05*Math.sin(t*9)+.04*Math.sin(t*23)),q=(S.open-.6)/.4*(.30+.05*Math.sin(t*13)+.05*Math.sin(t*7.3)),g=cx.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,`rgba(255,150,50,${q})`);g.addColorStop(1,"rgba(255,120,30,0)");cx.fillStyle=g;cx.fillRect(x-r,y-r,r*2,r*2)}
 cx.globalCompositeOperation="source-over"}
function near(i){for(let d=0;d<N;d++){if(F[i-d])return i-d;if(F[i+d])return i+d}return 0}
function draw(now){const dt=Math.min(.05,(now-was)/1000||0);was=now;
 if(S.open!==S.want){S.open=still?S.want:S.want?Math.min(1,S.open+dt/2.7):Math.max(0,S.open-dt/1.5);if(S.open===S.want||S.open>.93)tags();if(S.open===S.want&&S.want)room.classList.add("open")}
 const f=S.open*(N-1),a=Math.floor(f),A=near(a),B=F[Math.min(N-1,a+1)];if(!F[A])return;cx.globalAlpha=1;cx.drawImage(F[A],0,0,box[0],box[1]);if(B&&f>a&&A===a){cx.globalAlpha=f-a;cx.drawImage(B,0,0,box[0],box[1]);cx.globalAlpha=1}
 plate(f);if(!still)motes(now/1000,dt)}
let odd=0;const tick=n=>{requestAnimationFrame(tick);if(!S.ready||!seen||document.hidden)return;if(n-odd<15)return;if(S.open===S.want&&n-odd<30)return;odd=n;draw(n)};
const nudge=()=>{if(still&&S.ready)draw(0)};
/* tin and iron, made here. Nothing is downloaded */
function creak(){if(still)return;try{const a=new(window.AudioContext||window.webkitAudioContext)(),m=a.createGain();m.gain.value=.5;m.connect(a.destination);const click=(t,f,v)=>{const n=a.createBuffer(1,a.sampleRate*.09|0,a.sampleRate),x=n.getChannelData(0);for(let i=0;i<x.length;i++)x[i]=(Math.random()*2-1)*(1-i/x.length)**4;const s=a.createBufferSource(),b=a.createBiquadFilter(),g=a.createGain();s.buffer=n;b.type="bandpass";b.frequency.value=f;b.Q.value=4;g.gain.value=v;s.connect(b).connect(g).connect(m);s.start(a.currentTime+t)};click(.02,2600,.7);click(.14,1900,.6);
 const o=a.createOscillator(),g=a.createGain(),b=a.createBiquadFilter(),t=a.currentTime+.5;o.type="sawtooth";b.type="bandpass";b.frequency.value=900;b.Q.value=7;g.gain.setValueAtTime(0,t);for(let i=0;i<34;i++){const u=i/34;o.frequency.setValueAtTime(38+Math.random()*34+u*46,t+u*1.5);g.gain.setValueAtTime(Math.random()<.35?0:.10*Math.sin(u*Math.PI)+.01,t+u*1.5)}g.gain.linearRampToValueAtTime(0,t+1.55);o.connect(b).connect(g).connect(m);o.start(t);o.stop(t+1.6);click(2.08,420,.8);click(2.2,560,.3);setTimeout(()=>a.close(),3600)}catch{}}
const light=id=>{if(!id||!S.ready){spot.style.opacity=0;return}const[a,b]=PTS[kind].spots[id].map(toRoom);spot.style.background=`radial-gradient(circle at ${(a[0]+b[0])/2}px ${(a[1]+b[1])/2}px,#0000 ${k*box[0]*.075}px,#0b070580 ${k*box[0]*.2}px)`;spot.style.opacity=1};
window.Sandook={state:S,still,ids:IDS,light,
 tags(o){TAG=o;for(const id of IDS){const b=o[id];b.onpointerenter=()=>light(id);b.onfocus=()=>b.matches(":focus-visible")&&light(id);b.onpointerleave=b.onblur=()=>light(null)}tags()},
 paint(t){if(t===S.name)return;S.name=t;for(const e of paints){const x=e.querySelector("text");const set=()=>{x.textContent=t;x.style.fontSize="";const w=x.getComputedTextLength?.()||0;x.style.fontSize=w>860?Math.max(60,150*860/w)+"px":"";e.classList.remove("wipe")};if(still)set();else{e.classList.add("wipe");clearTimeout(e._t);e._t=setTimeout(set,260)}}},
 open(now){if(!S.want&&!now)creak();S.want=1;S.pick=null;if(now)S.open=1;nudge();tags()},close(){S.want=0;S.pick=null;room.classList.remove("open");light(null);tags();nudge()},
 pick(id){return new Promise(r=>{if(still||!S.ready||S.open<.9||!seen||document.hidden)return r();S.pick=id;tags();light(null);const[a,b]=PTS[kind].spots[id].map(toRoom),x=(a[0]+b[0])/2,y=(a[1]+b[1])/2,W=room.clientWidth,H=room.clientHeight;const an=document.getElementById("push").animate([{transform:"none"},{transform:`translate(${W*(W>820?.66:.5)-x}px,${H*(W>820?.42:.3)-y}px) scale(2.5)`}],{duration:720,easing:"cubic-bezier(.6,0,.15,1)",fill:"forwards"});document.getElementById("push").style.transformOrigin=`${x}px ${y}px`;setTimeout(()=>{r();setTimeout(()=>an.cancel(),700)},600)})},
 back(){S.pick=null;for(const a of document.getElementById("push").getAnimations())a.cancel();fit();nudge()},portrait:id=>IDS.includes(id)?`film/things/${id}.webp`:""};
const hit=e=>{if(!S.want||S.open<.95||S.pick)return null;const r=room.getBoundingClientRect(),x=e.clientX-r.left,y=e.clientY-r.top;let best=null,bd=k*box[0]*(kind==="wide"?.075:.14);for(const id of IDS){const[a,b]=PTS[kind].spots[id].map(toRoom),d=Math.hypot(x-(a[0]+b[0])/2,y-(a[1]+b[1])/2);if(d<bd){bd=d;best=id}}return best};
cv.addEventListener("pointermove",e=>{if(e.pointerType==="touch")return;const id=hit(e);light(id);cv.style.cursor=id||!S.want?"pointer":"default"});cv.addEventListener("pointerleave",()=>light(null));
cv.addEventListener("click",e=>{const id=hit(e);if(id)dispatchEvent(new CustomEvent("sandook:pick",{detail:id}));else if(!S.want)dispatchEvent(new Event("sandook:knock"))});
new IntersectionObserver(e=>seen=e[0].isIntersecting).observe(cv);let rs;new ResizeObserver(()=>{if(S.ready)fit();clearTimeout(rs);rs=setTimeout(()=>{if(shape()!==kind)load()},200)}).observe(room);
load();if(!still)requestAnimationFrame(tick)
}

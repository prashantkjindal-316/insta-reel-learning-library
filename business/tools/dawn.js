/* The film behind First Chai. The paper opens and the sun comes up as you scroll. Real frames from Blender, with live steam off the glass. */
{
const cv=document.getElementById("dawn"),cx=cv.getContext("2d",{alpha:false}),room=document.getElementById("room"),say=room.querySelector(".say"),still=matchMedia("(prefers-reduced-motion: reduce)").matches,N=30;
const c=navigator.connection||{},thin=c.saveData||/2g/.test(c.effectiveType||""),two=n=>String(n).padStart(2,"0");let kind="",F=[],gen=0,p=still?1:0,seen=true,was=0,born=0;
const shape=()=>innerWidth/innerHeight>1.05?"wide":"tall",GL={wide:[.897,.205,.052],tall:[.721,.262,.10]};
const get=s=>new Promise((ok,no)=>{const i=new Image();i.onload=()=>i.decode?i.decode().then(()=>ok(i),()=>ok(i)):ok(i);i.onerror=()=>no(Error("no frame"));i.src=s});
async function load(){const k=shape();if(k===kind)return;kind=k;const g=++gen;F=[];const d=`film/dawn/${k}/d`,put=async n=>{try{const i=await get(d+two(n)+".webp");if(g===gen){F[n]=i;if(cv.width!==i.naturalWidth){cv.width=i.naturalWidth;cv.height=i.naturalHeight}if(still)draw(0)}}catch{}};
 await put(still?N-1:0);if(g!==gen)return;document.body.classList.add("live");if(still)return;await put(N-1);if(thin)return;const L=[];for(const s of[8,4,2,1])for(let i=0;i<N;i+=s)if(!L.includes(i)&&i&&i!==N-1)L.push(i);await Promise.all([0,1,2,3].map(async()=>{while(L.length&&g===gen)await put(L.shift())}))}
const goal=t=>{const run=room.offsetHeight-innerHeight,s=run>0?Math.min(1,Math.max(0,scrollY/run*1.12)):0,up=Math.min(1,(t-born)/2600);return Math.max(s,.20*(1-Math.pow(1-up,3)))};
const puffs=Array.from({length:16},(_,i)=>({t:i/16,s:Math.random()*7,w:.6+Math.random()*.8}));
function steam(t,dt){const[x,y,r]=GL[kind],W=cv.width,H=cv.height;cx.globalCompositeOperation="screen";for(const q of puffs){q.t+=dt*.17*q.w;if(q.t>1){q.t=0;q.s=Math.random()*7}const a=Math.sin(q.t*Math.PI)**1.4*.10,R=W*r*(.22+q.t*.75),X=W*x+Math.sin(t*.8+q.s+q.t*4)*W*r*.42*q.t,Y=H*y-q.t*H*(kind==="wide"?.24:.15),g=cx.createRadialGradient(X,Y,0,X,Y,R);g.addColorStop(0,`rgba(255,238,215,${a})`);g.addColorStop(1,"rgba(255,238,215,0)");cx.fillStyle=g;cx.fillRect(X-R,Y-R,R*2,R*2)}cx.globalCompositeOperation="source-over"}
function near(n,d){for(let i=n;i>=0&&i<N;i+=d)if(F[i])return i;return -1}
function draw(n){const dt=Math.min(.05,(n-was)/1000||0),t=n/1000;was=n;if(!still)p+=(goal(n)-p)*(1-Math.exp(-dt*7));const f=p*(N-1),a=near(Math.floor(f),-1),b=near(Math.ceil(f+.0001),1);if(a<0&&b<0)return;const A=F[a<0?b:a],B=b<0||b===a?0:F[b];cx.globalAlpha=1;cx.drawImage(A,0,0,cv.width,cv.height);if(B&&a>=0&&b-a<4){cx.globalAlpha=Math.min(1,Math.max(0,(f-a)/(b-a)));cx.drawImage(B,0,0,cv.width,cv.height);cx.globalAlpha=1}if(!still)steam(t,dt);room.style.setProperty("--p",p.toFixed(4));if(!still)say.style.visibility=p>.7?"hidden":""}
new IntersectionObserver(e=>seen=e[0].isIntersecting).observe(room);const tick=n=>{requestAnimationFrame(tick);born||(born=n);if(seen&&!document.hidden)draw(n)};
load();if(!still)requestAnimationFrame(tick);let rs;addEventListener("resize",()=>{clearTimeout(rs);rs=setTimeout(load,250)});window.Dawn={get p(){return p}};
}

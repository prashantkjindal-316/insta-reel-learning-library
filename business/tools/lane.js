/* The walk along the wall. Scrolling moves you sideways, and each lamp comes on when you reach it. */
{
const $=q=>document.querySelector(q),still=matchMedia("(prefers-reduced-motion: reduce)").matches,lane=$("#lane"),eye=$("#eye"),strip=$("#strip"),segs=[...document.querySelectorAll(".seg")],nav=[...document.querySelectorAll("#stops a")],N=segs.length,S={x:0,to:0,at:-1,in:false};
if(!still&&CSS.supports("overflow","clip")){
document.body.classList.add("walk");
const cv=$("#air"),cx=cv.getContext("2d");let W=1,H=1,sw=1,mx=0,px=0,was=0,seen=true;
const size=()=>{W=eye.clientWidth;H=eye.clientHeight;sw=segs[1].offsetWidth-1;const d=Math.min(1.5,devicePixelRatio||1);cv.width=W*d;cv.height=H*d;cx.setTransform(d,0,0,d,0,0);aim();S.x=S.to;place()};
/* you slow down in front of each niche, and move faster in between */
const ease=u=>{const i=Math.floor(u),f=u-i,g=Math.min(1,Math.max(0,(f-.17)/.66));return i+g*g*(3-2*g)},range=()=>lane.offsetHeight-H,top=()=>lane.getBoundingClientRect().top+scrollY,aim=()=>{S.to=ease(Math.min(N-1,Math.max(0,(scrollY-top())/range()*(N-1))))},stop=i=>top()+range()*i/(N-1);
/* on a wide screen the wall starts at the left edge and stops at the right edge, so you never see past its end */
const shift=x=>{const m=Math.max(0,(W/sw-1)/2),c=x+Math.max(0,1-x)*m-Math.max(0,x-N+2)*m;return Math.min(Math.max(c,Math.min(m,(N-1)/2)),Math.max(N-1-m,(N-1)/2))-x};
function place(){const c=S.x+shift(S.x);strip.style.transform=`translate3d(${W/2-(c+.5)*sw}px,0,0)`;segs.forEach((s,i)=>{const d=i-c;if(Math.abs(d)<2)s.style.setProperty("--p",(d*1.6+px*.5).toFixed(3))});
 const i=Math.round(S.x);if(Math.abs(S.x-i)<.34&&S.at!==i){S.at=i;segs.forEach((s,k)=>s.classList.toggle("here",k===i));segs[i].classList.add("on");nav.forEach((a,k)=>{if(k+1===i)a.setAttribute("aria-current","true");else a.removeAttribute("aria-current")});if(i)nav[i-1].classList.add("y")}else if(Math.abs(S.x-S.at)>=.34&&S.at>=0){segs[S.at].classList.remove("here");S.at=-1}}
/* moths and dust in the light */
const M=Array.from({length:5},(_,i)=>({a:i*1.7,r:.5+i*.16,s:1.6+i*.5,y:i*.9})),D=Array.from({length:46},()=>({x:Math.random(),y:Math.random(),z:Math.random(),a:Math.random()*7}));
function air(t){cx.clearRect(0,0,W,H);const c=S.x+shift(S.x),h=H/1360;for(let i=Math.max(0,Math.floor(c)-1);i<Math.min(N,c+2);i++){if(!segs[i].classList.contains("on"))continue;const lx=W/2+(i-c)*sw,ly=100*h;if(lx<-300||lx>W+300)continue;
  cx.globalCompositeOperation="lighter";const g=cx.createRadialGradient(lx,ly,0,lx,ly,H*.17);g.addColorStop(0,"rgba(255,206,130,.5)");g.addColorStop(.12,"rgba(255,180,90,.2)");g.addColorStop(1,"rgba(255,160,60,0)");cx.fillStyle=g;cx.fillRect(lx-H*.2,ly-H*.2,H*.4,H*.4);
  for(const d of D){const y=(d.y+t*.006*(d.z+.3))%1,sp=(.05+y*.33)*H,x=lx+(d.x-.5+Math.sin(t*.2+d.a)*.06)*2*sp,yy=ly+y*H*.6,al=(.1+.4*d.z)*(1-y)*(.6+.4*Math.sin(t*1.3+d.a));cx.fillStyle=`rgba(255,220,165,${al})`;const r=(.5+d.z*1.3)*H/900;cx.beginPath();cx.arc(x,yy,r,0,7);cx.fill()}
  cx.globalCompositeOperation="source-over";for(const m of M){const a=t*m.s+m.a+i,rr=H*.045*m.r*(1.4+Math.sin(t*2.3+m.a)),x=lx+Math.cos(a)*rr*1.7+Math.sin(t*5+m.a)*4,y=ly+14*h+Math.sin(a*1.3+m.y)*rr,f=Math.abs(Math.sin(t*26+m.a)),w=H/900*5.4;cx.fillStyle="rgba(250,226,186,.85)";cx.beginPath();cx.ellipse(x-w*.35*f,y,w*.5*f+.4,w*.36,.5,0,7);cx.ellipse(x+w*.35*f,y,w*.5*f+.4,w*.36,-.5,0,7);cx.fill()}}}
let af=0;const tick=n=>{requestAnimationFrame(tick);if(!seen||document.hidden||S.in)return;const dt=Math.min(.05,(n-was)/1000||0);was=n;const k=1-Math.exp(-dt*9),o=S.x,q=px;S.x+=(S.to-S.x)*k;px+=(mx-px)*(1-Math.exp(-dt*5));if(Math.abs(S.to-S.x)<.0004)S.x=S.to;if(S.x!==o||Math.abs(px-q)>.0005)place();if(n-af>30){af=n;air(n/1000)}};
const goTo=i=>scrollTo({top:stop(i),behavior:"smooth"});
addEventListener("scroll",aim,{passive:true});new ResizeObserver(size).observe(eye);eye.addEventListener("pointermove",e=>{if(e.pointerType!=="touch")mx=(.5-e.clientX/W)*2});new IntersectionObserver(e=>seen=e[0].isIntersecting).observe(eye);
document.addEventListener("click",e=>{const a=e.target.closest("a");if(!a)return;const h=a.getAttribute("href");if(h&&h.startsWith("#s-")){e.preventDefault();goTo(segs.findIndex(s=>"#"+s.id===h));return}
 if(a.target==="_blank"||!a.classList.contains("go")||e.ctrlKey||e.metaKey||e.shiftKey||e.button)return;e.preventDefault();S.in=true;const c=S.x+shift(S.x),i=segs.indexOf(a.closest(".seg")),X=W/2+(i-c)*sw,Y=H*.47;eye.style.transformOrigin=`${X}px ${Y}px`;eye.animate([{transform:"none"},{transform:"scale(2.6)"}],{duration:620,easing:"cubic-bezier(.6,0,.2,1)",fill:"forwards"});$("#dark").animate([{opacity:0},{opacity:0,offset:.35},{opacity:1}],{duration:600,fill:"forwards"});setTimeout(()=>{location.href=a.href;setTimeout(lift,3500)},560)});
/* keys. Tab to a tool and the wall comes to you */
strip.addEventListener("focusin",e=>{if(!e.target.matches(":focus-visible"))return;const i=segs.indexOf(e.target.closest(".seg"));if(i>=0&&Math.abs(S.to-i)>.3)scrollTo({top:stop(i),behavior:"instant"})});
addEventListener("keydown",e=>{if(e.altKey||e.ctrlKey||e.metaKey||!seen)return;const d=e.key==="ArrowRight"?1:e.key==="ArrowLeft"?-1:0;if(d){e.preventDefault();goTo(Math.min(N-1,Math.max(0,Math.round(S.to)+d)))}});
/* swipe sideways on a phone also walks */
let sx=0,sy=0;eye.addEventListener("touchstart",e=>{sx=e.touches[0].clientX;sy=e.touches[0].clientY},{passive:true});eye.addEventListener("touchend",e=>{const dx=e.changedTouches[0].clientX-sx,dy=e.changedTouches[0].clientY-sy;if(Math.abs(dx)>46&&Math.abs(dx)>Math.abs(dy)*1.6)goTo(Math.min(N-1,Math.max(0,Math.round(S.to)+(dx<0?1:-1))))},{passive:true});
const lift=()=>{S.in=false;for(const x of[eye,$("#dark")])for(const a of x.getAnimations())a.cancel()};addEventListener("pageshow",e=>{if(e.persisted)lift()});
size();const h=segs.findIndex(s=>"#"+s.id===location.hash);if(h>0)scrollTo(0,stop(h));requestAnimationFrame(tick);
}
window.Lane=S;
}

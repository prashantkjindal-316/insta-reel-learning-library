/* The walk down the lane. Scrolling moves your feet, and you turn to each stall as you reach it. The 3D comes in after the words. */
{
const $=q=>document.querySelector(q),still=matchMedia("(prefers-reduced-motion: reduce)").matches,lane=$("#lane"),eye=$("#eye"),segs=[...document.querySelectorAll(".seg")],nav=[...document.querySelectorAll("#stops a")],N=segs.length,S={x:0,to:0,at:-1,in:false,d3:null};
if(!still&&CSS.supports("overflow","clip")){
document.body.classList.add("walk");let H=1,was=0,seen=true;
/* you slow down in front of each stall, and move faster in between */
const ease=u=>{const i=Math.floor(u),f=u-i,g=Math.min(1,Math.max(0,(f-.17)/.66));return i+g*g*(3-2*g)},range=()=>lane.offsetHeight-H,top=()=>lane.getBoundingClientRect().top+scrollY,aim=()=>{S.to=ease(Math.min(N-1,Math.max(0,(scrollY-top())/range()*(N-1))));if(S.d3)S.d3.to=S.to},stop=i=>top()+range()*i/(N-1),size=()=>{H=eye.clientHeight;aim()};
function place(){const i=Math.round(S.x);if(Math.abs(S.x-i)<.3&&S.at!==i){S.at=i;segs.forEach((s,k)=>s.classList.toggle("here",k===i));segs[i].classList.add("on");nav.forEach((a,k)=>{if(k+1===i)a.setAttribute("aria-current","true");else a.removeAttribute("aria-current")});if(i)nav[i-1].classList.add("y")}else if(Math.abs(S.x-S.at)>=.3&&S.at>=0){segs[S.at].classList.remove("here");S.at=-1}}
const tick=n=>{requestAnimationFrame(tick);if(!seen||document.hidden||S.in)return;const dt=Math.min(.05,(n-was)/1000||0);was=n;const o=S.x;S.x+=(S.to-S.x)*(1-Math.exp(-dt*5.5));if(Math.abs(S.to-S.x)<.0004)S.x=S.to;if(S.x!==o||S.at<0)place()};
/* a long way is walked quickly, one stall at a time is walked slowly */
let gone=0;const goTo=i=>{const a=scrollY,b=stop(i),t0=performance.now(),d=Math.min(2600,700+Math.abs(b-a)/H*330),id=++gone;const f=n=>{if(id!==gone)return;const u=Math.min(1,(n-t0)/d),e=u<.5?2*u*u:1-(-2*u+2)**2/2;scrollTo({top:a+(b-a)*e,behavior:"instant"});if(u<1)requestAnimationFrame(f)};requestAnimationFrame(f)};for(const e of["wheel","touchstart","pointerdown"])addEventListener(e,()=>gone++,{passive:true,capture:true});
const enter=a=>{S.in=true;const i=segs.indexOf(a.closest(".seg"));S.d3?.enter(i);$("#dark").animate([{opacity:0},{opacity:0,offset:.3},{opacity:1}],{duration:640,fill:"forwards"});setTimeout(()=>{location.href=a.href;setTimeout(lift,3500)},600)};
addEventListener("scroll",aim,{passive:true});new ResizeObserver(size).observe(eye);new IntersectionObserver(e=>seen=e[0].isIntersecting).observe(eye);
document.addEventListener("click",e=>{const a=e.target.closest("a");if(!a)return;const h=a.getAttribute("href");if(h&&h.startsWith("#s-")){e.preventDefault();goTo(segs.findIndex(s=>"#"+s.id===h));return}
 if(a.target==="_blank"||!a.classList.contains("go")||e.ctrlKey||e.metaKey||e.shiftKey||e.button)return;e.preventDefault();enter(a)});
/* keys. Tab to a tool and you are standing at it */
$("#strip").addEventListener("focusin",e=>{if(!e.target.matches(":focus-visible"))return;const i=segs.indexOf(e.target.closest(".seg"));if(i>=0&&Math.abs(S.to-i)>.3){gone++;scrollTo({top:stop(i),behavior:"instant"});aim()}});
addEventListener("keydown",e=>{if(e.altKey||e.ctrlKey||e.metaKey||!seen)return;const d=e.key==="ArrowRight"?1:e.key==="ArrowLeft"?-1:0;if(d){e.preventDefault();goTo(Math.min(N-1,Math.max(0,Math.round(S.to)+d)))}});
/* swipe sideways on a phone also walks */
let sx=0,sy=0;eye.addEventListener("touchstart",e=>{sx=e.touches[0].clientX;sy=e.touches[0].clientY},{passive:true});eye.addEventListener("touchend",e=>{const dx=e.changedTouches[0].clientX-sx,dy=e.changedTouches[0].clientY-sy;if(Math.abs(dx)>46&&Math.abs(dx)>Math.abs(dy)*1.6)goTo(Math.min(N-1,Math.max(0,Math.round(S.to)+(dx<0?1:-1))))},{passive:true});
const lift=()=>{S.in=false;S.d3?.back();for(const a of $("#dark").getAnimations())a.cancel()};addEventListener("pageshow",e=>{if(e.persisted)lift()});
size();const h=segs.findIndex(s=>"#"+s.id===location.hash);if(h>0){scrollTo(0,stop(h));aim();S.x=S.to}place();requestAnimationFrame(tick);
/* the lane itself */
const wake=()=>{const j=document.createElement("script");j.src="lane3d.js";j.onload=async()=>{try{await Promise.race([Promise.all([document.fonts.load('40px "Rozha One"'),document.fonts.load('700 40px Khand')]),new Promise(r=>setTimeout(r,2500))]);S.d3=Lane3D($("#scene"),{pick:i=>{if(S.at===i)segs[i].querySelector(".go").click();else goTo(i)}});S.d3.jump(S.x);S.d3.to=S.to;document.documentElement.classList.add("three")}catch(e){S.d3=null}};document.body.append(j)};
if(document.readyState==="complete")setTimeout(wake,60);else addEventListener("load",()=>setTimeout(wake,60),{once:true});
}
window.Lane=S;
}

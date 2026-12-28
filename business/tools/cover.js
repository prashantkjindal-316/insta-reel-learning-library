/* The air in front of each cover: petals, dust in the window light, a breathing spotlight, a guard's lamp. And the picture leans a little when you move. */
{
const c=document.querySelector(".cover");if(c){
const kind=c.dataset.air,pic=c.querySelector("picture"),still=matchMedia("(prefers-reduced-motion: reduce)").matches;
if(!still){
const cv=document.createElement("canvas");cv.id="cvair";cv.setAttribute("aria-hidden","true");pic.after(cv);const x=cv.getContext("2d");let W=1,H=1,mx=0,px=0,seen=true,was=0,r=Math.random;
new ResizeObserver(()=>{const d=Math.min(1.5,devicePixelRatio||1);W=c.clientWidth;H=c.clientHeight;cv.width=W*d;cv.height=H*d;x.setTransform(d,0,0,d,0,0)}).observe(c);new IntersectionObserver(e=>seen=e[0].isIntersecting).observe(c);
c.addEventListener("pointermove",e=>{if(e.pointerType!=="touch")mx=e.clientX/W-.5});
const N={petals:26,dust:70,spot:60,station:40}[kind]||40,P=Array.from({length:N},()=>({x:r(),y:r(),z:.35+r()*.9,a:r()*7,s:.6+r()}));
/* a petal is a curled drop, lighter at its tip */
const petal=(p,t)=>{const s=(7+p.z*11)*Math.min(1.3,W/1100+.45),f=Math.sin(t*1.7*p.s+p.a);x.save();x.translate(p.x*W,p.y*H);x.rotate(p.a+t*.5*p.s);x.scale(1,.25+.75*Math.abs(f));const g=x.createLinearGradient(-s,0,s,0);g.addColorStop(0,"#a83a04");g.addColorStop(.55,"#ee7d0c");g.addColorStop(1,"#ffbe3a");x.fillStyle=g;x.globalAlpha=p.z>1.1?.55:.95;if(p.z>1.1)x.filter="blur(2.5px)";x.beginPath();x.moveTo(-s,0);x.bezierCurveTo(-s*.2,-s*.8,s*.8,-s*.7,s,0);x.bezierCurveTo(s*.8,s*.5,-s*.2,s*.55,-s,0);x.fill();x.restore()};
const mote=(p,t,col,w=1)=>{x.fillStyle=col;x.globalAlpha=(.12+.38*p.z)*(.55+.45*Math.sin(t*1.1*p.s+p.a))*w;x.beginPath();x.arc(p.x*W,p.y*H,.6+p.z*1.5,0,7);x.fill()};
const tick=n=>{requestAnimationFrame(tick);if(!seen||document.hidden)return;const dt=Math.min(.05,(n-was)/1000||0),t=n/1000;was=n;px+=(mx-px)*(1-Math.exp(-dt*4));const sy=Math.min(H,Math.max(0,scrollY));pic.style.transform=`translate3d(${-px*W*.014}px,${sy*.22}px,0) scale(1.03)`;x.clearRect(0,0,W,H);
 for(const p of P){if(kind==="petals"){p.y+=dt*.045*(.6+p.z);p.x+=Math.sin(t*.7*p.s+p.a)*dt*.018-px*dt*.03;if(p.y>1.08){p.y=-.08;p.x=r()}petal(p,t)}else{p.y-=dt*.008*p.s;p.x+=dt*.006*Math.sin(t*.3+p.a);if(p.y<0)p.y=1;if(kind==="dust")mote(p,t,"#ffeccb",p.x+p.y*.6>.55?1:.25);else if(kind==="spot")mote(p,t,"#fff0c4",Math.hypot((p.x-.77)*W,(p.y-.5)*H)<H*.55?1.2:.12);else mote(p,t,"#ffd9a0",.7)}}x.globalAlpha=1};
requestAnimationFrame(tick)}}
}

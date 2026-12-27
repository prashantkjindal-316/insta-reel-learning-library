// The painted tin trunk on the Phir Kya Hua page. Source for ../sandook.js.
// Build it again after a change:  npx esbuild sandook.js --bundle --minify --format=iife --outfile=../sandook.js
import{Scene,PerspectiveCamera,WebGLRenderer,Color,HemisphereLight,SpotLight,PointLight,Mesh,Group,BufferGeometry,Float32BufferAttribute,BoxGeometry,CylinderGeometry,ConeGeometry,SphereGeometry,PlaneGeometry,TorusGeometry,ExtrudeGeometry,Shape,CatmullRomCurve3,TubeGeometry,MeshStandardMaterial,MeshBasicMaterial,PointsMaterial,Points,CanvasTexture,SRGBColorSpace,ACESFilmicToneMapping,PMREMGenerator,Vector3,Vector2,Raycaster,DoubleSide,AdditiveBlending,PCFSoftShadowMap}from"three";
import{RoundedBoxGeometry}from"three/examples/jsm/geometries/RoundedBoxGeometry.js";
import{RoomEnvironment}from"three/examples/jsm/environments/RoomEnvironment.js";

const canvas=document.getElementById("sandook"),still=matchMedia("(prefers-reduced-motion: reduce)").matches,phone=matchMedia("(pointer: coarse)").matches;
const lerp=(a,b,t)=>a+(b-a)*t,clamp=(v,a,b)=>Math.max(a,Math.min(b,v)),out=t=>1-Math.pow(1-t,3),back=t=>{const c=1.4;return 1+(c+1)*Math.pow(t-1,3)+c*Math.pow(t-1,2)},io=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;
let seed=11;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647;
const R='"Rozha One",Mukta,serif',H='Kalam,Mukta,cursive';

let scene,camera,renderer,spot,hemi,inner,lid,trunk,face,faceTex,shaft,motes,cloth,brush,things=[],ratio=phone?1.5:1.75,W=1,Hh=1,tall=false;
const S={open:0,want:0,t:0,name:"",old:"",paint:1,pick:null,pickT:0,px:0,py:0,cx:0,cy:0,hover:null,ready:false};

function tex(w,h,draw){const c=document.createElement("canvas");c.width=w;c.height=h;draw(c.getContext("2d"),w,h);const t=new CanvasTexture(c);t.colorSpace=SRGBColorSpace;t.anisotropy=8;return t}
const std=(color,rough=.6,metal=0,more={})=>new MeshStandardMaterial({color,roughness:rough,metalness:metal,...more});
function put(p,geo,mat,x=0,y=0,z=0,rx=0,ry=0,rz=0){const m=new Mesh(geo,mat);m.position.set(x,y,z);m.rotation.set(rx,ry,rz);m.castShadow=m.receiveShadow=true;p.add(m);return m}

/* flowers the way trunk painters do them: three strokes and a dot */
function rose(x,cx,cy,r,a="#e23b6d",b="#ffd3df"){x.save();x.translate(cx,cy);for(let i=0;i<8;i++){x.rotate(Math.PI/4);x.fillStyle=i%2?a:"#c7264f";x.beginPath();x.ellipse(r*.55,0,r*.55,r*.36,0,0,7);x.fill()}x.fillStyle=a;x.beginPath();x.arc(0,0,r*.55,0,7);x.fill();x.strokeStyle=b;x.lineWidth=r*.11;x.lineCap="round";for(let i=0;i<3;i++){x.beginPath();x.arc(0,0,r*(.16+i*.17),i*1.9,i*1.9+2.5);x.stroke()}x.restore()}
function leaf(x,cx,cy,r,a){x.save();x.translate(cx,cy);x.rotate(a);x.fillStyle="#2fa36b";x.beginPath();x.moveTo(0,0);x.quadraticCurveTo(r*.6,-r*.5,r*1.5,0);x.quadraticCurveTo(r*.6,r*.5,0,0);x.fill();x.strokeStyle="#bff0c9";x.lineWidth=r*.07;x.beginPath();x.moveTo(r*.15,0);x.lineTo(r*1.25,0);x.stroke();x.restore()}
function spray(x,cx,cy,s,flip=1){for(const[a,k]of[[-2.5,1],[-1.9,.8],[2.6,.95],[1.7,.8],[.25,.85],[-.5,.7]])leaf(x,cx+Math.cos(a)*s*.6*flip,cy+Math.sin(a)*s*.5,s*.62*k,flip>0?a:Math.PI-a);rose(x,cx,cy,s);rose(x,cx+s*1.35*flip,cy+s*.5,s*.55,"#ff9f1c","#fff0c2");rose(x,cx-s*1.1*flip,cy-s*.62,s*.46,"#fff6e3","#e23b6d")}
function panel(x,w,h){const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,"#1f62b5");g.addColorStop(1,"#154a90");x.fillStyle=g;x.fillRect(0,0,w,h);x.strokeStyle="#ffc83d";x.lineWidth=12;x.strokeRect(20,20,w-40,h-40);x.lineWidth=3;x.strokeStyle="#fff1c9";x.strokeRect(36,36,w-72,h-72);
 for(let i=0;i<34;i++){x.fillStyle=i%2?"#ffc83d":"#ff6f91";x.beginPath();x.arc(60+i*(w-120)/33,52,5.5,0,7);x.arc(60+i*(w-120)/33,h-52,5.5,0,7);x.fill()}}
function drawFace(){const c=faceTex.image,x=c.getContext("2d"),w=c.width,h=c.height;panel(x,w,h);spray(x,178,h/2+6,62,1);spray(x,w-178,h/2+6,62,-1);
 const word=(t,k0,k1)=>{if(!t||k1<=k0)return;let z=172;x.font=`400 ${z}px ${R}`;while(x.measureText(t).width>w-600&&z>54){z-=6;x.font=`400 ${z}px ${R}`}x.textAlign="center";x.textBaseline="middle";const tw=x.measureText(t).width+70;x.save();x.beginPath();x.rect(w/2-tw/2+tw*k0,0,tw*(k1-k0),h);x.clip();for(let i=9;i>0;i--){x.fillStyle="#7c1033";x.fillText(t,w/2+i,h/2+10+i)}x.fillStyle="#ffe07a";x.fillText(t,w/2,h/2+10);x.restore();return tw};
 const k=clamp(S.paint,0,1);word(S.old,k,1);const tw=word(S.name,0,k)||600;S.bx=(tw*(k-.5))/w*3.12;faceTex.needsUpdate=true}

function buildTrunk(){trunk=new Group();const blue=std(0x1b57a5,.42,.45),dark=std(0x0f3465,.5,.4),brass=std(0xe0a83a,.28,.95),lining=new MeshStandardMaterial({map:tex(512,256,(x,w,h)=>{x.fillStyle="#e9b7a0";x.fillRect(0,0,w,h);for(let i=0;i<16;i++)for(let j=0;j<8;j++){x.fillStyle=(i+j)%2?"#d98c7c":"#f4d3b8";x.beginPath();x.arc(16+i*32,16+j*32,6,0,7);x.fill()}}),roughness:.9});
 const w=3.4,h=1.45,d=1.95,t=.07;
 put(trunk,new BoxGeometry(w,t,d),dark,0,t/2,0);put(trunk,new BoxGeometry(w,h,t),blue,0,h/2,d/2);put(trunk,new BoxGeometry(w,h,t),blue,0,h/2,-d/2);put(trunk,new BoxGeometry(t,h,d),blue,w/2,h/2,0);put(trunk,new BoxGeometry(t,h,d),blue,-w/2,h/2,0);
 put(trunk,new PlaneGeometry(w-.1,h-.1),lining,0,h/2,-d/2+t/2+.01);for(const s of[-1,1])put(trunk,new PlaneGeometry(d-.1,h-.1),lining,s*(w/2-t/2-.01),h/2,0,0,-s*Math.PI/2);
 faceTex=tex(1280,500,()=>{});face=put(trunk,new PlaneGeometry(3.2,1.25),std(0xffffff,.42,.12,{map:faceTex}),0,h/2,d/2+t/2+.006);drawFace();
 for(const sx of[-1,1])for(const sy of[0,1])for(const sz of[-1,1]){put(trunk,new RoundedBoxGeometry(.3,.3,.05,2,.02),brass,sx*(w/2-.11),sy*(h-.24)+.12,sz*(d/2+.05));put(trunk,new RoundedBoxGeometry(.05,.3,.3,2,.02),brass,sx*(w/2+.05),sy*(h-.24)+.12,sz*(d/2-.11))}
 for(const sx of[-1,1]){put(trunk,new TorusGeometry(.24,.035,8,20,Math.PI),brass,sx*(w/2+.09),.72,0,0,sx*Math.PI/2,Math.PI);put(trunk,new BoxGeometry(.05,.12,.62),brass,sx*(w/2+.05),.74,0)}
 for(const sx of[-1,1])for(const sz of[-1,1])put(trunk,new CylinderGeometry(.1,.12,.1,12),dark,sx*1.45,-.05,sz*.75);
 lid=new Group();lid.position.set(0,h,-d/2);const L=new Group();L.position.set(0,0,d/2);lid.add(L);
 put(L,new RoundedBoxGeometry(w+.1,.36,d+.1,3,.07),blue,0,.18,0);put(L,new BoxGeometry(w+.14,.08,d+.14),brass,0,.05,0);
 const top=tex(1024,560,(x,w,h)=>{panel(x,w,h);spray(x,w/2,h/2,92,1);spray(x,190,h/2,52,-1);spray(x,w-190,h/2,52,1)});put(L,new PlaneGeometry(3.15,1.72),std(0xffffff,.42,.12,{map:top}),0,.366,0,-Math.PI/2);
 // the inside of the lid. Every family stuck something there
 const ins=tex(1280,720,(x,w,h)=>{x.fillStyle="#f3c9a8";x.fillRect(0,0,w,h);for(let i=0;i<40;i++)for(let j=0;j<23;j++){x.fillStyle=(i+j)%2?"rgba(203,96,86,.32)":"rgba(255,240,214,.6)";x.beginPath();x.arc(16+i*32,16+j*32,5,0,7);x.fill()}
  const ph=(X,Y,a,W,H,f)=>{x.save();x.translate(X,Y);x.rotate(a);x.fillStyle="rgba(60,20,10,.28)";x.fillRect(-W/2+8,-H/2+10,W,H);x.fillStyle="#fdf6e6";x.fillRect(-W/2,-H/2,W,H);const g=x.createLinearGradient(0,-H/2,0,H/2);g.addColorStop(0,"#b99c78");g.addColorStop(1,"#7b6049");x.fillStyle=g;x.fillRect(-W/2+14,-H/2+14,W-28,H-28);x.beginPath();x.rect(-W/2+14,-H/2+14,W-28,H-28);x.clip();f(W,H);x.restore()};
  const who=(X,Y,s,sari)=>{x.fillStyle="#3b2b20";x.beginPath();x.ellipse(X,Y+s*1.9,s*1.05,s*1.35,0,0,7);x.fill();x.fillStyle="#c9a57d";x.beginPath();x.arc(X,Y,s*.52,0,7);x.fill();x.fillStyle="#261a13";x.beginPath();x.arc(X,Y-s*.1,s*.58,Math.PI,0);x.fill();if(sari){x.fillStyle="#e8d6b8";x.beginPath();x.arc(X,Y-s*.02,s*.74,Math.PI*.98,Math.PI*2.02);x.arc(X,Y+s*.12,s*.52,0,Math.PI,true);x.fill()}};
  ph(228,360,-.09,300,390,(W,H)=>{who(-52,-36,62,true);who(62,-52,66)});ph(1062,344,.08,310,300,(W,H)=>{who(-84,4,44);who(0,-24,50,true);who(84,8,42)});
  x.textAlign="center";x.textBaseline="middle";x.fillStyle="#8d1c3a";x.font=`400 132px ${R}`;x.fillText("फिर",640,232);x.fillText("क्या हुआ?",640,372);x.font=`400 46px ${H}`;x.fillStyle="#5b2a1f";x.fillText("and then what happened?",640,486);
  for(const[X,Y]of[[470,120],[812,126],[486,602],[800,606]])rose(x,X,Y,26)});
 put(L,new PlaneGeometry(3.24,1.8),new MeshStandardMaterial({map:ins,roughness:.92}),0,-.002,0,Math.PI/2);
 for(const sx of[-.95,.95]){put(L,new BoxGeometry(.2,.34,.05),brass,sx,.02,d/2+.1);put(trunk,new RoundedBoxGeometry(.26,.2,.07,2,.02),brass,sx,h-.2,d/2+.07)}
 trunk.add(lid);
 cloth=put(trunk,new PlaneGeometry(3.1,1.7),new MeshBasicMaterial({map:tex(256,256,(x,w,h)=>{const g=x.createRadialGradient(w/2,h/2,4,w/2,h/2,w*.62);g.addColorStop(0,"#fff3c4");g.addColorStop(.5,"#ffb84a");g.addColorStop(1,"#a83d18");x.fillStyle=g;x.fillRect(0,0,w,h)})}),0,.35,0,-Math.PI/2);cloth.castShadow=cloth.receiveShadow=false;
 // the brush that paints the name
 brush=new Group();put(brush,new CylinderGeometry(.03,.045,.85,10),std(0x9a4a25,.5),0,.5,0);put(brush,new CylinderGeometry(.05,.05,.16,10),brass,0,.06,0);put(brush,new ConeGeometry(.05,.17,10),std(0xffd24d,.7),0,-.1,0,Math.PI);brush.rotation.set(.5,0,-.5);brush.visible=false;trunk.add(brush);
 trunk.position.y=.1;scene.add(trunk)}

/* the eight things in the trunk */
const MAKE={
 bachpan(g){const s=new Shape();s.moveTo(0,.62);s.lineTo(.56,.02);s.lineTo(0,-.55);s.lineTo(-.56,.02);const m=tex(256,256,(x,w,h)=>{x.fillStyle="#e5265e";x.fillRect(0,0,w,h);x.fillStyle="#ffc83d";x.beginPath();x.moveTo(w/2,0);x.lineTo(w,h/2);x.lineTo(w/2,h);x.fill();x.fillStyle="#1b57a5";x.beginPath();x.arc(w/2,h/2,46,0,7);x.fill();x.fillStyle="#fff";x.beginPath();x.arc(w/2,h/2,18,0,7);x.fill()});m.repeat.set(.85,.85);m.offset.set(.5,.5);
  put(g,new ExtrudeGeometry(s,{depth:.012,bevelEnabled:false}),std(0xffffff,.75,0,{map:m,side:DoubleSide}));put(g,new CylinderGeometry(.012,.012,1.16,6),std(0x7a4a25),0,.03,.02);const c=new CatmullRomCurve3([new Vector3(-.55,.02,.02),new Vector3(0,.16,.05),new Vector3(.55,.02,.02)]);put(g,new TubeGeometry(c,14,.01,5),std(0x7a4a25));
  for(let i=1;i<5;i++){const b=put(g,new ConeGeometry(.075,.14,4),std(i%2?0xffc83d:0xe5265e,.8),Math.sin(i)*.07,-.55-i*.13,0,0,0,i%2?1.57:-1.57);b.userData.tail=i}},
 ghar(g){const br=std(0xd9a23a,.28,.9);put(g,new CylinderGeometry(.3,.34,.2,20),br,0,-.42,0);put(g,new CylinderGeometry(.16,.24,.1,20),br,0,-.27,0);put(g,new SphereGeometry(.25,20,14).scale(1,1.18,1),new MeshStandardMaterial({color:0xfff0c8,transparent:true,opacity:.34,roughness:.08}),0,.02,0);const f=put(g,new SphereGeometry(.075,12,10).scale(1,1.9,1),new MeshBasicMaterial({color:0xffc14a}),0,-.05,0);f.userData.flame=1;f.castShadow=false;put(g,new CylinderGeometry(.18,.13,.14,20),br,0,.34,0);put(g,new CylinderGeometry(.07,.12,.08,14),br,0,.45,0);for(const s of[-1,1])put(g,new CylinderGeometry(.02,.02,.76,8),br,s*.32,-.02,0);put(g,new TorusGeometry(.32,.018,8,22,Math.PI),br,0,.36,0)},
 school(g){const wd=std(0xa8642e,.7);put(g,new BoxGeometry(1,.09,.07),wd,0,.38,0);put(g,new BoxGeometry(1,.09,.07),wd,0,-.38,0);for(const s of[-1,1])put(g,new BoxGeometry(.09,.85,.07),wd,s*.47,0,0);put(g,new BoxGeometry(.9,.7,.04),std(0x20262b,.85,0),0,0,-.005);put(g,new PlaneGeometry(.86,.66),new MeshStandardMaterial({map:tex(430,330,(x,w,h)=>{x.fillStyle="#20262b";x.fillRect(0,0,w,h);x.fillStyle="#f3f1e6";x.textAlign="center";x.font=`400 118px ${H}`;x.fillText("अ आ इ",w/2,142);x.font=`400 84px ${H}`;x.fillText("२ + २ = ४",w/2,268)}),roughness:.9}),0,0,.022);put(g,new CylinderGeometry(.028,.028,.3,8),std(0xfafafa,.9),.36,-.3,.07,0,0,1.1)},
 radio(g){const wd=std(0x7a3a1c,.35,.05);put(g,new RoundedBoxGeometry(1.15,.7,.36,3,.07),wd);put(g,new PlaneGeometry(1.03,.58),std(0xffffff,.6,0,{map:tex(560,316,(x,w,h)=>{x.fillStyle="#e9d6a6";x.fillRect(0,0,w,h);x.fillStyle="#b98d4d";for(let i=0;i<36;i++)for(let j=0;j<18;j++)if((i+j)%2)x.fillRect(14+i*7.4,14+j*11,5,8);x.fillStyle="#17352c";x.fillRect(300,22,238,112);x.strokeStyle="#ffc83d";x.lineWidth=5;x.strokeRect(300,22,238,112);x.fillStyle="#ffe9a8";x.font="600 25px Mukta";x.fillText("दिल्ली  लाहौर  सीलोन",312,66);for(let i=0;i<20;i++)x.fillRect(314+i*11,84,2,i%5?13:25);x.fillStyle="#ff4d3d";x.fillRect(430,72,5,54)})}),0,0,.183);for(const s of[.16,.43])put(g,new CylinderGeometry(.09,.1,.09,20),std(0xe0c07a,.3,.7),s,-.15,.22,Math.PI/2);const an=put(g,new CylinderGeometry(.01,.014,.85,6),std(0xe8edf0,.2,1),.42,.7,-.08,0,0,-.35);an.userData.ant=1},
 kaam(g){const st=std(0xdfe6ea,.2,1);for(let i=0;i<3;i++){put(g,new CylinderGeometry(.33,.33,.27,28),st,0,-.36+i*.3,0);put(g,new TorusGeometry(.335,.018,8,28),st,0,-.225+i*.3,0,Math.PI/2)}put(g,new SphereGeometry(.33,24,8,0,Math.PI*2,0,Math.PI/2).scale(1,.35,1),st,0,.38,0);for(const s of[-1,1])put(g,new BoxGeometry(.03,.98,.11),st,s*.36,.02,0);const h=new CatmullRomCurve3([new Vector3(-.36,.5,0),new Vector3(-.2,.68,0),new Vector3(.2,.68,0),new Vector3(.36,.5,0)]);put(g,new TubeGeometry(h,16,.028,8),st)},
 shaadi(g){const C=[0xd81b60,0xe0a83a,0x12805c,0xe0a83a,0xd81b60,0xd81b60,0xe0a83a,0x12805c,0xe0a83a,0xd81b60];const k=new Group();C.forEach((c,i)=>put(k,new TorusGeometry(.42,i%4==1?.034:.026,10,42),c===0xe0a83a?std(c,.22,1):std(c,.12,.15),0,0,(i-4.5)*.064));k.rotation.set(-.35,.62,0);g.add(k)},
 hum(g){const a=std(0xffc83d,.45),b=std(0xe5265e,.45),c=std(0x1b8a6b,.45);put(g,new SphereGeometry(.3,24,12,0,Math.PI*2,0,Math.PI/2),a,0,.24,0);put(g,new SphereGeometry(.3,24,12,0,Math.PI*2,Math.PI/2,Math.PI/2),b,0,.24,0);put(g,new TorusGeometry(.3,.028,8,28),std(0xfff6e3,.5),0,.24,0,Math.PI/2);for(let i=0;i<7;i++)put(g,new SphereGeometry(.036,8,8),c,Math.cos(i*.9)*.22,.42,Math.sin(i*.9)*.22);put(g,new CylinderGeometry(.045,.045,.5,12),c,0,-.28,0);put(g,new TorusGeometry(.1,.03,8,20),a,0,-.6,0);g.rotation.z=-.4},
 seekh(g){const t=tex(560,400,(x,w,h)=>{x.fillStyle="#a9d3ea";x.fillRect(0,0,w,h);x.strokeStyle="#d8323a";x.lineWidth=9;x.strokeRect(12,12,w-24,h-24);x.fillStyle="#27507c";x.font=`400 40px ${H}`;x.fillText("प्यारे बच्चो,",46,92);x.lineWidth=3;x.strokeStyle="#5c8db2";for(let i=0;i<5;i++){x.beginPath();x.moveTo(46,142+i*46);for(let k=0;k<(i==4?16:30);k++)x.quadraticCurveTo(52+k*11,(i%2?128:134)+i*46,58+k*11,142+i*46);x.stroke()}x.fillStyle="#d8323a";x.fillRect(w-128,34,92,108);x.fillStyle="#ffe9c9";x.fillRect(w-118,44,72,88);rose(x,w-82,88,26);x.strokeStyle="rgba(30,30,60,.55)";x.lineWidth=4;x.beginPath();x.arc(w-140,132,42,0,7);x.stroke()});
  put(g,new PlaneGeometry(.98,.36),std(0xffffff,.85,0,{map:t,side:DoubleSide}),0,.17,-.02,-.14);const a=g.children[0];a.geometry.attributes.uv.array.set([0,1,1,1,0,.5,1,.5]);const b=put(g,new PlaneGeometry(.98,.36),std(0xffffff,.85,0,{map:t,side:DoubleSide}),0,-.19,.0,.14);b.geometry.attributes.uv.array.set([0,.5,1,.5,0,0,1,0])}
};
const IDS=["bachpan","ghar","school","radio","kaam","shaadi","hum","seekh"];

function room(){
 const wall=new Mesh(new PlaneGeometry(34,17),new MeshStandardMaterial({roughness:.95,map:tex(1700,850,(x,w,h)=>{x.fillStyle="#a9cdb0";x.fillRect(0,0,w,h);for(let i=0;i<2600;i++){x.fillStyle=rnd()>.5?"rgba(255,255,255,.035)":"rgba(20,70,50,.04)";x.fillRect(rnd()*w,rnd()*h,20+rnd()*90,2+rnd()*9)}const y=h*.72;x.fillStyle="#17604c";x.fillRect(0,y,w,h-y);x.fillStyle="#7a1f1a";x.fillRect(0,y-7,w,9);for(let i=0;i<700;i++){x.fillStyle="rgba(255,255,255,.022)";x.fillRect(rnd()*w,y+rnd()*(h-y),40+rnd()*120,3)}})}));
 wall.position.set(0,7.4,-3.6);wall.receiveShadow=true;scene.add(wall);
 const floor=new Mesh(new PlaneGeometry(34,18),new MeshStandardMaterial({roughness:.78,metalness:0,map:tex(1360,720,(x,w,h)=>{x.fillStyle="#8d2c20";x.fillRect(0,0,w,h);for(let i=0;i<900;i++){x.fillStyle=rnd()>.5?"rgba(255,190,150,.03)":"rgba(40,0,0,.05)";x.beginPath();x.arc(rnd()*w,rnd()*h,8+rnd()*40,0,7);x.fill()}x.strokeStyle="#c9a15a";x.lineWidth=5;x.strokeRect(300,96,w-600,h-280);x.lineWidth=2;x.strokeRect(316,112,w-632,h-312)})}));
 floor.rotation.x=-Math.PI/2;floor.position.set(0,0,3);floor.receiveShadow=true;scene.add(floor);
 // evening light through the window bars, thrown on the wall
 const win=new Mesh(new PlaneGeometry(3.6,4.4),new MeshBasicMaterial({transparent:true,depthWrite:false,blending:AdditiveBlending,opacity:.34,map:tex(360,440,(x,w,h)=>{x.filter="blur(3px)";x.save();x.transform(1,.12,0,1,0,-14);x.fillStyle="#ff9d4d";for(let i=0;i<2;i++)for(let j=0;j<3;j++)x.fillRect(46+i*140,42+j*122,126,108);x.globalCompositeOperation="destination-out";for(let i=0;i<9;i++)x.fillRect(58+i*30,30,6,400);x.restore()})}));win.position.set(-5.2,5.2,-3.55);scene.add(win);S.win=win;
 // a switchboard, because there always is one
 const sb=new Group();put(sb,new RoundedBoxGeometry(.9,.56,.08,2,.03),std(0x6b3a1c,.6));for(let i=0;i<3;i++){put(sb,new CylinderGeometry(.1,.1,.06,18),std(0x15130f,.4),-.27+i*.27,.02,.06,Math.PI/2);put(sb,new SphereGeometry(.035,10,8),std(0x15130f,.3),-.27+i*.27,i==1?.05:-.01,.11)}sb.position.set(7.4,3.9,-3.52);scene.add(sb);
 const dot=tex(64,64,(x)=>{const g=x.createRadialGradient(32,32,0,32,32,32);g.addColorStop(0,"rgba(255,236,190,1)");g.addColorStop(1,"rgba(255,210,130,0)");x.fillStyle=g;x.fillRect(0,0,64,64)});
 shaft=new Mesh(new PlaneGeometry(7.4,5.6),new MeshBasicMaterial({transparent:true,depthWrite:false,blending:AdditiveBlending,opacity:0,map:tex(256,256,(x,w,h)=>{const g=x.createLinearGradient(0,h,0,0);g.addColorStop(0,"rgba(255,205,110,.85)");g.addColorStop(.4,"rgba(255,185,90,.28)");g.addColorStop(1,"rgba(255,180,90,0)");x.filter="blur(9px)";x.fillStyle=g;x.beginPath();x.moveTo(w*.29,h);x.lineTo(w*.71,h);x.lineTo(w*.93,0);x.lineTo(w*.07,0);x.fill()})}));shaft.position.set(0,4.2,-.3);scene.add(shaft);
 {const n=150,p=[],o=[];for(let i=0;i<n;i++){p.push((rnd()-.5)*7,rnd()*6.5,(rnd()-.5)*3);o.push(rnd()*6.3,.2+rnd()*.5)}const q=new BufferGeometry();q.setAttribute("position",new Float32BufferAttribute(p,3));motes=new Points(q,new PointsMaterial({size:.075,map:dot,transparent:true,depthWrite:false,blending:AdditiveBlending,opacity:.25}));motes.userData=o;scene.add(motes)}
}
function build(){
 renderer=new WebGLRenderer({canvas,antialias:true,powerPreference:"high-performance"});renderer.outputColorSpace=SRGBColorSpace;renderer.toneMapping=ACESFilmicToneMapping;renderer.toneMappingExposure=1.12;renderer.shadowMap.enabled=true;renderer.shadowMap.type=PCFSoftShadowMap;
 scene=new Scene();scene.background=new Color(0x24443a);camera=new PerspectiveCamera(38,1,.1,60);
 const pm=new PMREMGenerator(renderer);scene.environment=pm.fromScene(new RoomEnvironment(),.04).texture;scene.environmentIntensity=.42;pm.dispose();
 hemi=new HemisphereLight(0xffe9cf,0x4b2a22,.55);scene.add(hemi);spot=new SpotLight(0xffd9a8,150,30,.62,.75,1.7);spot.position.set(-5.4,8.2,7);spot.target.position.set(.2,1,0);spot.castShadow=true;spot.shadow.mapSize.set(phone?1024:1536,phone?1024:1536);spot.shadow.bias=-.0006;spot.shadow.radius=5;scene.add(spot,spot.target);
 inner=new PointLight(0xffb347,0,9,1.6);inner.position.set(0,1.5,0);scene.add(inner);
 room();buildTrunk();
 IDS.forEach((id,i)=>{const o=new Group(),g=new Group();MAKE[id](g);o.add(g);o.visible=false;o.userData={id,i,g,k:0,spin:rnd()*6.3,hov:0};const hit=new Mesh(new SphereGeometry(.68,10,8),new MeshBasicMaterial({visible:false}));hit.userData.id=id;o.add(hit);o.userData.hit=hit;scene.add(o);things.push(o)});
}
/* where each thing hangs. An arch on a wide screen, rows on a tall one */
function home(i){if(tall){const r=i<3?0:i<6?1:2,c=i<6?i%3-1:(i-6.5)*1.15,u=S.span||1;return new Vector3(c*1.5,6.95-r*1.7,.55)}const x=(i-3.5)/3.5;return new Vector3(x*(S.rx||5.2),1+Math.sqrt(1-x*x*.78)*3.12,.35)}
function size(){W=canvas.clientWidth;Hh=canvas.clientHeight;if(!W||!Hh)return;renderer.setPixelRatio(Math.min(devicePixelRatio||1,ratio));renderer.setSize(W,Hh,false);const a=W/Hh;tall=a<.95;camera.aspect=a;camera.fov=tall?46:a<1.35?46:38;camera.updateProjectionMatrix();S.span=tall?clamp(a/.462,.72,1.6):1;S.rx=tall?0:clamp(5.2*a/1.75,4.2,5.4)}
function step(dt){S.t+=dt;const T=S.t;S.open=clamp(S.open+(S.want?dt/1.5:-dt/1),0,1);
 const o=S.open,lk=S.want?back(clamp(o/.62,0,1)):out(clamp(o/.62,0,1)),shy=still||S.want||S.open?0:Math.max(0,Math.sin(T*1.15)-.86)*.42;lid.rotation.x=-1.86*Math.max(0,lk)-shy;
 const glow=clamp(o*1.8,0,1);inner.intensity=glow*7.5+shy*50;spot.intensity=lerp(150,74,glow);scene.environmentIntensity=lerp(.42,.24,glow);hemi.intensity=lerp(.55,.3,glow);inner.position.y=1.5+glow*.5;shaft.material.opacity=glow*(.36+Math.sin(T*1.7)*.025);cloth.material.color.setScalar(.12+glow*.6+shy*5);S.win.material.opacity=.3+Math.sin(T*.6)*.03;
 if(S.paint<1){S.paint=Math.min(1,S.paint+dt/.95);drawFace();brush.visible=S.paint<1;brush.position.set(S.bx||0,.76+Math.sin(S.paint*38)*.2,1.17);brush.rotation.z=-.5+Math.sin(S.paint*38)*.16}
 for(const t of things){const u=t.userData,k=clamp((o-.3-u.i*.055)/.32,0,1);t.visible=k>.002;if(!t.visible)continue;const e=S.want?back(k):out(k),h=home(u.i),p0=new Vector3((u.i-3.5)*.3,.7,0),m=S.pick;u.hov=lerp(u.hov,S.hover===u.id&&!m?1:0,Math.min(1,dt*9));
  t.position.set(lerp(p0.x,h.x,e),lerp(p0.y,h.y,e)+Math.sin(k*Math.PI)*.7+Math.sin(T*1.1+u.spin)*.07*k,lerp(0,h.z,e)+u.hov*.25);let s=lerp(.12,tall?1.06:1.32,Math.min(1.15,e))*(1+u.hov*.16);
  u.g.rotation.y=Math.sin(T*.7+u.spin)*.34+(1-k)*5;u.g.rotation.x=Math.sin(T*.9+u.spin)*.07;if(u.i===0)for(const c of u.g.children)if(c.userData.tail)c.position.x=Math.sin(T*3-c.userData.tail)*.09*c.userData.tail*.6;
  if(m){const q=io(clamp(S.pickT/.62,0,1));if(m===u.id){const f=camera.position.clone().lerp(S.look3,.62);t.position.lerp(f,q);s*=1+q*.9;u.g.rotation.y=lerp(u.g.rotation.y,Math.PI*2,q)}else{s*=1-q;t.position.y-=q*1.2}}
  t.scale.setScalar(Math.max(.001,s))}
 if(S.pick){S.pickT+=dt;if(S.pickT>.62&&S.done){const f=S.done;S.done=null;f()}}
 const q=motes.geometry.attributes.position,w=motes.userData;motes.material.opacity=.16+glow*.75;for(let i=0;i<q.count;i++){let y=q.getY(i)+dt*w[i*2+1]*(.18+glow);if(y>6.6)y=.4;q.setY(i,y);q.setX(i,q.getX(i)+Math.sin(T*.6+w[i*2])*dt*.09)}q.needsUpdate=true;
}
S.look3=new Vector3(0,2,0);
function place(k){S.cx=lerp(S.cx,S.px,k);S.cy=lerp(S.cy,S.py,k);const o=io(S.open);let p,l;
 if(tall){const u=1/Math.min(1,S.span);p=[0,lerp(2.9,4.6,o),lerp(11.2,12.7,o)*u];l=[0,lerp(.95,4.25,o),0]}else{const a=W/Hh,u=clamp(1.75/a,1,1.35);p=[0,lerp(3,3.1,o),lerp(8.6,11.3,o)*u];l=[lerp(a>1.35?-1.75:0,0,o),lerp(1.62,2.2,o),0]}
 camera.position.set(p[0]+S.cx*.85,p[1]-S.cy*.4,p[2]);S.look3.set(l[0]+S.cx*.12,l[1],l[2]);camera.lookAt(S.look3);
 for(const t of things){const b=S.tags&&S.tags[t.userData.id];if(!b)continue;const v=new Vector3(0,-.66*t.scale.x,0).add(t.position).project(camera),on=S.open>.86&&S.want&&!S.pick;b.style.transform=`translate(-50%,0) translate(${((v.x+1)/2*W).toFixed(1)}px,${((1-v.y)/2*Hh).toFixed(1)}px)`;b.classList.toggle("on",on)}}
const draw=()=>renderer.render(scene,camera);
let raf=0,last=0,seen=false,frames=0,slow=0;
function loop(t){raf=0;if(!seen||document.hidden)return;const ms=t-last,dt=Math.min(.05,ms/1000||.016);last=t;if(ms<250){frames++;slow+=ms;if(frames===50){const avg=slow/50;frames=slow=0;if(avg>30&&ratio>.8){ratio=Math.max(.8,ratio-.35);size()}else if(avg>30&&spot.castShadow){spot.castShadow=false}}}step(dt);place(Math.min(1,dt*4));draw();raf=requestAnimationFrame(loop)}
function wake(){if(!raf&&S.ready&&seen&&!document.hidden&&!still){last=performance.now();raf=requestAnimationFrame(loop)}}
/* people who asked for less movement get each state as one still picture */
function jump(){if(!still||!S.ready)return;S.open=S.want;S.paint=1;drawFace();size();step(.0001);S.cx=S.cy=0;place(1);draw()}
window.Sandook={state:S,still,ids:IDS,
 tags(o){S.tags=o;if(S.ready)place(1)},
 paint(t){if(t===S.name)return;S.old=S.paint<1?"":S.name;S.name=t;S.paint=still?1:0;if(faceTex)drawFace();jump()},
 open(now){S.want=1;S.pick=null;if(now)S.open=1;wake();jump()},close(){S.want=0;S.pick=null;wake();jump()},
 pick(id){return new Promise(r=>{if(still||!S.ready||S.open<.7||!seen||document.hidden)return r();S.pick=id;S.pickT=0;S.done=r;setTimeout(()=>{if(S.done===r){S.done=null;r()}},1300)})},
 back(){S.pick=null;S.pickT=0;if(S.ready){size();wake();jump()}},shot(o,t=0){S.open=S.want=o;for(let i=0;i<40;i++)step(.02);place(1);draw()}};
async function start(){await Promise.race([Promise.all([document.fonts.load('400 80px "Rozha One"',"माँ का Maa"),document.fonts.load("400 40px Kalam","अ आ and"),document.fonts.load("600 24px Mukta","दिल्ली")]).catch(()=>{}),new Promise(r=>setTimeout(r,2500))]);
 build();size();step(.001);place(1);draw();S.ready=true;document.body.classList.add("live");
 new ResizeObserver(()=>{size();if(still)jump()}).observe(canvas);new IntersectionObserver(e=>{seen=e[0].isIntersecting;wake()}).observe(canvas);document.addEventListener("visibilitychange",wake);
 const ray=new Raycaster(),at=e=>{if(S.open<.8||S.pick)return null;const r=canvas.getBoundingClientRect();ray.setFromCamera(new Vector2((e.clientX-r.left)/r.width*2-1,-(e.clientY-r.top)/r.height*2+1),camera);const h=ray.intersectObjects(things.map(t=>t.userData.hit))[0];return h&&h.object.userData.id};
 const onTrunk=e=>{const r=canvas.getBoundingClientRect();ray.setFromCamera(new Vector2((e.clientX-r.left)/r.width*2-1,-(e.clientY-r.top)/r.height*2+1),camera);return ray.intersectObject(trunk,true).length>0};
 addEventListener("pointermove",e=>{if(e.pointerType==="touch"||!seen)return;S.px=(e.clientX/innerWidth-.5)*2;S.py=(e.clientY/innerHeight-.5)*2;if(e.target===canvas){S.hover=at(e);canvas.style.cursor=S.hover||!S.want&&onTrunk(e)?"pointer":"default"}else S.hover=null},{passive:true});
 let dn=null;canvas.addEventListener("pointerdown",e=>dn=[e.clientX,e.clientY]);canvas.addEventListener("click",e=>{if(dn&&Math.hypot(e.clientX-dn[0],e.clientY-dn[1])>10)return;const id=at(e);if(id)dispatchEvent(new CustomEvent("sandook:pick",{detail:id}));else if(!S.want&&onTrunk(e))dispatchEvent(new Event("sandook:knock"))});
 canvas.addEventListener("webglcontextlost",e=>{e.preventDefault();seen=false;S.ready=false;document.body.classList.remove("live");document.body.classList.add("flat")});
 wake();dispatchEvent(new Event("sandook:ready"))}
(()=>{let ok=false;try{const c=document.createElement("canvas");/* no graphics chip means a slow, hot phone. Those get the flat page. ?3d is for our own tests */const g=c.getContext("webgl2");if(g){const i=g.getExtension("WEBGL_debug_renderer_info"),n=String(g.getParameter(i?i.UNMASKED_RENDERER_WEBGL:g.RENDERER));ok=!/swiftshader|llvmpipe|softpipe|software|basic render/i.test(n)||/[?&]3d/.test(location.search);const l=g.getExtension("WEBGL_lose_context");l&&l.loseContext()}}catch{}if(!ok){document.body.classList.add("flat");return}const go=()=>start().catch(e=>{console.warn(e);document.body.classList.add("flat")});if("requestIdleCallback"in window)requestIdleCallback(go,{timeout:700});else setTimeout(go,120)})();

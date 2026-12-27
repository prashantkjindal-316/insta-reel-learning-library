// The street on the front page. Source for ../gali.js.
// Build it again after a change:  npx esbuild gali.js --bundle --minify --format=iife --outfile=../gali.js
import{Scene,PerspectiveCamera,WebGLRenderer,Fog,Color,HemisphereLight,DirectionalLight,Mesh,Group,BufferGeometry,Float32BufferAttribute,BoxGeometry,CylinderGeometry,ConeGeometry,SphereGeometry,PlaneGeometry,CircleGeometry,TorusGeometry,ExtrudeGeometry,ShapeGeometry,Shape,MeshLambertMaterial,MeshBasicMaterial,ShaderMaterial,PointsMaterial,Points,CanvasTexture,SRGBColorSpace,Matrix4,Vector3,Vector2,Euler,Quaternion,Raycaster,BackSide,DoubleSide,AdditiveBlending,PCFSoftShadowMap}from"three";

const canvas=document.getElementById("gali"),still=matchMedia("(prefers-reduced-motion: reduce)").matches;
const phone=matchMedia("(pointer: coarse)").matches;
const lerp=(a,b,t)=>a+(b-a)*t,clamp=(v,a,b)=>Math.max(a,Math.min(b,v)),ease=t=>1-Math.pow(1-t,3);
let seed=7;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647,pick=a=>a[Math.floor(rnd()*a.length)];

/* one big mesh per material: hundreds of parts, a handful of draws */
class Batch{
 constructor(){this.p=[];this.n=[];this.c=[]}
 add(g,color,x=0,y=0,z=0,rx=0,ry=0,rz=0,s=1){
  g=g.index?g.toNonIndexed():g;const m=new Matrix4().compose(new Vector3(x,y,z),new Quaternion().setFromEuler(new Euler(rx,ry,rz)),new Vector3(s,s,s));
  g=g.clone().applyMatrix4(m);const p=g.attributes.position,n=g.attributes.normal,c=new Color(color);
  for(let i=0;i<p.count;i++){this.p.push(p.getX(i),p.getY(i),p.getZ(i));this.n.push(n.getX(i),n.getY(i),n.getZ(i));this.c.push(c.r,c.g,c.b)}return this}
 box(w,h,d,color,x,y,z,ry=0,rx=0,rz=0){return this.add(new BoxGeometry(w,h,d),color,x,y,z,rx,ry,rz)}
 mesh(mat,shadow=true){const g=new BufferGeometry();g.setAttribute("position",new Float32BufferAttribute(this.p,3));g.setAttribute("normal",new Float32BufferAttribute(this.n,3));g.setAttribute("color",new Float32BufferAttribute(this.c,3));const m=new Mesh(g,mat);m.castShadow=m.receiveShadow=shadow;return m}
}
const LIT=new MeshLambertMaterial({vertexColors:true}),GLOW=new MeshBasicMaterial({vertexColors:true});

/* painted signs, the way a sign painter does them */
function sign(w,h,draw){const c=document.createElement("canvas");c.width=w;c.height=h;draw(c.getContext("2d"),w,h);const t=new CanvasTexture(c);t.colorSpace=SRGBColorSpace;t.anisotropy=4;return new MeshBasicMaterial({map:t})}
function lettering(x,text,cx,cy,size,font,fill,shade,off){x.font=`700 ${size}px ${font}`;x.textAlign="center";x.textBaseline="middle";if(shade){x.fillStyle=shade;for(let i=off;i>0;i--)x.fillText(text,cx+i,cy+i)}x.fillStyle=fill;x.fillText(text,cx,cy)}
const D='Khand,Mukta,sans-serif',B='"Baloo 2",Mukta,sans-serif';

const SHOPS=[
 {id:"biodata",href:"biodata.html",side:-1,z:-17,wall:0xd81b60,trim:0xffc928,glow:0xff5fa2,name:"Rishta",line:"Marriage biodata in minutes. See all of it before you save."},
 {id:"formphoto",href:"formphoto.html",side:1,z:-34,wall:0x1657c9,trim:0xf4f7ff,glow:0x6fb0ff,name:"Sahi Size",line:"Your signature at the exact KB the form wants."},
 {id:"practice",href:"practice.html",side:-1,z:-51,wall:0xffc400,trim:0x1c140d,glow:0xffd95a,name:"Bolke Dekho",line:"Say it here once before you say it for real."},
 {id:"kahani",href:"kahani.html",side:1,z:-59,wall:0x1b8a6b,trim:0xffc928,glow:0xffcf6a,name:"Phir Kya Hua",line:"Your parents' stories, in their own voice, made into a book."},
 {id:"jobs",href:"jobs.html",side:0,z:-78,wall:0xb8391f,trim:0xf6e7c8,glow:0xffa94d,name:"Kaam Junction",line:"Jobs straight from company sites, on a station board."}
];
let scene,camera,renderer,sun,hemi,fill,sky,auto,wheels=[],front,cow,birds=[],kites=[],train,bulbs,bulbBase,people=[],steam,petals,flash,rings=[],beam,cat;
const S={x:0,z:9,yaw:0,v:0,steer:0,go:null,near:null,cowSide:0,cowX:.6,birds:0,t:0,cam:new Vector3(0,3.4,17),look:new Vector3(0,2,0),enter:null,ready:false,honk:0,moved:false};
const keys={},pad={x:0,y:0};

function building(b,g,side,z,w,h,col){
 const d=7,x=side*(5.9+d/2),f=side*5.9;b.box(d,h,w,col,x,h/2,z);
 b.box(d+.3,.35,w+.2,new Color(col).multiplyScalar(.72).getHex(),x,h+.1,z);
 const floors=Math.floor((h-3.2)/2.7);
 for(let i=0;i<floors;i++)for(let k=0;k<Math.max(1,Math.floor(w/2.6));k++){
  const y=4.4+i*2.7,zz=z-w/2+1.4+k*2.6;if(zz>z+w/2-.8)continue;const on=rnd()>.42;
  (on?g:b).box(.08,1.35,1.05,on?pick([0xffd27a,0xffb95e,0xffe6ad]):0x2b3a4d,f-side*.03,y,zz);
  b.box(.14,.1,1.35,0xefe3cf,f-side*.08,y-.74,zz);b.box(.1,1.4,.06,0x5a4636,f-side*.09,y,zz);
  if(rnd()>.72){b.box(.9,.1,1.7,0xb9a58a,f-side*.45,y-.85,zz);for(let q=-3;q<4;q++)b.box(.04,.65,.04,0x33434f,f-side*.86,y-.5,zz+q*.25);b.box(.06,.06,1.7,0x33434f,f-side*.86,y-.18,zz)}
  else if(rnd()>.76)b.box(.5,.45,.75,0xdfe4e6,f-side*.28,y-1,zz)}
 // a shut ground floor shop, with its ribs
 const sc=pick([0x3f6f8f,0x7b8a52,0x9a4a3a,0x56657a]);b.box(.1,2.5,w-1.1,sc,f-side*.04,1.35,z);for(let i=0;i<9;i++)b.box(.05,.05,w-1.1,new Color(sc).multiplyScalar(.7).getHex(),f-side*.11,.35+i*.27,z);
 const aw=pick([0xe4572e,0x2e9c8f,0xf2a541,0xd1495b]);for(let i=0;i<Math.floor(w-.6);i++)b.box(1.25,.07,1,i%2?0xf7ecd6:aw,f-side*.58,2.95,z-w/2+.8+i,0,0,side*-.28);
 if(rnd()>.35){const tx=x-side*(rnd()*1.5),tz=z+(rnd()-.5)*(w-2);b.add(new CylinderGeometry(.75,.8,1.2,12),0x1b1f24,tx,h+1.5,tz);b.box(1.5,.7,.12,0x8a6b4b,tx,h+.55,tz-.5);b.box(1.5,.7,.12,0x8a6b4b,tx,h+.55,tz+.5)}
 if(rnd()>.5)for(let i=0;i<6;i++)b.box(.03,.7+rnd()*.3,.55,pick([0xe85d75,0x3aa6b9,0xffc857,0xf4f1de,0x5b8e7d]),f-side*.95,h-1.1,z-w/2+1+i*.72);
}
const TEX={
 biodata:(x,w,h)=>{x.fillStyle="#7d0b36";x.fillRect(0,0,w,h);x.strokeStyle="#ffc928";x.lineWidth=16;x.strokeRect(18,18,w-36,h-36);x.lineWidth=4;x.strokeRect(40,40,w-80,h-80);for(const a of[80,w-80]){for(let r=0;r<10;r++){x.fillStyle=r%2?"#ff9f1c":"#ffc928";x.beginPath();x.ellipse(a+Math.cos(r*.628)*26,h/2+Math.sin(r*.628)*26,18,10,r*.628,0,7);x.fill()}x.fillStyle="#d81b60";x.beginPath();x.arc(a,h/2,14,0,7);x.fill()}lettering(x,"रिश्ता",w/2,h*.36,150,B,"#fff3d6","#d81b60",9);lettering(x,"Marriage biodata",w/2,h*.76,72,B,"#ffc928")},
 formphoto:(x,w,h)=>{x.fillStyle="#f4f7ff";x.fillRect(0,0,w,h);x.fillStyle="#1657c9";x.fillRect(0,0,w,h*.16);x.fillRect(0,h*.84,w,h*.16);lettering(x,"सही साइज़",w/2,h*.42,140,D,"#d92b2b","#ffd34d",8);lettering(x,"Form signature and photo",w/2,h*.72,60,D,"#123a86")},
 practice:(x,w,h)=>{x.fillStyle="#1c140d";x.fillRect(0,0,w,h);x.fillStyle="#d3122a";x.beginPath();x.moveTo(0,h);x.lineTo(w*.24,0);x.lineTo(0,0);x.fill();x.beginPath();x.moveTo(w,0);x.lineTo(w*.76,h);x.lineTo(w,h);x.fill();lettering(x,"बोलके देखो",w/2,h*.4,150,D,"#ffd21f","#d3122a",9);lettering(x,"Interview practice",w/2,h*.78,64,D,"#fff")},
 jobs:(x,w,h)=>{x.fillStyle="#ffd21f";x.fillRect(0,0,w,h);x.strokeStyle="#16130d";x.lineWidth=12;x.strokeRect(16,16,w-32,h-32);lettering(x,"काम जंक्शन",w/2,h*.36,132,D,"#16130d");lettering(x,"KAAM JUNCTION",w/2,h*.73,92,D,"#16130d")}
};
TEX.kahani=(x,w,h)=>{x.fillStyle="#1b57a5";x.fillRect(0,0,w,h);x.strokeStyle="#ffc83d";x.lineWidth=14;x.strokeRect(18,18,w-36,h-36);for(const a of[92,w-92])for(let i=0;i<8;i++){x.save();x.translate(a,h/2);x.rotate(i*Math.PI/4);x.fillStyle=i%2?"#e23b6d":"#ff9db8";x.beginPath();x.ellipse(24,0,24,15,0,0,7);x.fill();x.restore()}lettering(x,"फिर क्या हुआ?",w/2,h*.41,126,D,"#ffe07a","#7c1033",8);lettering(x,"Your parents' stories",w/2,h*.74,54,D,"#fff6e3")};
const ROOM={
 kahani(x,w,h){x.fillStyle="#a9cdb0";x.fillRect(0,0,w,h);x.fillStyle="#17604c";x.fillRect(0,h*.55,w,h);const g=x.createRadialGradient(w/2,h*.55,10,w/2,h*.5,330);g.addColorStop(0,"rgba(255,226,140,1)");g.addColorStop(1,"rgba(255,200,90,0)");x.fillStyle=g;x.fillRect(0,0,w,h);x.fillStyle="#f3c9a8";x.fillRect(w*.32,h*.2,w*.36,h*.34);x.strokeStyle="#e0a83a";x.lineWidth=12;x.strokeRect(w*.32,h*.2,w*.36,h*.34);x.fillStyle="#1b57a5";x.fillRect(w*.29,h*.55,w*.42,h*.36);x.strokeRect(w*.29,h*.55,w*.42,h*.36);x.fillStyle="#e23b6d";for(const q of[.36,.64]){x.beginPath();x.arc(w*q,h*.73,30,0,7);x.fill()}x.fillStyle="#e5265e";x.beginPath();x.moveTo(190,80);x.lineTo(250,160);x.lineTo(190,240);x.lineTo(130,160);x.fill();x.fillStyle="#7a3a1c";x.fillRect(w-300,90,170,104);x.fillStyle="#e9d6a6";x.fillRect(w-288,102,146,80)},
 biodata(x,w,h){x.fillStyle="#ffd9b0";x.fillRect(0,0,w,h);x.fillStyle="#f7b98c";x.fillRect(0,h*.62,w,h);for(let i=0;i<5;i++){const X=60+i*190,Y=70+(i%2)*26;x.fillStyle="#fffaf0";x.fillRect(X,Y,130,176);x.strokeStyle=["#b3124e","#e08a00","#123a5c"][i%3];x.lineWidth=11;x.strokeRect(X,Y,130,176);x.fillStyle="#c98a5e";x.beginPath();x.arc(X+65,Y+48,21,0,7);x.fill();x.fillStyle="#8a5a4a";for(let k=0;k<5;k++)x.fillRect(X+26,Y+88+k*15,78-(k%3)*18,5)}for(let k=0;k<44;k++){x.fillStyle=k%2?"#ff8c1a":"#ffc928";x.beginPath();x.arc(k*24,22+Math.abs(Math.sin(k*.36))*34,13,0,7);x.fill()}x.fillStyle="#7d0b36";x.fillRect(90,h*.68,w-180,h);x.fillStyle="#ffc928";x.fillRect(90,h*.68,w-180,10)},
 formphoto(x,w,h){x.fillStyle="#dcebff";x.fillRect(0,0,w,h);x.fillStyle="#3f7fe0";x.fillRect(w*.3,20,w*.4,h);x.fillStyle="#c98a5e";x.beginPath();x.arc(w/2,190,52,0,7);x.fill();x.fillStyle="#1b1512";x.beginPath();x.arc(w/2,172,54,Math.PI,0);x.fill();x.fillStyle="#f4f1e8";x.beginPath();x.ellipse(w/2,350,104,112,0,Math.PI,0);x.fill();x.fillStyle="#2a2f38";for(const X of[150,w-150]){x.fillRect(X-5,150,10,h);x.save();x.translate(X,120);x.rotate(X<w/2?.35:-.35);x.fillRect(-70,-52,140,104);x.fillStyle="#fff";x.fillRect(-60,-42,120,84);x.restore();x.fillStyle="#2a2f38"}for(let i=0;i<8;i++){x.fillStyle="#fff";x.fillRect(20+(i%2)*46+(i>3?w-140:0),250+((i>>1)%2)*56,38,46);x.fillStyle="#9c6a45";x.fillRect(30+(i%2)*46+(i>3?w-140:0),260+((i>>1)%2)*56,18,24)}},
 practice(x,w,h){x.fillStyle="#9c0f1f";x.fillRect(0,0,w,h);for(let i=0;i<22;i++){x.fillStyle=i%2?"#b81528":"#86101c";x.fillRect(i*48,0,48,h)}const g=x.createRadialGradient(w/2,h*.7,10,w/2,h*.6,340);g.addColorStop(0,"rgba(255,232,150,.95)");g.addColorStop(1,"rgba(255,232,150,0)");x.fillStyle=g;x.fillRect(0,0,w,h);x.fillStyle="#5a3418";x.fillRect(0,h*.86,w,h);x.fillStyle="#1c140d";x.fillRect(w/2-5,190,10,h);x.beginPath();x.ellipse(w/2,165,32,46,0,0,7);x.fill();x.fillStyle="#8b929a";for(let k=0;k<4;k++)x.fillRect(w/2-24,136+k*17,48,4);x.fillStyle="#3a2416";for(const X of[220,w-300]){x.fillRect(X,230,84,14);x.fillRect(X,150,12,h);x.fillRect(X,320,84,12);x.fillRect(X+72,320,12,h)}},
 jobs(x,w,h){x.fillStyle="#ffdf9b";x.fillRect(0,0,w,h);x.fillStyle="#7a4a2c";x.fillRect(0,h*.78,w,h);x.fillStyle="#e9edf0";x.fillRect(40,h*.44,w-80,h*.32);x.fillStyle="#d1382c";x.fillRect(40,h*.67,w-80,24);x.fillStyle="#3b4b5c";for(let i=0;i<7;i++)x.fillRect(72+i*132,h*.49,92,72);x.fillStyle="#15130f";x.fillRect(130,40,w-260,230);const R=[["10:05","PUNE","NEW"],["10:20","MUMBAI","ON TIME"],["10:45","BENGALURU","LATE"]];x.font='700 50px Khand,sans-serif';x.textBaseline="middle";R.forEach((q,i)=>{x.textAlign="left";x.fillStyle="#ffc637";x.fillText(q[0]+"   "+q[1],160,88+i*68);x.textAlign="right";x.fillStyle=i==2?"#ff8a70":"#7de08f";x.fillText(q[2],w-160,88+i*68)})}
};
function shop(s,b,g){
 const e=new Group();
 if(s.side){
  const f=s.side*5.9,w=9.4,H=s.id==="practice"?8.4:7.6,x=s.side*(5.9+3.5);
  b.box(7,H,w,s.wall,x,H/2,s.z);b.box(7.4,.5,w+.5,s.trim,x,H+.2,s.z);b.box(.5,H,.5,s.trim,f,H/2,s.z-w/2);b.box(.5,H,.5,s.trim,f,H/2,s.z+w/2);
  // the lit room behind the shutter
  const rm=new Mesh(new PlaneGeometry(6.4,3.1),sign(1000,484,ROOM[s.id]));rm.position.set(f-s.side*.03,1.75,s.z);rm.rotation.y=-s.side*Math.PI/2;e.add(rm);
  g.box(.1,.5,6.4,new Color(s.glow).multiplyScalar(.9).getHex(),f-s.side*.05,3.2,s.z);
  for(let i=0;i<4;i++){const z=s.z-2.4+i*1.6;b.box(.3,.9,.9,pick([s.wall,s.trim,0xffffff]),f-s.side*.22,.75+(i%2)*.05,z);b.add(new SphereGeometry(.2,8,6),[0xa8643c,0x7b4a2d,0xc98a5e][i%3],f-s.side*.3,1.5,z)}
  const sm=new Mesh(new PlaneGeometry(8.6,2.3),sign(1024,274,TEX[s.id]));sm.position.set(f-s.side*.42,4.75,s.z);sm.rotation.y=-s.side*Math.PI/2;e.add(sm);b.box(.3,2.6,8.9,0x3a2a22,f-s.side*.2,4.75,s.z);
  // a small board that sticks out, so you read it from down the road
  const bl=new Mesh(new PlaneGeometry(2,2),sign(256,256,(c,W,h)=>{c.fillStyle="#"+new Color(s.wall).getHexString();c.fillRect(0,0,W,h);c.strokeStyle="#fff";c.lineWidth=10;c.strokeRect(12,12,W-24,h-24);lettering(c,{biodata:"रिश्ता",formphoto:"साइज़",practice:"बोलो",kahani:"कहानी"}[s.id],W/2,h/2+8,92,D,s.id==="practice"?"#1c140d":"#fff")}));bl.material.side=DoubleSide;bl.position.set(f-s.side*1.35,6.9,s.z+w/2-.5);e.add(bl);b.box(1.2,.08,.08,0x3a2a22,f-s.side*.6,7.95,s.z+w/2-.5);
  // the shutter that rolls up when you arrive
  const sh=new Batch();for(let i=0;i<14;i++)sh.box(.14,.2,6.5,i%2?0x8d99a6:0xa7b3bf,0,-i*.23,0);const m=sh.mesh(LIT);m.position.set(f-s.side*.34,3.3,s.z);e.add(m);s.shut=m;
  const hit=new Mesh(new BoxGeometry(2.4,8,w),new MeshBasicMaterial({visible:false}));hit.position.set(f,4,s.z);hit.userData.shop=s;e.add(hit);s.hit=hit;
  if(s.id==="biodata"){for(let k=0;k<3;k++)for(let i=0;i<=16;i++){const t=i/16,y=6.2-k*.02-Math.sin(t*Math.PI)*(.8);b.add(new SphereGeometry(.15,6,5),i%2?0xff8c1a:0xffc928,f-s.side*(.6+k*.06),y,s.z-4.2+k*2.8+t*2.8)}
   for(const q of[-3.6,3.6])for(let i=0;i<11;i++)b.add(new SphereGeometry(.16,6,5),i%2?0xff8c1a:0xffd23f,f-s.side*.62,3.4-i*.27,s.z+q);
   for(const q of[-1.5,1.5]){g.add(new TorusGeometry(.62,.13,8,24),0xffd23f,f-s.side*1.1,H+1.4,s.z+q*.3,0,Math.PI/2)}}
  if(s.id==="formphoto"){const cx=f+s.side*.4,cy=H+1.7;b.box(1.8,2.4,3.6,0x20262e,cx,cy,s.z);b.box(1.8,.5,1.2,0x20262e,cx,cy+1.4,s.z);b.add(new CylinderGeometry(.95,1.05,1,20),0x3a434e,cx-s.side*1.2,cy,s.z,0,0,Math.PI/2);g.add(new CylinderGeometry(.68,.68,.1,20),0x9fd0ff,cx-s.side*1.74,cy,s.z,0,0,Math.PI/2);flash=new Mesh(new BoxGeometry(.3,.5,.8),new MeshBasicMaterial({color:0xffffff}));flash.position.set(cx-s.side*.95,cy+.85,s.z+1.2);e.add(flash)}
  if(s.id==="practice"){const cx=f-s.side*.1,cy=H+1.7;b.add(new CylinderGeometry(1.35,.35,2.4,20,1,true),0xd3122a,cx-s.side*.6,cy,s.z,0,0,s.side*Math.PI/2);b.add(new ConeGeometry(1.2,2.1,20),0x8d0c1c,cx-s.side*.55,cy,s.z,0,0,-s.side*Math.PI/2);b.add(new CylinderGeometry(.42,.42,.9,14),0xf4f1e8,cx+s.side*1,cy,s.z,0,0,Math.PI/2);b.box(.25,1.4,.25,0x1c140d,cx+s.side*.4,cy-1.3,s.z);
   for(let i=0;i<3;i++){const r=new Mesh(new TorusGeometry(1,.045,6,36),new MeshBasicMaterial({color:0xffd21f,transparent:true}));r.position.set(cx-s.side*1.9,cy,s.z);r.rotation.y=Math.PI/2;r.userData.s=s.side;e.add(r);rings.push(r)}}
 }else{
  // the station closes the street
  const z=s.z;b.box(30,7.5,6,s.wall,0,3.75,z-3);b.box(31,.6,6.8,s.trim,0,7.7,z-3);
  for(let i=-6;i<7;i++)if(Math.abs(i)>1){const x=i*2.2;g.box(1.1,2.6,.1,0xffd58a,x,2.4,z+.03);g.add(new CylinderGeometry(.55,.55,.1,18),0xffd58a,x,3.7,z+.03,Math.PI/2);b.box(1.5,.18,.3,s.trim,x,1,z+.1)}
  b.box(9,11,7,0xc8472b,0,5.5,z-2.6);b.box(9.6,.6,7.6,s.trim,0,11.2,z-2.6);
  b.add(new SphereGeometry(2.6,20,10,0,Math.PI*2,0,Math.PI/2),0xf6e7c8,0,11.4,z-2.6);b.add(new CylinderGeometry(.06,.1,2.4,6),0xffc928,0,15,z-2.6);for(const x of[-4.2,4.2]){b.box(1.5,14,1.5,0xb8391f,x,7,z+.2);b.add(new SphereGeometry(.95,14,8,0,Math.PI*2,0,Math.PI/2),0xf6e7c8,x,14,z+.2)}
  {const o=new Shape();o.moveTo(-2.7,0);o.lineTo(2.7,0);o.lineTo(2.7,3.4);o.absarc(0,3.4,2.7,0,Math.PI);o.closePath();const q=new ShapeGeometry(o,24),u=q.attributes.uv,v=q.attributes.position;for(let i=0;i<v.count;i++)u.setXY(i,(v.getX(i)+3.1)/6.2,v.getY(i)/6.1);const rm=new Mesh(q,sign(1000,984,(c,w,h)=>{c.fillStyle='#ffe9b8';c.fillRect(0,0,w,h);c.save();c.translate(0,h*.2);ROOM.jobs(c,w,h*.8);c.restore()}));rm.position.set(0,.1,z+1);e.add(rm);b.box(6.6,.35,1.2,s.trim,0,.1,z+1.3)}
  const sm=new Mesh(new PlaneGeometry(8.6,2.5),sign(1024,298,TEX.jobs));sm.position.set(0,8,z+1.25);e.add(sm);b.box(8.9,2.8,.2,0x3a2a22,0,8,z+1.1);
  const cl=new Mesh(new CircleGeometry(.9,28),sign(256,256,(c,W)=>{const h=W/2;c.fillStyle="#fff7e2";c.fillRect(0,0,W,W);c.strokeStyle="#16130d";c.lineWidth=12;c.beginPath();c.arc(h,h,h-8,0,7);c.stroke();for(let i=0;i<12;i++){c.save();c.translate(h,h);c.rotate(i*Math.PI/6);c.fillStyle="#16130d";c.fillRect(-4,-h+22,8,18);c.restore()}}));cl.position.set(0,10.3,z+1);e.add(cl);
  s.hands=[[.09,.5],[.06,.72]].map(([w,l])=>{const m=new Mesh(new PlaneGeometry(w,l).translate(0,l/2-.05,0),new MeshBasicMaterial({color:0x16130d}));m.position.set(0,10.3,z+1.04);e.add(m);return m});
  const hit=new Mesh(new BoxGeometry(14,12,3),new MeshBasicMaterial({visible:false}));hit.position.set(0,6,z);hit.userData.shop=s;e.add(hit);s.hit=hit;
 }
 scene.add(e);
}
function rickshaw(){
 const a=new Group(),b=new Batch(),g=new Batch(),Y=0xffc61a,G=0x147a4a,K=0x17191c;
 // side outline pulled across the width gives the round nose and roof
 const body=new Shape();body.moveTo(-1.35,.35);body.lineTo(1.05,.35);body.quadraticCurveTo(1.5,.5,1.42,1.05);body.lineTo(1.2,1.22);body.lineTo(-1.35,1.22);body.closePath();
 b.add(new ExtrudeGeometry(body,{depth:1.5,bevelEnabled:true,bevelSize:.06,bevelThickness:.06,bevelSegments:2}).translate(0,0,-.75),G,0,0,0,0,Math.PI/2);
 const roof=new Shape();roof.moveTo(-1.48,1.95);roof.quadraticCurveTo(-1.5,2.35,-1.05,2.42);roof.lineTo(.55,2.4);roof.quadraticCurveTo(1.05,2.34,1.18,2.02);roof.lineTo(1.05,1.98);roof.lineTo(-1.3,1.98);roof.closePath();
 b.add(new ExtrudeGeometry(roof,{depth:1.56,bevelEnabled:true,bevelSize:.05,bevelThickness:.05,bevelSegments:2}).translate(0,0,-.78),Y,0,0,0,0,Math.PI/2);
 b.box(1.56,.85,.1,Y,0,1.62,1.36);b.box(1.6,.12,2.6,0xf4f1e8,0,1.24,.05);
 for(const x of[-.74,.74]){b.box(.07,.85,.07,K,x,1.6,-1.08,0,.18);b.box(.07,.8,.07,K,x,1.6,.35)}
 g.box(1.3,.62,.03,0xbfe0ef,0,1.62,-1.15,0,.2);b.box(1.2,.5,.5,0x7a2f2f,0,1.3,.75);b.box(1.2,.55,.14,0x7a2f2f,0,1.65,1.02);
 b.add(new CylinderGeometry(.2,.26,.55,10),0xb9966b,.02,1.5,-.35);b.add(new SphereGeometry(.17,10,8),0x9b623c,.02,1.93,-.35);b.box(1.7,.12,.12,0xcfd6da,0,.42,1.46);b.box(1.3,.1,.1,0xcfd6da,0,.42,-1.5);
 g.box(.26,.16,.06,0xff3b30,-.6,.72,1.47);g.box(.26,.16,.06,0xff3b30,.6,.72,1.47);g.add(new CylinderGeometry(.17,.17,.08,14),0xfff3c4,0,.86,-1.5,Math.PI/2);
 for(let i=0;i<7;i++)b.box(.16,.1,.04,i%2?0xe4322b:0xffffff,-.48+i*.16,1.12,1.45);
 a.add(b.mesh(LIT),g.mesh(GLOW,false));
 const back=new Mesh(new PlaneGeometry(1.34,.62),sign(512,238,(x,w,h)=>{x.fillStyle="#ffc61a";x.fillRect(0,0,w,h);lettering(x,"HORN OK",w/2,h*.33,104,D,"#c3201c","#fff",5);lettering(x,"PLEASE",w/2,h*.77,80,D,"#0e5c37")}));back.position.set(0,1.64,1.43);a.add(back);
 const plate=new Mesh(new PlaneGeometry(.62,.2),sign(256,82,(x,w,h)=>{x.fillStyle="#fff";x.fillRect(0,0,w,h);lettering(x,"काम 2026",w/2,h/2+4,58,D,"#16130d")}));plate.position.set(0,.72,1.5);a.add(plate);
 const wh=(x,z,r)=>{const w=new Batch();w.add(new CylinderGeometry(r,r,.17,16),0x121316,0,0,0,0,0,Math.PI/2);w.add(new CylinderGeometry(r*.5,r*.5,.19,10),0xc9d0d4,0,0,0,0,0,Math.PI/2);w.box(.2,r*1.2,.05,0x59626a,0,0,0);const m=w.mesh(LIT),p=new Group();p.position.set(x,r,z);p.add(m);a.add(p);wheels.push(m);return p};
 wh(-.7,.95,.32);wh(.7,.95,.32);front=wh(0,-1.2,.3);
 // light on the road ahead
 beam=new Mesh(new PlaneGeometry(4.2,7),new MeshBasicMaterial({map:soft("255,236,180",true),transparent:true,blending:AdditiveBlending,depthWrite:false,opacity:.55}));beam.rotation.x=-Math.PI/2;beam.position.set(0,.05,-5.2);a.add(beam);
 return a}
function soft(rgb,cone){const c=document.createElement("canvas");c.width=c.height=128;const x=c.getContext("2d");if(cone){const g=x.createRadialGradient(64,118,4,64,100,104);g.addColorStop(0,`rgba(${rgb},1)`);g.addColorStop(1,`rgba(${rgb},0)`);x.fillStyle=g;x.beginPath();x.moveTo(52,128);x.quadraticCurveTo(-10,30,20,0);x.lineTo(108,0);x.quadraticCurveTo(138,30,76,128);x.fill()}else{const g=x.createRadialGradient(64,64,0,64,64,64);g.addColorStop(0,`rgba(${rgb},1)`);g.addColorStop(.35,`rgba(${rgb},.4)`);g.addColorStop(1,`rgba(${rgb},0)`);x.fillStyle=g;x.fillRect(0,0,128,128)}return new CanvasTexture(c)}
function petal(){const c=document.createElement('canvas');c.width=c.height=32;const x=c.getContext('2d');x.fillStyle='#fff';x.beginPath();x.ellipse(16,16,14,8,.6,0,7);x.fill();return new CanvasTexture(c)}
function cowModel(){const g=new Group(),b=new Batch(),W=0xf1e8da,T=0xb98a5f;
 b.add(new SphereGeometry(.62,12,9).scale(1,.85,1.5),W,0,1.12,0);b.add(new SphereGeometry(.3,8,7),T,.4,1.3,.35);b.add(new SphereGeometry(.24,8,7),T,-.42,1.15,-.3);b.add(new SphereGeometry(.36,10,8).scale(.8,1.1,1),W,0,1.62,-.65);
 for(const[x,z]of[[-.3,-.55],[.3,-.55],[-.3,.6],[.3,.6]]){b.add(new CylinderGeometry(.1,.08,.85,7),W,x,.45,z);b.box(.17,.1,.2,0x4a3a30,x,.05,z)}
 g.add(b.mesh(LIT));const h=new Group(),c=new Batch();c.add(new SphereGeometry(.3,10,8).scale(.8,.85,1.25),W,0,0,-.2);c.add(new SphereGeometry(.18,8,6),0xe2b6a3,0,-.06,-.52);for(const s of[-1,1]){c.add(new ConeGeometry(.055,.42,7),0x3b2c22,s*.2,.35,-.02,0,0,-s*.35);c.add(new SphereGeometry(.13,7,5).scale(1.6,.6,.7),T,s*.38,.05,.02);c.add(new SphereGeometry(.035,6,5),0x111111,s*.2,.08,-.42)}
 for(let i=0;i<9;i++)c.add(new SphereGeometry(.07,5,4),i%2?0xff8c1a:0xffd23f,Math.cos(i*.7)*.3,-.12+Math.sin(i*.7)*.28,.12);h.add(c.mesh(LIT));h.position.set(0,1.75,-1);g.add(h);g.userData.head=h;g.position.set(.6,0,-25.5);g.rotation.y=1.2;return g}
function build(){
 scene=new Scene();scene.fog=new Fog(0xf2a266,34,112);camera=new PerspectiveCamera(50,1,.1,260);
 renderer=new WebGLRenderer({canvas,antialias:!phone,powerPreference:"high-performance"});renderer.outputColorSpace=SRGBColorSpace;renderer.shadowMap.enabled=!phone;renderer.shadowMap.type=PCFSoftShadowMap;
 hemi=new HemisphereLight(0xffd9b0,0x5b4a63,2.1);sun=new DirectionalLight(0xffb066,2.6);fill=new DirectionalLight(0xffe7cf,1.15);fill.position.set(4,9,14);sun.position.set(-14,20,-34);scene.add(hemi,sun,sun.target,fill);
 if(!phone){sun.castShadow=true;sun.shadow.mapSize.set(1536,1536);Object.assign(sun.shadow.camera,{left:-18,right:18,top:22,bottom:-22,near:1,far:90});sun.shadow.bias=-.0012;sun.shadow.normalBias=.05}
 sky=new Mesh(new SphereGeometry(200,32,20),new ShaderMaterial({side:BackSide,depthWrite:false,fog:false,uniforms:{n:{value:0},t:{value:0}},vertexShader:"varying vec3 v;void main(){v=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}",
  fragmentShader:`varying vec3 v;uniform float n,t;float h(vec2 p){return fract(sin(dot(p,vec2(12.98,78.23)))*43758.5);}
  void main(){float y=v.y;vec3 a=mix(vec3(1.,.72,.36),vec3(.94,.42,.30),smoothstep(0.,.18,y));a=mix(a,vec3(.42,.38,.52),smoothstep(.14,.36,y));a=mix(a,vec3(.07,.23,.38),smoothstep(.3,.75,y));
  vec3 b=mix(vec3(.88,.40,.24),vec3(.24,.24,.42),smoothstep(0.,.2,y));b=mix(b,vec3(.03,.10,.22),smoothstep(.12,.5,y));vec3 c=mix(a,b,n);
  float band=sin(v.x*9.+y*50.+sin(v.x*4.+t*.02)*2.)*.5+.5;c+=vec3(.16,.07,.03)*smoothstep(.62,1.,band)*smoothstep(.03,.1,y)*smoothstep(.42,.16,y)*step(v.z,0.);
  vec3 sd=normalize(vec3(-.12,.165-n*.09,-1.));float d=distance(v,sd);c=mix(c,vec3(1.,.40,.10),smoothstep(.108,.103,d));c+=vec3(1.,.55,.22)*exp(-d*4.2)*.5;
  vec2 g=floor(v.xy*150.);float s=step(.9965,h(g))*step(v.z,.3);c+=s*smoothstep(.2,.5,y)*(.35+n*.6)*(.6+.4*sin(t*2.+h(g+3.)*40.));gl_FragColor=vec4(c,1.);
  #include <colorspace_fragment>
  }`}));scene.add(sky);
 const b=new Batch(),g=new Batch();
 // road, footpath, paint
 b.box(9,.1,130,0x4b4552,0,-.05,-40);for(const s of[-1,1]){b.box(1.9,.24,130,0xb7a695,s*5.4,.07,-40);b.box(.16,.27,130,0xf4ead6,s*4.46,.08,-40);for(let z=18;z>-76;z-=2)if(((z/2)|0)%2)b.box(.17,.28,1,0x1e1b1b,s*4.46,.082,z);b.box(60,.1,130,0x6d5b52,s*36,-.06,-40)}
 for(let z=14;z>-72;z-=4.2)b.box(.16,.02,2,0xf1dfae,0,.01,z);for(const z of[-8,-72])for(let i=-4;i<5;i++)b.box(.55,.02,2.2,0xf1ead8,i*.95,.012,z);
 for(const s of SHOPS)shop(s,b,g);
 const P=[0xe9b98a,0x8fb8b0,0xd98e73,0xc9b26b,0xa7bcd0,0xdba0a0,0xf0d7a7,0x9cae7e];
 for(const s of[-1,1]){let z=22;while(z>-73){let w=6+rnd()*3.4;const hit=SHOPS.find(q=>q.side===s&&z>q.z-4.9&&z-w<q.z+4.9);if(hit){const room=z-(hit.z+4.9);if(room>3)building(b,g,s,z-room/2,room-.15,6.5+rnd()*6,pick(P));z=hit.z-4.9;continue}building(b,g,s,z-w/2,w-.15,7+rnd()*6.5,pick(P));z-=w}}
 // a far skyline
 for(let i=0;i<34;i++){const x=(i-17)*5.4;if(Math.abs(x)<9)continue;b.box(4.8,9+rnd()*12,4,pick([0x9b5b52,0x8a5560,0xa8694f]),x,6,-94-rnd()*8)}
 // poles, wires, bulbs
 const bp=[],bc=[],col=[0xffd98a,0xff7aa8,0x8fe3c2,0xffb14d,0x9ec9ff].map(c=>new Color(c));
 const PZ=[12,-.6,-11.3,-22.9,-39.8,-45.2,-53.3,-64.7];for(let i=0;i<PZ.length;i++){const z=PZ[i],L=z-(PZ[i+1]??z);for(const s of[-1,1]){b.add(new CylinderGeometry(.09,.13,7.6,7),0x4d4a50,s*4.95,3.8,z);b.box(1.3,.09,.09,0x4d4a50,s*4.95,7.1,z);for(let k=-1;k<2;k++)b.add(new CylinderGeometry(.05,.05,.18,6),0xe8e2d2,s*4.95+k*.5,7.22,z);if(L)for(let k=-1;k<2;k++)for(let q=0;q<8;q++){const t=(q+.5)/8,dip=L*.05,y=7.25-Math.sin(t*Math.PI)*dip,sl=Math.cos(t*Math.PI)*dip*Math.PI/L;b.box(.025,.025,L/8+.03,0x1a1a1e,s*4.95+k*.5,y,z-t*L,0,sl)}}}
  [7,1,-6,-11.6,-23,-28.2,-40,-45.4,-53.3,-64.7].forEach((zz,q)=>{const r=q%2;for(let k=0;k<=20;k++){const t=k/20;bp.push(lerp(-5.7,5.7,t),6.9-Math.sin(t*Math.PI)*1.5+(r?.5:0),zz+(r?Math.sin(t*3)*.5:0));const c=r?col[k%5]:col[0];bc.push(c.r,c.g,c.b)}});
 const bg=new BufferGeometry();bg.setAttribute("position",new Float32BufferAttribute(bp,3));bg.setAttribute("color",new Float32BufferAttribute(bc,3));bulbBase=bc.slice();
 bulbs=new Points(bg,new PointsMaterial({size:.85,map:soft("255,255,255"),vertexColors:true,transparent:true,blending:AdditiveBlending,depthWrite:false,fog:false}));scene.add(bulbs);const core=new Points(bg,new PointsMaterial({size:.17,color:0xfff6e0,fog:false}));scene.add(core);
 // pools of light on the road, one colour for each shop
 for(const s of SHOPS){const m=new Mesh(new PlaneGeometry(s.side?11:20,s.side?13:15),new MeshBasicMaterial({map:soft([s.glow>>16,s.glow>>8&255,s.glow&255].join(",")),transparent:true,blending:AdditiveBlending,depthWrite:false,opacity:.5}));m.rotation.x=-Math.PI/2;m.position.set(s.side*3.4,.03,s.side?s.z:s.z+4);scene.add(m);s.pool=m}
 // the chai stall
 {const z=-3.5,x=4.75;b.box(1.5,.95,2.4,0x2a8f82,x,.65,z);b.box(1.7,.1,2.6,0xf0d9a8,x,1.15,z);for(const q of[-1.2,1.2]){b.box(.07,1.6,.07,0x5a4636,x-.6,1.9,z+q);b.box(.07,1.6,.07,0x5a4636,x+.6,1.9,z+q)}for(let i=0;i<6;i++)b.box(2.1,.07,.48,i%2?0xf7ecd6:0xd1382c,x-.1,2.72,z-1.2+i*.48,0,0,.14);b.add(new CylinderGeometry(.24,.2,.34,12),0xc9cfd3,x,1.38,z-.5);b.add(new CylinderGeometry(.3,.3,.12,12),0x2a2a2a,x,1.24,z-.5);for(let i=0;i<5;i++)b.add(new CylinderGeometry(.055,.045,.14,8),0xc77a3a,x-.35+(i%2)*.16,1.27,z+.2+i*.17);
  const t=new Mesh(new PlaneGeometry(2.3,.6),sign(384,100,(c,w,h)=>{c.fillStyle="#d1382c";c.fillRect(0,0,w,h);lettering(c,"चाय CHAI",w/2,h/2+5,72,D,"#ffe08a")}));t.position.set(x-.98,.7,z);t.rotation.y=-Math.PI/2;scene.add(t);
  steam=[];for(let i=0;i<5;i++){const m=new Mesh(new PlaneGeometry(.6,.6),new MeshBasicMaterial({map:soft("255,244,230"),transparent:true,depthWrite:false,opacity:.3}));m.position.set(x,1.6,z-.5);scene.add(m);steam.push(m)}}
 // people on the footpath
 const K=[0xe4572e,0x2e86ab,0xf2c14e,0xa23b72,0x3b8f6a,0xf4f1e8,0xd1495b,0x5b5f97];
 for(let i=0;i<18;i++){const p=new Batch(),c=pick(K),sk=pick([0x8d5a3b,0xa9714b,0x70452c]),lady=rnd()>.5;p.add(new CylinderGeometry(lady?.2:.23,lady?.34:.27,lady?1.1:.75,9),c,0,lady?.72:.95,0);if(!lady)for(const q of[-.11,.11])p.add(new CylinderGeometry(.09,.08,.62,7),0x3b4254,q,.33,0);p.add(new SphereGeometry(.17,9,8),sk,0,1.5,0);p.add(new SphereGeometry(.185,9,7,0,Math.PI*2,0,Math.PI*.55),rnd()>.75?pick(K):0x1b1512,0,1.53,.02);for(const q of[-1,1])p.add(new CylinderGeometry(.055,.05,.62,6),lady?c:sk,q*.29,1.02,0,0,0,q*.16);if(lady)p.box(.42,.5,.06,pick(K),.06,1.15,.2,0,0,.35);const m=p.mesh(LIT);const s=i%2?1:-1;m.position.set(s*(5.05+rnd()*.55),.19,14-i*4.8-rnd()*2);m.rotation.y=rnd()*6.3;m.userData={walk:rnd()>.4?(rnd()>.5?1:-1)*(.35+rnd()*.4):0,o:rnd()*9};scene.add(m);people.push(m)}
 // birds that leave when you come close
 for(let i=0;i<14;i++){const m=new Group(),q=new Batch();q.add(new SphereGeometry(.1,7,5).scale(.8,.8,1.6),0x6c7a89,0,0,0);q.add(new SphereGeometry(.06,6,5),0x4a7c74,0,.08,-.15);m.add(q.mesh(LIT,false));for(const s of[-1,1]){const w=new Mesh(new PlaneGeometry(.26,.15).translate(s*.13,0,0),new MeshLambertMaterial({color:0x8593a1,side:DoubleSide}));w.rotation.x=-Math.PI/2;m.add(w)}m.userData={x:(rnd()-.5)*4,z:-43+(rnd()-.5)*5,a:rnd()*6.3,s:3+rnd()*3};m.position.set(m.userData.x,.1,m.userData.z);m.rotation.y=rnd()*6;scene.add(m);birds.push(m)}
 for(let i=0;i<5;i++){const k=new Group(),q=new Shape();q.moveTo(0,1);q.lineTo(.8,.1);q.lineTo(0,-.9);q.lineTo(-.8,.1);const c=[0xff4d6d,0xffd21f,0x23c4a8,0xff8c1a,0xf4f1e8][i];const m=new Mesh(new ExtrudeGeometry(q,{depth:.02,bevelEnabled:false}),new MeshBasicMaterial({color:c}));k.add(m);for(let t=1;t<5;t++){const r=new Mesh(new PlaneGeometry(.26,.16),new MeshBasicMaterial({color:c,side:DoubleSide}));r.position.set(0,-.9-t*.34,0);r.userData.t=t;k.add(r)}k.userData={x:-13+i*6.5,y:15+(i%3)*2.6,z:-22-i*9};k.scale.setScalar(1.25);scene.add(k);kites.push(k)}
 // the metro line over the end of the road
 b.box(120,.7,3.4,0xc7b7a3,0,10.6,-66);b.box(120,.5,.2,0xa89782,0,11.1,-64.4);for(const x of[-8,8,-26,26])b.box(1.4,10.4,1.8,0xb5a48f,x,5.2,-66);
 {const t=new Group(),q=new Batch(),w=new Batch();for(let i=0;i<5;i++){const x=i*8.2;q.box(8,2.3,2.4,0xe9edf0,x,0,0);q.box(8,.34,2.44,0xd1382c,x,-.65,0);for(let k=0;k<5;k++)w.box(1.05,.85,2.46,0xffe3a0,x-3.1+k*1.55,.3,0)}t.add(q.mesh(LIT,false),w.mesh(GLOW,false));t.position.set(-90,12.2,-66);scene.add(t);train=t}
 scene.add(b.mesh(LIT),g.mesh(GLOW,false));
 // marigold petals
 {const n=160,p=[],o=[];for(let i=0;i<n;i++){p.push(-9+rnd()*8,rnd()*8,-22+rnd()*10);o.push(rnd())}const q=new BufferGeometry();q.setAttribute("position",new Float32BufferAttribute(p,3));petals=new Points(q,new PointsMaterial({size:.24,map:petal(),color:0xffa41f,transparent:true,opacity:0,depthWrite:false}));petals.userData=o;scene.add(petals)}
 auto=rickshaw();scene.add(auto);cow=cowModel();scene.add(cow);
}
function size(){const w=canvas.clientWidth,h=canvas.clientHeight;if(!w||!h)return;renderer.setPixelRatio(Math.min(devicePixelRatio||1,ratio));renderer.setSize(w,h,false);camera.aspect=w/h;camera.fov=w<h?64:48;camera.updateProjectionMatrix()}
let ratio=phone?1.5:1.75;

/* sound, only after a tap */
let ac;function horn(){S.honk=1;try{ac=ac||new(window.AudioContext||window.webkitAudioContext)();const t=ac.currentTime,g=ac.createGain();g.connect(ac.destination);g.gain.value=.0001;for(const[a,l]of[[0,.13],[.19,.3]]){g.gain.setValueAtTime(.0001,t+a);g.gain.exponentialRampToValueAtTime(.12,t+a+.02);g.gain.setValueAtTime(.12,t+a+l-.03);g.gain.exponentialRampToValueAtTime(.0001,t+a+l)}for(const f of[392,494]){const o=ac.createOscillator();o.type="sawtooth";o.frequency.value=f;const q=ac.createBiquadFilter();q.type="lowpass";q.frequency.value=1500;o.connect(q).connect(g);o.start(t);o.stop(t+.55)}}catch{}
 if(Math.abs(S.z-cow.position.z)<16&&!S.cowSide){S.cowSide=1;say("Thank you, says the cow.")}
 if(S.z>-58&&S.z<-30)S.birds=S.birds||S.t}
const hint=document.getElementById("hint");let hintT;function say(t){if(!hint||hint.textContent===t)return;hint.textContent=t;hint.classList.add("on");clearTimeout(hintT);hintT=setTimeout(()=>hint.classList.remove("on"),3600)}
const spot=s=>s.side?{x:s.side*2.1,z:s.z+1.5}:{x:0,z:-69.5};
function drive(id){const s=SHOPS.find(q=>q.id===id);if(!s)return;S.moved=true;if(still){const p=spot(s);S.x=p.x;S.z=p.z;S.yaw=0;if(!s.side||s.z<-25)S.cowSide=1;step(.001);place(1);draw()}else S.go=s}
function step(dt){
 S.t+=dt;let up=(keys.ArrowUp||keys.w?1:0)-(keys.ArrowDown||keys.s?1:0)-pad.y,lr=(keys.ArrowRight||keys.d?1:0)-(keys.ArrowLeft||keys.a?1:0)+pad.x;up=clamp(up,-1,1);lr=clamp(lr,-1,1);
 if(Math.abs(up)>.1||Math.abs(lr)>.1){S.go=null;S.moved=true}
 if(S.go){const p=spot(S.go),dz=p.z-S.z,dir=Math.sign(dz)||-1;let tx=p.x;if(!S.cowSide&&dir<0&&S.z>cow.position.z-1&&S.z<cow.position.z+13&&p.z<cow.position.z)tx=-2.6;up=clamp(Math.abs(dz)/5,0,1)*(dir<0?1:-1);const want=clamp((tx-S.x)*.34,-.5,.5);lr=clamp((want+S.yaw)*3,-1,1)*(dir<0?1:-1);if(Math.abs(dz)<.35){S.go=null;up=0}}
 const top=up<0?5:11.5;S.v+=(up*top-S.v)*Math.min(1,dt*(up?1.7:2.6));S.steer+=(lr-S.steer)*Math.min(1,dt*8);
 S.yaw-=S.steer*clamp(S.v/5,-1,1)*1.25*dt;S.yaw=clamp(S.yaw,-.75,.75);if(!lr)S.yaw*=1-Math.min(1,dt*1.6*Math.min(1,Math.abs(S.v)/3));
 S.x-=Math.sin(S.yaw)*S.v*dt;S.z-=Math.cos(S.yaw)*S.v*dt;if(Math.abs(S.x)>3.5){S.x=clamp(S.x,-3.5,3.5);S.yaw*=.9}S.z=clamp(S.z,-70.5,12);
 // the cow has the right of way
 const cz=cow.position.z;if(!S.cowSide){const d=Math.hypot(S.x-cow.position.x,(S.z-cz)*.75);if(d<2.1&&S.v>0&&S.z>cz){S.v=0;S.z+=.03;say(phone?"Cow. Press the horn, or go around.":"Cow. Press H for the horn, or go around.")}}
 else if(cow.position.x<4.9){cow.position.x+=dt*1.5;cow.rotation.y+=(-Math.PI/2-cow.rotation.y)*dt*4;cow.position.y=.05+Math.abs(Math.sin(S.t*8))*.05+(cow.position.x>4.3?.19:0)}
 cow.userData.head.rotation.x=Math.sin(S.t*1.3)*.12;cow.userData.head.rotation.y=Math.sin(S.t*.6)*.3;
 if(!S.birds&&Math.abs(S.z+43)<5.5)S.birds=S.t;
}
function place(dt){
 const T=S.t,n=clamp((9-S.z)/80,0,1),still0=still?0:1;
 auto.position.set(S.x,Math.sin(T*31)*.008*still0*(1+Math.abs(S.v)*.12),S.z);auto.rotation.set(-S.v*.0025,S.yaw,S.steer*S.v*.006);for(const w of wheels)w.rotation.x-=S.v*dt/.32;front.rotation.y=-S.steer*.45;
 // camera
 if(S.enter){const e=S.enter;e.k=Math.min(1,e.k+dt/1.05);const s=e.s,k=ease(e.k);const to=s.side?new Vector3(s.side*4.6,1.9,s.z):new Vector3(0,2.2,s.z+3);const lk=s.side?new Vector3(s.side*8,1.8,s.z):new Vector3(0,2.4,s.z-3);camera.position.lerpVectors(e.from,to,k);S.look.lerpVectors(e.look,lk,Math.min(1,k*1.4));camera.lookAt(S.look);if(e.k>=1&&!e.done){e.done=1;location.href=s.href}}
 else{const ta=camera.aspect<1,nr=S.near&&Math.abs(S.v)<2.5?1:0;S.lean=lerp(S.lean||0,nr,Math.min(1,dt*2.2));const s=S.near,sx=s?s.side:0;
  const c=new Vector3(S.x*(.55-.3*S.lean)-sx*2.7*S.lean+Math.sin(S.yaw)*3,(ta?4:3.35)+(s&&!s.side?1:0)*S.lean,S.z+(ta?9.2:7.4)+S.lean*(ta?1:.9));S.cam.lerp(c,Math.min(1,dt*4));camera.position.copy(S.cam);
  if(!S.moved&&!still){camera.position.x+=Math.sin(T*.35)*.35;camera.position.y+=Math.sin(T*.5)*.12}
  const l=new Vector3(S.x*.6+sx*4.6*S.lean,(ta?2.5:2.75)+(s?.55:0)*S.lean+(s&&!s.side?3:0)*S.lean,S.z-(ta?8:9)+(s&&s.side?4.6:0)*S.lean);S.look.lerp(l,Math.min(1,dt*4));camera.lookAt(S.look)}
 // dusk goes to night as you drive
 sky.position.copy(camera.position);sky.material.uniforms.n.value=n;sky.material.uniforms.t.value=T;scene.fog.color.setRGB(lerp(.86,.34,n),lerp(.36,.17,n),lerp(.17,.17,n));hemi.intensity=lerp(2.3,1.55,n);sun.intensity=lerp(2.9,1.2,n);fill.intensity=lerp(1.25,.8,n);sun.position.set(S.x-14,20,S.z-34);sun.target.position.set(S.x,0,S.z-6);beam.material.opacity=lerp(.25,.7,n);
 const a=bulbs.geometry.attributes.color;if(still0)for(let i=0;i<a.count;i+=1){const f=.62+.38*Math.sin(T*3+i*1.7);a.array[i*3]=bulbBase[i*3]*f;a.array[i*3+1]=bulbBase[i*3+1]*f;a.array[i*3+2]=bulbBase[i*3+2]*f}a.needsUpdate=!!still0;
 let near=null;for(const s of SHOPS){const p=spot(s),d=Math.abs(S.z-p.z),on=d<(s.side?5.2:7);if(on)near=s;s.open=lerp(s.open||0,on||still?1:0,Math.min(1,dt*3.4));s.pool.material.opacity=.32+.4*s.open+Math.sin(T*2+s.z)*.03;if(s.shut){s.shut.scale.y=Math.max(.04,1-s.open*.95)}}
 if(near!==S.near){S.near=near;document.body.classList.toggle('at',!!near);dispatchEvent(new CustomEvent("gali:near",{detail:near&&{id:near.id,name:near.name,line:near.line,href:near.href}}));}
 for(const p of people){const u=p.userData;if(u.walk&&still0){p.position.z+=u.walk*dt;p.rotation.y=u.walk>0?0:Math.PI;p.position.y=.19+Math.abs(Math.sin(T*6+u.o))*.045;if(p.position.z>18||p.position.z<-68)u.walk*=-1}else p.position.y=.19+Math.sin(T*1.5+u.o)*.012}
 for(const m of birds){const u=m.userData;if(S.birds){const k=T-S.birds,r=k*u.s;m.position.set(u.x+Math.cos(u.a)*r*.8,.1+k*2.4+k*k*.5,u.z-Math.abs(Math.sin(u.a))*r);m.rotation.y=Math.atan2(-Math.cos(u.a),Math.abs(Math.sin(u.a)));const f=Math.sin(T*26+u.a)*1;m.children[1].rotation.y=f;m.children[2].rotation.y=-f;m.visible=k<9;if(k>13&&S.z>-32)S.birds=0}else{m.visible=true;m.position.set(u.x,.1+Math.max(0,Math.sin(T*5+u.a*7)-.8)*.12,u.z);m.children[1].rotation.y=1.3;m.children[2].rotation.y=-1.3}}
 for(const k of kites){const u=k.userData;k.position.set(u.x+Math.sin(T*.5+u.z)*1.9,u.y+Math.sin(T*.8+u.x)*.8,u.z);k.rotation.z=Math.sin(T*.9+u.x)*.35;for(const r of k.children)if(r.userData.t)r.position.x=Math.sin(T*3+r.userData.t)*.1*r.userData.t}
 train.position.x=((T*13)%190)-105;for(let i=0;i<steam.length;i++){const m=steam[i],k=(T*.35+i/5)%1;m.position.set(4.75+Math.sin(k*5+i)*.14,1.6+k*1.6,-4);m.scale.setScalar(.5+k*1.3);m.material.opacity=.32*(1-k);m.quaternion.copy(camera.quaternion)}
 flash.material.color.setScalar(still0&&T%3.4<.09?1:.3);SHOPS[1].pool.material.opacity+=still0&&T%3.4<.09?.55:0;for(let i=0;i<rings.length;i++){const r=rings[i],k=(T*.55+i/3)%1;r.scale.setScalar(.7+k*1.7);r.position.x=-5.9+1.5+k*2.6;r.material.opacity=(1-k)*.85}
 const pe=SHOPS[0].open;petals.material.opacity=lerp(petals.material.opacity,pe>.4?.95:0,Math.min(1,dt*2));if(pe>.05){const q=petals.geometry.attributes.position,o=petals.userData;for(let i=0;i<q.count;i++){let y=q.getY(i)-dt*(.7+o[i]);if(y<.05)y=7.5+o[i];q.setXYZ(i,q.getX(i)+Math.sin(T*2+i)*dt*.35,y,q.getZ(i))}q.needsUpdate=true}
 const d=new Date(),h=SHOPS.find(q=>q.id==="jobs").hands;h[0].rotation.z=-(d.getHours()%12+d.getMinutes()/60)*Math.PI/6;h[1].rotation.z=-d.getMinutes()*Math.PI/30;
}
function draw(){renderer.render(scene,camera)}
let last=0,seen=true,slow=0,frames=0,raf=0;
function loop(t){raf=0;if(!seen||document.hidden)return;const ms=t-last,dt=Math.min(.05,ms/1000||.016);last=t;
 // on a slow phone, drop the sharpness first and the shadows next
 if(ms<250){frames++;slow+=ms;if(frames===50){const avg=slow/50;frames=slow=0;if(avg>30&&ratio>.8){ratio=Math.max(.8,ratio-.35);size()}else if(avg>30&&renderer.shadowMap.enabled){renderer.shadowMap.enabled=false;sun.castShadow=false}}}
 step(dt);place(dt);draw();raf=requestAnimationFrame(loop)}
function wake(){if(!raf&&!still&&seen&&!document.hidden){last=performance.now();raf=requestAnimationFrame(loop)}}
function enter(id){const s=SHOPS.find(q=>q.id===id);if(!s||still||S.enter)return false;S.enter={s,k:0,from:camera.position.clone(),look:S.look.clone()};document.documentElement.style.setProperty("--door","#"+new Color(s.wall).getHexString());document.body.classList.add("entering");return true}
async function start(){
 // the signs need the letters first. If they are slow, paint with what is there
 await Promise.race([Promise.all([document.fonts.load("700 80px Khand","काम Kaam"),document.fonts.load('700 80px "Baloo 2"',"रिश्ता Rishta")]).catch(()=>{}),new Promise(r=>setTimeout(r,2500))]);
 build();size();step(.001);place(1);S.cam.set(0,3.4,17);draw();S.ready=true;document.body.classList.add("live");
 new ResizeObserver(()=>{size();if(still)draw()}).observe(canvas);
 new IntersectionObserver(e=>{seen=e[0].isIntersecting;wake()}).observe(canvas);document.addEventListener("visibilitychange",wake);
 const typing=e=>/INPUT|TEXTAREA|SELECT/.test(e.target.tagName);
 addEventListener("keydown",e=>{if(typing(e)||e.ctrlKey||e.metaKey||e.altKey||!seen||scrollY>innerHeight*.45)return;const k=e.key.length===1?e.key.toLowerCase():e.key;if(/^Arrow|^[wasd]$/.test(k)){if(document.activeElement&&document.activeElement!==document.body&&document.activeElement!==canvas&&!/^[wasd]$/.test(k)&&document.activeElement.closest("[role=tablist]"))return;keys[k]=1;e.preventDefault()}if(k==="h")horn()});
 addEventListener("keyup",e=>{keys[e.key.length===1?e.key.toLowerCase():e.key]=0});addEventListener("blur",()=>{for(const k in keys)keys[k]=0});
 let dn=null;const ray=new Raycaster(),hits=SHOPS.map(s=>s.hit),over=e=>{const r=canvas.getBoundingClientRect();ray.setFromCamera(new Vector2((e.clientX-r.left)/r.width*2-1,-(e.clientY-r.top)/r.height*2+1),camera);if(ray.intersectObject(cow,true).length)return"cow";const h=ray.intersectObjects(hits)[0];return h&&h.object.userData.shop};
 canvas.addEventListener("pointerdown",e=>dn=[e.clientX,e.clientY]);canvas.addEventListener("pointerup",e=>{if(!dn||Math.hypot(e.clientX-dn[0],e.clientY-dn[1])>9)return;const o=over(e);if(o==="cow")horn();else if(o){if(S.near===o&&Math.abs(S.v)<1)dispatchEvent(new CustomEvent("gali:enter",{detail:o.id}));else drive(o.id)}});
 canvas.addEventListener("pointermove",e=>{if(e.pointerType==="mouse")canvas.style.cursor=over(e)?"pointer":"default"});
 canvas.addEventListener("webglcontextlost",e=>{e.preventDefault();seen=false;document.body.classList.remove("live")});
 addEventListener("pageshow",e=>{if(e.persisted&&S.enter){S.enter=null;document.body.classList.remove("entering");wake()}});
 wake();dispatchEvent(new Event("gali:ready"))}
window.Gali={drive,horn,enter,pad,state:S,still,shops:SHOPS.map(({id,name,line,href})=>({id,name,line,href})),peek(z,x=0){S.z=z;S.x=x;S.moved=true;for(let i=0;i<90;i++){step(.016);place(.05)}draw()}};
start().catch(e=>{console.warn("The street could not be drawn here.",e&&e.message);document.body.classList.add("flat")});

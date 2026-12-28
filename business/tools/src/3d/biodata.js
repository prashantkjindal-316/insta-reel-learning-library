// The biodata as one real card. window.Card3D(canvas,api) is called by biodata.html.
import {Scene,PerspectiveCamera,Mesh,Group,PlaneGeometry,BoxGeometry,BufferGeometry,Float32BufferAttribute,MeshPhysicalMaterial,MeshStandardMaterial,MeshBasicMaterial,ShaderMaterial,InstancedMesh,Object3D,Color,Vector2,Vector3,DirectionalLight,HemisphereLight,MultiplyBlending,BackSide,FrontSide,DoubleSide,CanvasTexture,RepeatWrapping} from 'three';
import {damp,clamp,ease,renderer,studio,tex,canvas,loop} from './stage.js';import {marigold,rnd} from './flower.js';
const PW=1,PH=1754/1240,BW=1.07,BH=PH+.07;
function grain(n,k){const c=canvas(n,n),x=c.getContext('2d'),d=x.createImageData(n,n),R=rnd(9);for(let i=0;i<d.data.length;i+=4){const v=128+(R()-.5)*k;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255}x.putImageData(d,0,0);x.globalAlpha=.5;x.drawImage(c,0,0,n/3,n/3,0,0,n,n);return c}
/* light falling through a carved stone window */
function jaali(){const n=512,c=canvas(n,n),x=c.getContext('2d'),s=n/4;x.fillStyle='#000';x.fillRect(0,0,n,n);x.filter='blur(3px)';x.fillStyle='#fff';
  const star=(a,b,r,q,k=8)=>{x.beginPath();for(let i=0;i<k*2;i++){const t=i*Math.PI/k+Math.PI/k/2;x.lineTo(a+Math.cos(t)*r*(i%2?1:q),b+Math.sin(t)*r*(i%2?1:q))}x.closePath();x.fill()};
  for(let i=-1;i<6;i++)for(let j=-1;j<6;j++){star(i*s,j*s,s*.37,.74);star((i+.5)*s,(j+.5)*s,s*.25,.55,4);for(const[a,b]of[[.5,0],[0,.5]])star((i+a)*s,(j+b)*s,s*.085,.8,4)}return c}
function soft(){const c=canvas(256,256),x=c.getContext('2d');x.filter='blur(20px)';x.fillStyle='#000';x.fillRect(50,50,156,156);return c}
window.Card3D=(cv,api)=>{
  const r=renderer(cv),sc=new Scene(),cam=new PerspectiveCamera(26,1,.1,30),small=()=>innerWidth<900;
  sc.environment=studio(r,'#8a8078',[[3.2,2.6,4,3.4,3.4,'#fffaf2',8],[-4,1.5,3.4,1.6,6,'#fff3e2',8],[0,5,1.6,7,1.6,'#ffffff',7],[4.4,-1.6,2,.9,5,'#ffd9a8',6],[-1.2,-3,4,5,1,'#fff0dd',4]]);sc.environmentIntensity=.8;
  const key=new DirectionalLight('#fffaf3',1.75);key.position.set(1.8,2.6,3.4);sc.add(key,new HemisphereLight('#ffffff','#b9a8a0',.85));
  /* the wall */
  const wm=new ShaderMaterial({toneMapped:false,uniforms:{room:{value:new Color('#7c0a35')},gobo:{value:tex(jaali(),false)},noise:{value:tex(grain(256,150),false)},sh:{value:new Vector2()},t:{value:0},c:{value:new Vector2()}},
    vertexShader:'varying vec2 p;void main(){p=position.xy;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
    fragmentShader:`uniform vec3 room;uniform sampler2D gobo,noise;uniform vec2 sh,c;uniform float t;varying vec2 p;
      void main(){float n=texture2D(noise,p*.23).r*.6+texture2D(noise,p*.9).r*.4;float d=length((p-c)*vec2(.62,.55));float glow=exp(-d*d*.9);vec2 q=p*mat2(.86,.30,-.42,.95);
      float g=texture2D(gobo,q*.42+sh).r;float far=smoothstep(2.9,.4,length(p-c-vec2(.35,.25)));vec3 k=room*(.30+.75*glow)*(.80+.42*n);k+=(room*1.05+vec3(.20,.095,.03))*g*far*(.50+.25*n);k*=mix(.72,1.,smoothstep(-2.4,.4,p.y));gl_FragColor=vec4(k,1.);
      #include <colorspace_fragment>
      }`});
  for(const k of['gobo','noise']){const t=wm.uniforms[k].value;t.wrapS=t.wrapT=RepeatWrapping}
  const wall=new Mesh(new PlaneGeometry(16,9),wm);wall.position.z=-.75;sc.add(wall);
  const shade=new Mesh(new PlaneGeometry(1,1),new MeshBasicMaterial({map:tex(soft()),transparent:true,opacity:.62,depthWrite:false,toneMapped:false}));shade.position.z=-.74;sc.add(shade);
  /* the card */
  const card=new Group();sc.add(card);const bump=tex(grain(256,90),false);bump.wrapS=bump.wrapT=RepeatWrapping;bump.repeat.set(5,7);
  const cw=860,ch=Math.round(cw*BH/BW),C=['col','orm'].map(()=>canvas(cw,ch)),CI=['col','orm'].map(()=>canvas(430,Math.round(ch/2))),po=canvas(310,438);
  const T={cc:tex(C[0]),co:tex(C[1],false),ic:tex(CI[0]),io:tex(CI[1],false),pc:tex(api.page),po:tex(po,false)};
  const foil=(map,orm,side)=>new MeshPhysicalMaterial({map,metalnessMap:orm,roughnessMap:orm,metalness:1,roughness:1,bumpMap:orm,bumpScale:1.6,side});
  const board=new Mesh(new BoxGeometry(BW,BH,.016),[0,0,0,0,0,0].map((_,i)=>i<4?new MeshStandardMaterial({color:'#d9a441',metalness:1,roughness:.34}):new MeshStandardMaterial({color:'#a30d2c',roughness:.7})));card.add(board);
  const pm=new MeshPhysicalMaterial({map:T.pc,metalnessMap:T.po,roughnessMap:T.po,metalness:1,roughness:1,bumpMap:bump,bumpScale:.35});const page=new Mesh(new PlaneGeometry(PW,PH),pm);page.position.z=.0095;card.add(page);
  const line=new Mesh(new PlaneGeometry(1,1),new MeshBasicMaterial({color:'#ffd27a',transparent:true,opacity:0,blending:MultiplyBlending,premultipliedAlpha:true,toneMapped:false,depthWrite:false}));line.position.z=.012;card.add(line);
  /* the cover bends as it opens, like stiff card does */
  const SG=22,cg=new BufferGeometry(),cp=new Float32Array((SG+1)*6),cn=new Float32Array((SG+1)*6),uv=[],ix=[];for(let i=0;i<=SG;i++){uv.push(i/SG,0,i/SG,1);if(i<SG){const a=i*2;ix.push(a,a+2,a+1,a+1,a+2,a+3)}}
  cg.setAttribute('position',new Float32BufferAttribute(cp,3));cg.setAttribute('normal',new Float32BufferAttribute(cn,3));cg.setAttribute('uv',new Float32BufferAttribute(uv,2));cg.setIndex(ix);
  const cover=new Group();cover.add(new Mesh(cg,foil(T.cc,T.co,FrontSide)),new Mesh(cg,foil(T.ic,T.io,BackSide)));cover.children.forEach(m=>m.frustumCulled=false);card.add(cover);
  function bend(o){const th=-o*Math.PI*1.992,curl=Math.sin(clamp(o)*Math.PI)*.62*(o<.5?1:-1)+Math.sin(o*Math.PI*2)*.25,P=cg.attributes.position.array,N=cg.attributes.normal.array;let x=0,z=0;const d=BW/SG;
    for(let i=0;i<=SG;i++){const a=th+curl*(i/SG),k=i*6;if(i){x+=Math.cos(a)*d;z-=Math.sin(a)*d}const nx=Math.sin(a),nz=Math.cos(a);P.set([x,-BH/2,z,x,BH/2,z],k);N.set([nx,0,nz,nx,0,nz],k)}cg.attributes.position.needsUpdate=cg.attributes.normal.needsUpdate=true;cover.position.set(-BW/2,0,.02-.045*clamp(o*1.3-.3))}
  /* marigold strings and loose petals */
  const n=small()?34:64,D=new Object3D(),R=rnd(21),fm=new MeshStandardMaterial({vertexColors:true,roughness:.72,side:DoubleSide,emissive:'#5a1600',emissiveIntensity:.35}),fl=[new InstancedMesh(marigold(7),fm,n),new InstancedMesh(marigold(31),fm,n)],S=[];let used=0;
  const orange=new Color('#ff8a12'),gold=new Color('#ffc31f');for(const[x,l,z]of small()?[[-.86,5,-.1],[-.70,3,-.3],[.72,4,-.3],[.88,6,-.1]]:[[-.90,5,-.3],[-.76,3,-.45],[.78,4,-.45],[.93,8,-.05],[1.12,5,-.35],[1.30,9,.0]])for(let i=0;i<l&&used<n;i++){S.push({x,z,i,k:used%2,a:R()*6,b:R()*2-1,e:R()*2-1});fl[used%2].setColorAt(used>>1,((i/2|0)+Math.round(x*3))%2?orange:gold);used++}
  fl[0].count=Math.ceil(used/2);fl[1].count=used>>1;fl.forEach(m=>{m.frustumCulled=false;sc.add(m)});
  const ps=[];{const g=new BufferGeometry(),v=[],f=[];for(let i=0;i<=4;i++)for(let j=0;j<=2;j++){const u=i/4,s=j-1;v.push((u-.5),s*.34*Math.sin(Math.PI*(.1+.8*u)),.22*(u-.5)**2*4*.4+.12*s*s);if(i<4&&j<2){const p=i*3+j;f.push(p,p+3,p+1,p+1,p+3,p+4)}}g.setAttribute('position',new Float32BufferAttribute(v,3));g.setIndex(f);g.computeVertexNormals();var pet=new InstancedMesh(g,new MeshStandardMaterial({roughness:.6,side:DoubleSide,emissive:'#6a1c00',emissiveIntensity:.4}),70);for(let i=0;i<70;i++){ps.push({x:0,y:-9,z:0,a:R()*6,s:.6+R(),live:i<9});pet.setColorAt(i,i%3?orange:gold)}pet.frustumCulled=false;sc.add(pet)}
  /* state */
  let age=9,W=1,H=1,mx=0,my=0,px=0,py=0,drag=null,ry=.5,rx=0,ty=.5,tx=0,spin=0,open=0,want=0,dist=6,cy=0,cx=0,row=null,hot=0,top=1,off=0,flip=0,room=new Color('#7c0a35'),left=0,bounce=0;
  const place=(w,h)=>{W=w;H=h;cam.aspect=w/h;left=small()?0:Math.min(w*.205,360);cam.setViewOffset(w,h,-left,small()?-h*.03:0,w,h);cam.updateProjectionMatrix()};
  const fitH=(hh,ww)=>{const t=Math.tan(cam.fov*Math.PI/360),aw=(W-left*2)/H;return Math.max(hh/(2*t),ww/(2*t*Math.max(.3,aw)))};
  const pt=e=>{mx=clamp(e.clientX/innerWidth*2-1,-1,1);my=clamp(e.clientY/innerHeight*2-1,-1,1);if(drag){spin+=(e.clientX-drag.x)*.011;tx=clamp(tx+(e.clientY-drag.y)*.005,-.6,.6);drag={x:e.clientX,y:e.clientY}}};
  addEventListener('pointermove',pt,{passive:true});cv.addEventListener('pointerdown',e=>{drag={x:e.clientX,y:e.clientY};cv.classList.add('hold')});for(const k of['pointerup','pointercancel'])addEventListener(k,()=>{if(!drag)return;drag=null;cv.classList.remove('hold');spin=Math.round(spin/(Math.PI*2))*Math.PI*2;tx=0});
  const V=new Vector3();
  loop(r,cv,place,(dt,t)=>{
    px=damp(px,mx,4,dt);py=damp(py,my,4,dt);open=want>open?Math.min(want,open+dt/1.9):Math.max(want,open-dt/1.3);const o=ease(open);bend(o);const mid=Math.sin(o*Math.PI);
    flip=damp(flip,0,3.4,dt);bounce=damp(bounce,0,5,dt);ty=(row?.0:.10)*(1-o)+(row?.03:.09)*o+(1-o)*.42;ry=damp(ry,drag?ry:ty,5,dt);rx=damp(rx,tx,5,dt);const sp=damp(card.userData.sp||0,spin,drag?18:5,dt);card.userData.sp=sp;
    card.rotation.set(rx+py*(row?.02:.07)-.02,ry*.6+px*(row?.05:.16)+sp+flip*Math.PI*2,(1-o)*-.03);card.position.set(mid*.42,Math.sin(t*.9)*.008+bounce*.05,mid*-.2);
    let d,ay=0,ax=0;if(row&&o>.6){const h=Math.max(.30,(row[1]-row[0])+.34);d=fitH(h,small()?1.05:1.17);d=Math.max(d,fitH(.3,small()?1.05:1.17));ay=clamp(.5-(row[0]+row[1])/2/PH,-.40,.40)*PH;const vis=2*d*Math.tan(cam.fov*Math.PI/360)/2;ay=clamp(ay,-Math.max(0,PH/2+.06-vis),Math.max(0,PH/2+.06-vis))}else{d=fitH(small()?1.74-.62*o:1.80,small()?1.24-.18*o:1.35)*(1+.16*mid);if(small()){const vis=2*d*Math.tan(cam.fov*Math.PI/360)/2;ay=Math.max(0,PH/2+.05-vis)*o}}
    dist=damp(dist,d,3.2,dt);cy=damp(cy,ay,3.6,dt);cam.position.set(px*.12,cy-py*.05,dist);cam.lookAt(0,cy,0);
    top=cy+Math.tan(cam.fov*Math.PI/360)*(dist+.1);const cs=Math.abs(Math.cos(card.rotation.y));shade.position.set(-.16-px*.08,-.17+cy*0,-.74);shade.scale.set(1.62*BW*(.35+.65*cs)+mid*1.1,1.62*BH,1);
    age+=dt;hot=damp(hot,row&&o>.9&&age<1.3?1:0,5,dt);line.material.opacity=hot*.55;if(row){const a=(row[0]+row[1])/2,h=row[1]-row[0];line.position.y=damp(line.position.y,PH/2-a,9,dt);line.scale.set(.86,damp(line.scale.y,h+.012,9,dt),1)}
    const u=wm.uniforms;u.room.value.lerp(room,1-Math.exp(-2.6*dt));u.sh.value.set(px*.015+Math.sin(t*.17)*.012,py*.01+Math.cos(t*.13)*.01);
    /* strings hang from above the frame and swing a little */
    let i0=0,i1=0;const y0=Math.max(top,PH/2+.26)+.02;for(const s of S){const l=(s.i+.4)*.118,sw=Math.sin(t*.8+s.x*4)*.05+px*.05+bounce*.2;D.position.set(s.x+Math.sin(sw)*l*1.1,y0-l,s.z);D.rotation.set(-.25+s.e*.75,s.b*.95+px*.3,s.a);D.scale.set(.092,.092,.084);D.updateMatrix();s.k?fl[1].setMatrixAt(i1++,D.matrix):fl[0].setMatrixAt(i0++,D.matrix)}fl[0].instanceMatrix.needsUpdate=fl[1].instanceMatrix.needsUpdate=true;
    ps.forEach((p,i)=>{if(p.y<cy-2){if(!p.live){p.y=-9;D.scale.setScalar(0);D.position.set(0,-9,0);D.updateMatrix();pet.setMatrixAt(i,D.matrix);return}if(p.once)p.live=p.once=false;p.x=(R()-.5)*3.2;p.y=y0+R()*(p.fresh?.9:2.6);p.z=R()*1.1-.4;p.fresh=0}
      p.y-=dt*(.16+.1*p.s);p.x+=Math.sin(t*1.1*p.s+p.a)*dt*.1;D.position.set(p.x,p.y,p.z);D.rotation.set(t*p.s+p.a,t*.7*p.s,p.a);D.scale.setScalar(.045+.02*p.s);D.updateMatrix();pet.setMatrixAt(i,D.matrix)});pet.instanceMatrix.needsUpdate=true;
    r.render(sc,cam)});
  const A={
    page(){T.pc.needsUpdate=true},
    foil(){api.foil(po);T.po.needsUpdate=true},
    look(l){room.set(l.room);api.cover(C[0],C[1],false);api.cover(CI[0],CI[1],true);for(const k of['cc','co','ic','io'])T[k].needsUpdate=true;board.material[4].color.set(l.cover);board.material[5].color.set(l.cover);A.foil()},
    cover(){api.cover(C[0],C[1],false);T.cc.needsUpdate=T.co.needsUpdate=true},
    turn(){flip=1;bounce=1},focus(a){row=a&&a.map(v=>v/1240);age=0},open(v=1){want=v},petals(k=40){let c=0;for(const p of ps)if(!p.live&&c++<k){p.live=p.once=true;p.fresh=1}bounce=1},
    info:()=>({tris:r.info.render.triangles,calls:r.info.render.calls,open})};
  return A};

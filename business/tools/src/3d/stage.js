// What every 3D page shares: a renderer that slows its own appetite on weak phones, soft studio light, and easing.
import {WebGLRenderer,PMREMGenerator,Scene,Mesh,PlaneGeometry,SphereGeometry,MeshBasicMaterial,Color,NeutralToneMapping,BackSide,DoubleSide,CanvasTexture,SRGBColorSpace} from 'three';
export const damp=(a,b,k,dt)=>a+(b-a)*(1-Math.exp(-k*dt)),clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ease=t=>t<.5?4*t*t*t:1-(-2*t+2)**3/2;
export function renderer(cv){const r=new WebGLRenderer({canvas:cv,antialias:true,powerPreference:'high-performance'});r.toneMapping=NeutralToneMapping;r.toneMappingExposure=1;return r}
export function studio(r,walls='#6b1230',boxes=[]){const s=new Scene();s.add(new Mesh(new SphereGeometry(10,24,16),new MeshBasicMaterial({color:new Color(walls).multiplyScalar(.35),side:BackSide})));
  for(const[x,y,z,w,h,c,k]of boxes){const m=new Mesh(new PlaneGeometry(w,h),new MeshBasicMaterial({color:new Color(c).multiplyScalar(k),side:DoubleSide}));m.position.set(x,y,z);m.lookAt(0,0,0);s.add(m)}
  const p=new PMREMGenerator(r),t=p.fromScene(s,.035).texture;p.dispose();return t}
export function tex(cv,srgb=true,an=8){const t=new CanvasTexture(cv);if(srgb)t.colorSpace=SRGBColorSpace;t.anisotropy=an;return t}
export const canvas=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
/* runs while the page is in view, watches its own speed, and draws fewer dots if it falls behind */
export function loop(r,cv,size,frame){let was=0,slow=0,n=0,q=Math.min(2,devicePixelRatio||1),W=0,H=0,on=true,seen=true,dead=false;
  const fit=()=>{W=cv.clientWidth;H=cv.clientHeight;if(!W||!H)return;r.setPixelRatio(q);r.setSize(W,H,false);size(W,H)};new ResizeObserver(fit).observe(cv);new IntersectionObserver(e=>seen=e[0].isIntersecting).observe(cv);
  cv.addEventListener('webglcontextlost',e=>{e.preventDefault();dead=true;document.documentElement.classList.remove('live')});
  const go=t=>{if(dead)return;requestAnimationFrame(go);if(!seen||document.hidden||!W){was=0;return}const dt=was?(t-was)/1000:.016;was=t;if(dt<.9){slow+=dt;if(++n===45||slow>1.4){const a=slow/n;if(a>.024&&q>.7){q=Math.max(.7,q*.8);fit()}n=0;slow=0}}frame(Math.min(dt,.05),t/1000)};fit();requestAnimationFrame(go);return{get q(){return q}}}

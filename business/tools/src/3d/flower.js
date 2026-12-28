// A marigold with crinkled petals, built from numbers. Nothing to download.
import {BufferGeometry,Float32BufferAttribute} from 'three';
export const rnd=s=>()=>(s=s*16807%2147483647)/2147483647;
export function marigold(seed=7,NU=3,NV=2,K=11){const R=rnd(seed),U=(a,b)=>a+(b-a)*R(),v=[],c=[],f=[];
  for(let k=0;k<K;k++){const q=k/(K-1),n=Math.round(24-12*q),th=(-14+98*q**.85)*Math.PI/180;
    for(let i=0;i<n;i++){const a=(i+.5*(k%2)+U(-.22,.22))/n*2*Math.PI,t=th+U(-.13,.13),L=(1-.5*q)*U(.88,1.1),w=(.185-.05*q)*U(.9,1.15),ph=U(0,6.3),cu=U(.25,.75)*(1-1.7*q),b=.05+.1*(1-q);let x=b,z=.02+.3*q;const n0=v.length/3;
      for(let j=0;j<=NU;j++){const u=j/NU,an=t+cu*(.5-u)*1.5;if(j){x+=Math.cos(an)*L/NU;z+=Math.sin(an)*L/NU}const ww=w*(.3+.95*Math.sin(Math.PI*Math.min(1,.12+.62*u))**.8)*(j<NU?1:.82);
        for(let m=0;m<=NV;m++){const s=m/NV*2-1,y=s*ww,ruf=(Math.sin(s*5.5+ph)*.05+Math.sin(s*11+ph*2)*.022)*u**1.5,xx=x-Math.abs(s)**2.2*.09*u+ruf*.6,zz=z+.16*s*s*ww/.23*(.35+u*.5)+ruf;
          v.push(Math.cos(a)*xx-Math.sin(a)*y,Math.sin(a)*xx+Math.cos(a)*y,zz);const d=Math.min(1,.42+.58*u+.25*q);c.push(.62+.38*d,d*d*.96,d*d*d*.85)}}
      for(let j=0;j<NU;j++)for(let m=0;m<NV;m++){const p=n0+j*(NV+1)+m;f.push(p,p+NV+1,p+1,p+1,p+NV+1,p+NV+2)}}}
  const g=new BufferGeometry();g.setAttribute('position',new Float32BufferAttribute(v,3));g.setAttribute('color',new Float32BufferAttribute(c,3));g.setIndex(f);g.computeVertexNormals();return g}

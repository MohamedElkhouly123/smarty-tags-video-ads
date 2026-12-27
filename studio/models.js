import * as T from 'three';import{RoundedBoxGeometry as RB}from'three/addons/geometries/RoundedBoxGeometry.js';
const mat=(c,o={})=>new T.MeshPhysicalMaterial({color:c,roughness:.42,clearcoat:.5,clearcoatRoughness:.3,...o});
const mesh=(g,m,p=[0,0,0],r=[0,0,0],s=1)=>{const x=new T.Mesh(g,m);x.position.set(...p);x.rotation.set(...r);Array.isArray(s)?x.scale.set(...s):x.scale.setScalar(s);x.castShadow=x.receiveShadow=true;return x};
const G=(...a)=>{const g=new T.Group();a.forEach(x=>g.add(x));return g};
const box=(w,h,d,r,m,p,ro)=>mesh(new RB(w,h,d,5,r),m,p,ro),sph=(r,m,p,s)=>mesh(new T.SphereGeometry(r,40,28),m,p,[0,0,0],s),cap=(r,l,m,p,ro)=>mesh(new T.CapsuleGeometry(r,l,10,28),m,p,ro),cyl=(a,b,h,m,p,ro)=>mesh(new T.CylinderGeometry(a,b,h,128),m,p,ro),tor=(r,t,m,p,ro,arc=6.2832)=>mesh(new T.TorusGeometry(r,t,20,64,arc),m,p,ro);
export const qr=(()=>{const q=qrcode(0,'M');q.addData('https://new-smarty-tags.com');q.make();return q})();
const qrTex=(()=>{const n=qr.getModuleCount(),k=16,c=document.createElement('canvas');c.width=c.height=(n+4)*k;const x=c.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,c.width,c.width);x.fillStyle='#251B4D';for(let i=0;i<n;i++)for(let j=0;j<n;j++)if(qr.isDark(i,j))x.fillRect((j+2)*k,(i+2)*k,k,k);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t})();
const RED='#c4161f',IND='#4a3aa0',LAV='#cdcff9',SKIN='#f0b58d',GOLD='#f2b632';
// the logo mark itself, as a glossy tube
export function pin(){const m=mat('#d01824',{roughness:.22,clearcoat:1,clearcoatRoughness:.08});const P=new T.Path();const k=1/70,X=x=>(x-60)*k,Y=y=>(74-y)*k;
 const a0=Math.atan2(Y(66.13)-Y(51.5),X(104.63)),pts=[];const R=46*k;
 for(let i=0;i<=60;i++){const a=a0+(Math.PI-2*a0)*i/60;pts.push(new T.Vector3(R*Math.cos(a),Y(54.6)+R*Math.sin(a),0))}
 const bz=(a,b,c,d,n=22)=>{const B=new T.CubicBezierCurve(...[a,b,c,d].map(p=>new T.Vector2(X(p[0]),Y(p[1]))));for(let i=1;i<=n;i++){const p=B.getPoint(i/n);pts.push(new T.Vector3(p.x,p.y,0))}};
 bz([15.4,66.1],[26,108.8],[38,118],[60,140]);bz([60,140],[82,118],[94,108.8],[104.6,66.1]);pts.pop();
 const th=5.6*k;const c=new T.CatmullRomCurve3(pts,true,'catmullrom',.3);
 return G(mesh(new T.TubeGeometry(c,260,th,20,true),m),cap(th*.96,45*k,m,[X(82.5),Y(51),0],[0,0,Math.PI/2]),cap(th*.96,38*k,m,[X(41),Y(88),0],[0,0,Math.PI/2]),sph(9.4*k,m,[X(60),Y(51),0]),sph(9.4*k,m,[X(60),Y(88),0]))}
export function fob(){const g=G(box(1,1.22,.13,.1,mat(RED)),mesh(new T.PlaneGeometry(.84,.84),new T.MeshBasicMaterial({map:qrTex,toneMapped:false}),[0,-.1,.072]),tor(.11,.032,mat('#d9d9e6',{metalness:.9,roughness:.2}),[0,.62,0]));g.children[1].castShadow=false;return g}
export function keys(){const g=mat(GOLD,{metalness:.75,roughness:.25}),s=mat('#dfe1ee',{metalness:.85,roughness:.22});
 const key=(m)=>G(tor(.3,.095,m,[0,-.35,0]),box(.15,1.25,.11,.04,m,[0,-1.22,0]),box(.26,.13,.11,.03,m,[.16,-1.55,0]),box(.2,.13,.11,.03,m,[.13,-1.77,0]));
 const a=key(g),b=key(s);a.rotation.z=.42;b.rotation.z=-.34;b.position.z=-.17;const f=fob();f.name='fob';f.position.set(0,-1,.24);f.scale.setScalar(.95);const r=G(tor(.36,.045,s,[0,.05,0]),a,b,f);return r}
export function bag(){const m=mat('#3f7fd6'),d=mat('#2a5aa6');const f=fob();f.name='fob';f.scale.setScalar(.42);f.position.set(.62,-.2,.62);return G(box(1.6,1.9,.9,.3,m),box(1.2,.8,.3,.14,d,[0,-.42,.48]),box(1.3,.09,.1,.04,mat(GOLD),[0,.3,.45]),tor(.3,.07,d,[0,1,0]),f)}
const face=(y,z,o={})=>[sph(.055,mat('#251B4D'),[-.17,y,z]),sph(.055,mat('#251B4D'),[.17,y,z]),tor(.1,.02,mat('#8a3b2a'),[0,y-(o.sad?.2:.13),z+(o.sad?-.015:0)],[0,0,Math.PI+(o.sad?Math.PI:0)],Math.PI)];
export function peg(k='child',sad=false){const c={child:[GOLD,'#5b3524'],elder:['#3f8f7a','#f3f3f7'],dad:[IND,'#2b1a14'],mom:[RED,'#3a2118'],crowd:['#6a5fa8','#574c95']}[k];const crowd=k==='crowd',sk=crowd?mat('#8076bd'):mat(SKIN),h=k==='child'?.55:.95;
 const b=cap(.46,h*.55,mat(c[0]),[0,-.95+h*.3,0]);const y=h*.575-.11;const g=G(b,sph(.5,sk,[0,y,0]));
 if(crowd)g.add(sph(.515,mat(c[1]),[0,y+.06,-.05],[1,.96,1]));else{const hr=mesh(new T.SphereGeometry(.54,40,28,0,6.3,0,1.35),mat(c[1]),[0,y+.03,-.05],[-.5,0,0]);g.add(hr,...face(y-.02,.485,{sad}),cap(.13,.34,mat(c[0]),[-.52,-.65+h*.35,.08],[0,0,-.35]),cap(.13,.34,mat(c[0]),[.52,-.65+h*.35,.08],[0,0,.35]));
 if(k==='mom')g.add(sph(.24,mat(c[1]),[0,y+.55,-.12]));
 if(k==='elder'){const w=mat('#251B4D');g.add(tor(.13,.014,w,[-.17,y-.02,.52]),tor(.13,.014,w,[.17,y-.02,.52]),cap(.012,.07,w,[0,y-.02,.53],[0,0,1.57]),cyl(.035,.035,1.25,mat('#8a5a34'),[.85,-.75,.15]),tor(.13,.04,mat('#8a5a34'),[.72,-.12,.15],[0,0,0],Math.PI))}
 const f=fob();f.name='fob';f.scale.setScalar(.36);f.position.set(0,-.62+h*.3,.56);g.add(f)}return g}
export function dog(){const m=mat('#d99a58'),d=mat('#7a4a2a'),k=mat('#251B4D');const f=fob();f.name='fob';f.scale.setScalar(.36);f.position.set(0,-.5,.78);
 return G(cap(.48,.45,m,[0,-.75,-.05],[.25,0,0]),sph(.58,m,[0,.25,.15]),sph(.28,mat('#f6dcb9'),[0,.1,.62],[1.1,.8,.9]),sph(.095,k,[0,.22,.87]),sph(.06,k,[-.22,.38,.65]),sph(.06,k,[.22,.38,.65]),cap(.15,.36,d,[-.56,.26,.1],[0,0,-.28]),cap(.15,.36,d,[.56,.26,.1],[0,0,.28]),tor(.43,.075,mat(RED),[0,-.24,.1],[1.45,0,0]),sph(.2,m,[-.3,-1.2,.38],[1,.7,1.4]),sph(.2,m,[.3,-1.2,.38],[1,.7,1.4]),cap(.09,.4,m,[.42,-.85,-.5],[-.5,0,-.7]),f)}
export function car(c=RED){const m=mat(c,{clearcoat:1,clearcoatRoughness:.04,roughness:.3,metalness:.15}),gl=mat('#120f2c',{roughness:.05,clearcoat:1,metalness:.3}),tr=mat('#15121f',{roughness:.8,clearcoat:0}),w=mat('#dfe1ee',{metalness:.9,roughness:.2}),dk=mat('#1a1630');
 // side silhouettes with soft bevels: body with wheel arches, cabin, glass
 const ex=(sh,d,b,mt)=>{const e=new T.ExtrudeGeometry(sh,{depth:d,bevelEnabled:true,bevelSize:b,bevelThickness:b,bevelSegments:8,curveSegments:36});e.translate(0,0,-d/2);return mesh(e,mt)};
 const B=new T.Shape();B.moveTo(-1.5,-.5);B.lineTo(-1.3,-.5);B.absarc(-.92,-.58,.39,Math.PI*.93,.07*Math.PI,true);B.lineTo(.5,-.5);B.absarc(.92,-.58,.39,Math.PI*.93,.07*Math.PI,true);B.lineTo(1.5,-.5);B.quadraticCurveTo(1.62,-.45,1.6,-.22);B.quadraticCurveTo(1.56,-.02,1.3,.03);B.quadraticCurveTo(.95,.1,.72,.12);B.lineTo(-1.25,.14);B.quadraticCurveTo(-1.56,.12,-1.58,-.12);B.lineTo(-1.58,-.4);B.quadraticCurveTo(-1.58,-.5,-1.5,-.5);
 const C=new T.Shape();C.moveTo(-1.3,.1);C.quadraticCurveTo(-1.1,.62,-.72,.68);C.quadraticCurveTo(-.2,.76,.12,.64);C.quadraticCurveTo(.42,.5,.78,.1);C.closePath();
 const win=(pts)=>{const h=new T.Shape();h.moveTo(...pts[0]);pts.slice(1).forEach(p=>p.length>2?h.quadraticCurveTo(...p):h.lineTo(...p));h.closePath();return h};
 const W1=win([[-1.08,.18],[-.95,.5,-.68,.58],[-.4,.61],[-.4,.18]]),W2=win([[-.3,.18],[-.3,.62],[.02,.6,.12,.54],[.34,.42,.56,.18]]);
 const g=G(ex(B,1.24,.09,m),ex(C,1.0,.08,m),ex(W1,1.2,.012,gl),ex(W2,1.2,.012,gl));
 const wind=(x,y,a,h)=>box(h,.03,.98,.012,gl,[x,y,0],[0,0,a]);g.add(wind(.545,.44,-.77,.52),wind(-1.17,.44,1.0,.46));
 for(const z of[.42,-.42])g.add(box(.09,.15,.3,.04,mat('#fff3c4',{emissive:'#ffe48a',emissiveIntensity:1.1}),[1.63,-.13,z]),box(.07,.13,.28,.03,mat('#ff3040',{emissive:'#d01020',emissiveIntensity:.7}),[-1.645,-.06,z]));
 g.add(box(.06,.13,.62,.03,dk,[1.665,-.32,0]),box(.12,.1,1.2,.04,dk,[1.6,-.5,0]),box(.12,.1,1.2,.04,dk,[-1.58,-.48,0]));
 for(const z of[.725,-.725])g.add(box(.2,.045,.04,.015,w,[-.55,.02,z]),box(.2,.045,.04,.015,w,[.22,.02,z]),box(.12,.12,.14,.04,m,[.58,.2,z*1.06]));
 for(const x of[-.92,.92])for(const z of[-.62,.62]){const o=Math.sign(z);g.add(cyl(.33,.33,.24,tr,[x,-.58,z],[Math.PI/2,0,0]),cyl(.215,.215,.25,w,[x,-.58,z],[Math.PI/2,0,0]),cyl(.16,.16,.262,dk,[x,-.58,z],[Math.PI/2,0,0]));for(let i=0;i<5;i++)g.add(box(.05,.36,.02,.008,w,[x,-.58,z+o*.133],[0,0,i*Math.PI/5]));g.add(cyl(.05,.05,.29,w,[x,-.58,z],[Math.PI/2,0,0]))}
 const f=fob();f.name='fob';f.children[2].visible=false;f.scale.setScalar(.38);f.position.set(-.02,.36,.72);g.add(f);return g}
export function button(){const g=G(cyl(1.15,1.25,.4,mat('#e9e9f6'),[0,0,0],[Math.PI/2-.25,0,0]));const R=mat('#b0000f',{clearcoat:0,roughness:.85,envMapIntensity:.35});const b=G(cyl(.88,.94,.42,R,[0,.06,.26],[Math.PI/2-.25,0,0]));const c=document.createElement('canvas');c.width=1024;c.height=512;const x=c.getContext('2d');x.fillStyle='#fff';x.font='700 330px Vaz';x.textAlign='center';x.textBaseline='middle';x.fillText('SOS',512,270);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;b.add(mesh(new T.PlaneGeometry(1.5,.75),new T.MeshBasicMaterial({map:t,transparent:true,toneMapped:false}),[0,.115,.478],[-.25,0,0]));b.children[1].castShadow=false;b.name='cap';g.add(b);return g}
export function bubble(){const m=mat('#ffffff');return G(box(1.9,1.15,.34,.17,m),mesh(new T.ConeGeometry(.24,.5,4),m,[-.5,-.68,0],[0,0,Math.PI+.3]),...[-.45,0,.45].map(x=>sph(.13,mat(IND),[x,0,.16])))}

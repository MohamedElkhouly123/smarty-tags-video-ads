import * as T from 'three';import{RoomEnvironment}from'three/addons/environments/RoomEnvironment.js';import*as M from'./models.js';import{VIDEOS}from'./videos.js';
await document.fonts.load('700 40px Alx','ا');await document.fonts.load('600 40px Vaz','ا');await document.fonts.load('700 40px Vaz','ا');await document.fonts.load('400 40px Vaz','ا');
const id=new URLSearchParams(location.search).get('video'),$=s=>document.querySelector(s);
const scripts=await(await fetch('scripts.json')).json(),timing=await(await fetch('timing.json')).json();
const LEAD=.35,GAP=.42,PX=299;
function mk(cv){const r=new T.WebGLRenderer({canvas:cv,alpha:true,antialias:true,preserveDrawingBuffer:true});r.setSize(1080,1920,false);r.toneMapping=T.NeutralToneMapping;r.toneMappingExposure=1.05;r.shadowMap.enabled=true;r.shadowMap.type=T.PCFShadowMap;
 const s=new T.Scene();s.environment=new T.PMREMGenerator(r).fromScene(new RoomEnvironment(),.04).texture;s.environmentIntensity=.5;const c=new T.PerspectiveCamera(30,1080/1920,.1,60);c.position.z=12;
 const d=new T.DirectionalLight('#fff',2.0);d.position.set(3.5,7,6);d.castShadow=true;d.shadow.mapSize.set(1024,1024);d.shadow.radius=7;Object.assign(d.shadow.camera,{left:-5,right:5,top:5,bottom:-5});s.add(d);const k=new T.DirectionalLight('#8f86ff',1.6);k.position.set(-5,2,-3);s.add(k);return{r,s,c}}
const A=mk($('#c3')),B=mk($('#cm'));
const floor=new T.Mesh(new T.PlaneGeometry(30,30),new T.ShadowMaterial({opacity:.32}));floor.rotation.x=-Math.PI/2;floor.position.y=-1.5;floor.receiveShadow=true;A.s.add(floor);
// scan rings spreading on the floor: the tag "calling" its owner
const rings=[0,1,2].map(()=>{const m=new T.Mesh(new T.RingGeometry(.97,1,96),new T.MeshBasicMaterial({color:'#9d93ff',transparent:true,depthWrite:false}));m.rotation.x=-Math.PI/2;m.position.y=-1.49;A.s.add(m);return m});
const pin=M.pin();const pg=new T.Group();pg.add(pin);B.s.add(pg);
const P={x:0,y:5,s:.42,rz:0,ry:0,bob:1};
const tl=gsap.timeline({paused:true});const SFX=[];let flipT=1e9;const sfx=(t,type)=>SFX.push({t:+t.toFixed(3),type});
const upd=[];
const X={T,M,tl,sfx,A,
 px:(x,y)=>({x:(x-540)/PX,y:(960-y)/PX}),
 fly(t,o,d=.6){const q={...o};if(q.px){Object.assign(q,X.px(...q.px));delete q.px}const{x,y,...r}=q;if(x!=null)tl.to(P,{x,duration:d,ease:'power2.inOut'},t);if(y!=null)tl.to(P,{y,duration:d,ease:'back.inOut(1.3)'},t);if(Object.keys(r).length)tl.to(P,{...r,duration:d,ease:'power2.inOut'},t);tl.to(P,{ry:'+='+2*Math.PI,duration:d*1.15,ease:'power2.inOut'},t);sfx(t+.05,'whoosh')},
 add(t,g,o={},out,parent=A.s){const h=new T.Group();h.add(g);parent.add(h);if(o.ground){const b=new T.Box3().setFromObject(g);o.y=-1.5-b.min.y*(o.s||1)}const{x=0,y=0,z=0,s=1,rx=0,ry=0,rz=0,sway=.12}=o;h.position.set(x,y,z);h.rotation.set(rx,ry,rz);h.scale.setScalar(.0001);h.visible=false;tl.set(h,{visible:true},t);tl.to(h.scale,{x:s,y:s,z:s,duration:.6,ease:'back.out(1.7)'},t);
  if(out){tl.to(h.scale,{x:.0001,y:.0001,z:.0001,duration:.28,ease:'back.in(1.6)'},out-.28);tl.set(h,{visible:false},out)}upd.push(t=>{g.rotation.y=Math.sin(t*1.5+x*2)*sway});return h},
 flip(t){flipT=t;const o={r:0};const c={x:540,y:960};tl.to(o,{r:2300,duration:.85,ease:'power2.in',onUpdate(){}},t);upd.push(tt=>{if(tt<t){c.x=540+P.x*PX;c.y=960-P.y*PX}$('#day').style.clipPath=`circle(${o.r}px at ${540+P.x*PX}px ${960-P.y*PX}px)`});sfx(t,'flip')},
 phone(t,out,html,o={}){const d=document.createElement('div');d.className='ph';d.innerHTML=`<div class="sc ${o.dark?'dark':''}">${html}</div>`;$('#phones').append(d);const x=o.x||0;gsap.set(d,{autoAlpha:0,x});tl.fromTo(d,{autoAlpha:0,y:700,rotationY:38,rotationX:14,scale:.8},{autoAlpha:1,y:0,rotationY:-9,rotationX:3,scale:1,duration:.7,ease:'back.out(1.15)'},t);tl.to(d,{rotationY:8,duration:Math.max(.4,out-t-1),ease:'sine.inOut'},t+.7);if(!o.keep)tl.to(d,{autoAlpha:0,y:-160,rotationY:-40,scale:.75,duration:.3,ease:'power2.in'},out-.3);sfx(t,'swoop');return{el:d,q:s=>d.querySelector(s),qa:s=>[...d.querySelectorAll(s)]}},
 // the pin flies to a button on the phone and presses it. y: button centre inside the 1920 px frame
 press(t,el,dx=0){let L=0,Y=0;for(let n=el;n&&n.id!=='phones';n=n.offsetParent){L+=n.offsetLeft;Y+=n.offsetTop}const px=[L,Y+el.offsetHeight/2];X.fly(t-.55,{px:[px[0]-28+dx,px[1]+6],s:.3},.5);tl.to(P,{y:X.px(0,px[1]+15).y,duration:.1,yoyo:true,repeat:1},t);tl.to(el,{scale:.92,duration:.09,yoyo:true,repeat:1},t);tl.fromTo(el,{boxShadow:'0 0 0 0 rgba(208,24,36,.65)'},{boxShadow:'0 0 0 34px rgba(208,24,36,0)',duration:.6},t+.05);sfx(t+.05,'tap')},
 pop(t,el,o={}){tl.fromTo(el,{autoAlpha:0,y:46,scale:.86},{autoAlpha:1,y:0,scale:1,duration:.42,ease:'back.out(1.9)',...o},t);sfx(t,'pop')},
 tag(t,h){const f=h.getObjectByName('fob');if(!f)return;const s=f.scale.x;f.scale.setScalar(.0001);tl.to(f.scale,{x:s,y:s,z:s,duration:.5,ease:'back.out(3)'},t);sfx(t,'ding')},
 confetti(t,y=-.2){const g=new T.Group();A.s.add(g);const c=['#d01824','#4a3aa0','#f2b632','#3f8f7a','#9d93ff'];let sd=7;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647;const ps=[...Array(70)].map((_,i)=>{const m=new T.Mesh(new T.BoxGeometry(.1,.15,.02),new T.MeshStandardMaterial({color:c[i%5]}));g.add(m);const a=rnd()*6.28,v=2+rnd()*3;return{m,vx:Math.cos(a)*v*.6,vy:3+rnd()*3.2,vz:Math.sin(a)*v*.3,r:rnd()*9}});upd.push(tt=>{const k=tt-t;g.visible=k>0&&k<2.4;if(g.visible)ps.forEach(p=>{p.m.position.set(p.vx*k,y+p.vy*k-3.4*k*k,p.vz*k+.4);p.m.rotation.set(p.r+k*6,p.r*2+k*4,0);p.m.scale.setScalar(Math.max(.001,1-Math.max(0,k-1.5)/.9))})});sfx(t,'win')}
};
const words=(box,cls,text,day)=>{const d=document.createElement('div');d.className=cls+(day?' day':'');text.split(' ').forEach((w,i)=>{if(i)d.append(' ');const s=document.createElement('span');s.textContent=w;d.append(s)});$(box).append(d);gsap.set(d,{autoAlpha:0});return d};
let t=.1;const V=VIDEOS[id],L=scripts[id],VO=[];
L.forEach((ln,i)=>{const tm=timing[`${id}_${i}`],last=i===L.length-1,sc=V[i];const dur=tm.dur,out=t+LEAD+dur+GAP+(sc.hold||0),v0=t+LEAD;VO.push({t:v0,file:`${id}_${i}`});
 const n=ln.say.split(' ').length;const at=(k,m)=>v0+(tm.words.length===m?tm.words[k][0]:dur*.94*k/m);
 if(!last){const h=words('#heads','h',sc.head,sc.day),hs=[...h.children];tl.set(h,{autoAlpha:1},t);hs.forEach((s,k)=>tl.fromTo(s,{autoAlpha:0,yPercent:55,scale:.7,rotation:k%2?5:-5},{autoAlpha:1,yPercent:0,scale:1,rotation:0,duration:.42,ease:'back.out(2.2)'},v0-.12+dur*.8*k/hs.length));tl.to(h,{autoAlpha:0,yPercent:-22,scale:.94,duration:.24,ease:'power2.in'},out-.24);
  const c=words('#caps','cap',(ln.cap||ln.say),sc.day),cs=[...c.children];tl.to(c,{autoAlpha:1,duration:.15},v0-.1);cs.forEach((s,k)=>{tl.fromTo(s,{opacity:.38},{opacity:1,duration:.12},at(k,cs.length))});tl.to(c,{autoAlpha:0,duration:.15},out-.18)}
 const e={t,v0,out,dur,w:f=>v0+dur*f};sc.go(X,e);
 if(last){const c=$('#cta');c.innerHTML=`<img class="wm" src="assets/splash_wordmark.svg"><div class="ln1">${sc.line}</div><div class="pill">${sc.pill}</div><div class="url">new-smarty-tags.com</div>`;tl.set(c,{opacity:1},t);X.fly(t,{x:0,y:1.13,s:1.0},.75);
  tl.fromTo('#cta .wm',{autoAlpha:0,y:60,scale:.8},{autoAlpha:1,y:0,scale:1,duration:.6,ease:'back.out(1.6)'},t+.45);tl.fromTo('#cta .ln1',{autoAlpha:0,y:50},{autoAlpha:1,y:0,duration:.5,ease:'back.out(1.6)'},t+.95);tl.fromTo('#cta .pill',{autoAlpha:0,scale:.5},{autoAlpha:1,scale:1,duration:.55,ease:'back.out(2.2)'},t+1.35);tl.fromTo('#cta .url',{autoAlpha:0},{autoAlpha:1,duration:.4},t+1.7);tl.to('#cta .pill',{scale:1.06,duration:.35,yoyo:true,repeat:3,ease:'sine.inOut'},t+2.1);sfx(t+.5,'ding');sfx(t+1.35,'pop')}
 t=out+(last?1.3:0)});
window.DUR=t;window.META={dur:t,vo:VO,sfx:SFX,flip:flipT};tl.to({},{duration:.01},t);
window.PIN=P;window.TL=tl;window.seek=s=>{tl.time(s,false);upd.forEach(f=>f(s));
 pg.position.set(P.x,P.y+Math.sin(s*2.6)*.045*P.bob,1.2);const k=P.s*(12-1.2)/12;pg.position.x*=.9;pg.position.y*=.9;pg.scale.setScalar(k);pg.rotation.set(0,P.ry+Math.sin(s*1.7)*.28,P.rz+Math.sin(s*2.1)*.06);
 A.c.position.set(Math.sin(s*.5)*.55,1.15+Math.sin(s*.4)*.12,12);A.c.lookAt(0,0,0);const day=s>flipT+.4;floor.material.opacity=day?.2:.42;
 rings.forEach((r,i)=>{const f=((s*.33+i/3)%1);r.scale.setScalar(.6+f*3.6);r.material.opacity=(1-f)*(day?.45:.6);r.material.color.set(day?'#d01824':'#a79eff')});
 A.r.render(A.s,A.c);B.r.render(B.s,B.c)};
await Promise.all([...document.images].map(i=>i.decode().catch(()=>0)));
seek(0);window.READY=true;
if(new URLSearchParams(location.search).has('play')){const s0=performance.now();(function f(){seek(((performance.now()-s0)/1000)%DUR);requestAnimationFrame(f)})()}

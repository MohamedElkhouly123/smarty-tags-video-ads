// node render.mjs <video|all> [sheet]   sheet = contact sheet stills instead of the full film
import puppeteer from 'puppeteer-core';import http from'http';import fs from'fs';import path from'path';import{spawn}from'child_process';
const H=import.meta.dirname,FF='D:/Program Files/rawiko-local-ai/ffmpeg/ffmpeg-9.1-essentials_build/bin/ffmpeg.exe';
const mt={'.html':'text/html','.js':'text/javascript','.css':'text/css','.json':'application/json','.svg':'image/svg+xml','.ttf':'font/ttf'};
const srv=http.createServer((q,r)=>{const f=path.join(H,decodeURIComponent(q.url.split('?')[0]));if(!f.startsWith(H)||!fs.existsSync(f)||fs.statSync(f).isDirectory())return r.writeHead(404).end();r.writeHead(200,{'content-type':mt[path.extname(f)]||'application/octet-stream'});fs.createReadStream(f).pipe(r)});
await new Promise(r=>srv.listen(0,'127.0.0.1',r));const port=srv.address().port;
const[,,which,mode,a0,a1]=process.argv;const ids=which==='all'?Object.keys(JSON.parse(fs.readFileSync(H+'/scripts.json','utf8'))):which.split(',');
const b=await puppeteer.launch({executablePath:'C:/Program Files (x86)/Google/Chrome/Application/chrome.exe',headless:true,args:['--use-angle=d3d11','--enable-gpu','--ignore-gpu-blocklist','--hide-scrollbars','--force-color-profile=srgb',...(process.env.NV?['--force_high_performance_gpu']:[])]});
fs.mkdirSync(H+'/out',{recursive:true});
const open=async id=>{const p=await b.newPage();p.on('pageerror',e=>console.log(id,'ERR',e.message));p.on('console',m=>m.type()==='error'&&console.log(id,m.text().slice(0,300)));await p.setViewport({width:1080,height:1920});await p.goto(`http://127.0.0.1:${port}/index.html?video=${id}`);await p.waitForFunction('window.READY',{polling:100,timeout:40000});return p};
const shot=(p,q=93)=>p.screenshot({type:'jpeg',quality:q,optimizeForSpeed:true});
for(const id of ids){const p=await open(id);const m=await p.evaluate(()=>META);const bad=await p.evaluate(()=>{const o=[];for(let i=0;i<DUR*30;i++){TL.time(i/30,false);if(!(Math.abs(PIN.x)<1.6&&Math.abs(PIN.y)<1.9&&PIN.s>.1))o.push(+(i/30).toFixed(2))}TL.time(0,false);return o});console.log(id,'pin not visible at',bad.length?bad[0]+'-'+bad.at(-1)+' ('+bad.length+' frames)':'never');if(mode==='check'){await p.close();continue}fs.writeFileSync(`${H}/out/${id}.meta.json`,JSON.stringify(m));
 if(mode==='sheet'){const ts=[];m.vo.forEach((v,i)=>{const n=i+1<m.vo.length?m.vo[i+1].t-.35:m.dur;ts.push(v.t+(n-v.t)*.42,n-.42)});fs.mkdirSync(`${H}/out/s_${id}`,{recursive:true});for(let i=0;i<ts.length;i++){await p.evaluate((a,b)=>{for(let t=a;t<b;t+=1/30)TL.time(t,false);seek(b)},i?ts[i-1]:0,ts[i]);fs.writeFileSync(`${H}/out/s_${id}/${String(i).padStart(2,'0')}.jpg`,await shot(p,85))}
  await new Promise(r=>spawn(FF,['-v','error','-y','-i',`${H}/out/s_${id}/%02d.jpg`,'-vf',`scale=324:-1,tile=7x2:padding=6`,'-frames:v','1',`${H}/out/sheet_${id}.jpg`],{stdio:'inherit'}).on('close',r))}
 else{const N=Math.round(m.dur*30),from=+(a0||0),to=Math.min(N,+(a1||N));const ff=spawn(FF,['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r','30','-i','-','-c:v','libx264','-preset','fast','-crf','17','-pix_fmt','yuv420p',`${H}/out/${id}.${from}.mp4`],{stdio:['pipe','inherit','inherit']});const t0=Date.now();await p.evaluate(b=>{for(let i=0;i<b;i++)TL.time(i/30,false)},from);
  for(let i=from;i<to;i++){await p.evaluate(t=>seek(t),i/30);if(!ff.stdin.write(await shot(p)))await new Promise(r=>ff.stdin.once('drain',r))}
  ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log(id,to-from,'frames',((Date.now()-t0)/1000).toFixed(0)+'s')}
 console.log(id,m.dur.toFixed(1)+'s','flip',m.flip.toFixed(1));await p.close()}
await b.close();srv.close();process.exit(0);

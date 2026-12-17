// node render.mjs v1 out.mp4 [--stills 1,6,15]
import {createRequire} from 'module';const {chromium}=createRequire('/opt/node22/lib/node_modules/')('playwright');import fs from 'fs';import path from 'path';import {spawn} from 'child_process';import {fileURLToPath} from 'url';
const here=path.dirname(fileURLToPath(import.meta.url));
const [,,vid,out,flag,arg]=process.argv;const FPS=30;
const tl=JSON.parse(fs.readFileSync(path.join(here,vid,'timeline.json'),'utf8'));
const browser=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
const page=await browser.newPage({viewport:{width:1080,height:1920}});
await page.goto('file://'+path.join(here,'scene.html'));await page.evaluate(()=>document.fonts.ready);
await page.evaluate(([v,t])=>window.setup(v,t),[vid,tl]);
if(flag==='--stills'){for(const s of arg.split(',').map(Number)){await page.evaluate(t=>window.draw(t),s);await page.waitForTimeout(50);await page.screenshot({path:`${out}-${s}.png`});}await browser.close();process.exit(0)}
const n=Math.round(tl.total*FPS);
const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-framerate',String(FPS),'-i','-','-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p',out],{stdio:['pipe','inherit','inherit']});
const done=new Promise(r=>ff.on('close',r));
for(let f=0;f<n;f++){await page.evaluate(t=>window.draw(t),f/FPS);const b=await page.screenshot({type:'jpeg',quality:90});if(!ff.stdin.write(b))await new Promise(r=>ff.stdin.once('drain',r));if(f%150===0)console.log(vid,f,'/',n)}
ff.stdin.end();await done;await browser.close();console.log('done',out);

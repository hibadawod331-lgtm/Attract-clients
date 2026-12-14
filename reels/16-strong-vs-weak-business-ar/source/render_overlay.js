// node render_overlay.js out_dir f0 f1  -> out_dir/NNNNN.png (dedup by key; map.json lists frame->file)
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const [,,out,f0,f1]=process.argv;const FPS=30;fs.mkdirSync(out,{recursive:true});
 const tl=JSON.parse(fs.readFileSync('timeline.json','utf8'));
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
 await p.goto('file://'+path.resolve('overlay.html'));await p.evaluate(()=>document.fonts.ready);
 await p.evaluate(tl=>setup(tl),tl);
 let last=null,lastFile=null;const map={};
 for(let f=+f0;f<+f1;f++){const key=await p.evaluate(t=>render(t),f/FPS);
  if(key!==last){lastFile=path.join(out,String(f).padStart(5,'0')+'.png');await p.screenshot({path:lastFile,omitBackground:true});last=key;}
  map[f]=lastFile;}
 fs.writeFileSync(path.join(out,`map_${f0}.json`),JSON.stringify(map));await b.close();})();

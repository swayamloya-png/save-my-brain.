const { chromium } = require('playwright'); const fs=require('fs'); const path=require('path');
(async()=>{ const D=process.argv[2]; const only=process.argv[3];
 const b=await chromium.launch(); const p=await b.newPage({viewport:{width:2000,height:2000},deviceScaleFactor:1});
 for (const f of fs.readdirSync(D+'/html').filter(f=>f.endsWith('.html')).sort()){ if(only && !f.includes(only)) continue;
  await p.goto('file://'+D+'/html/'+f,{waitUntil:'networkidle'}); await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(300);
  const ov=await p.evaluate(()=>[...document.querySelectorAll('p,div')].filter(e=>e.scrollHeight>e.clientHeight+4&&getComputedStyle(e).overflow!=='visible').length);
  await p.screenshot({path:D+'/out/'+f.replace('.html','.png')}); console.log('rendered',f, ov?'OVERFLOW '+ov:''); }
 await b.close(); })();

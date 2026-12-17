import {chromium} from 'playwright';
const browser=await chromium.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:true});
const page=await browser.newPage({viewport:{width:375,height:812}});
page.on('response',r=>{if(r.status()>=400)console.log('HTTP',r.status(),r.url());});
page.on('console',m=>{if(m.type()==='error')console.log('CONSOLE',m.text());});
for(const file of ['module_03.html','module_10.html','module_12.html']){
 await page.goto(`http://127.0.0.1:7100/${file}`,{waitUntil:'networkidle'});
 const out=await page.evaluate(()=>[...document.querySelectorAll('body *')].map(el=>{const r=el.getBoundingClientRect();return {tag:el.tagName,cls:el.className?.baseVal??el.className,id:el.id,right:r.right,width:r.width,scroll:el.scrollWidth,text:(el.textContent||'').trim().slice(0,80)}}).filter(x=>x.right>innerWidth+1||x.width>innerWidth+1).sort((a,b)=>b.right-a.right).slice(0,15));
 console.log('\n'+file,JSON.stringify(out,null,2));
}
await browser.close();

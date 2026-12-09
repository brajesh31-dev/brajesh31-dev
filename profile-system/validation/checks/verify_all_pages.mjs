/** Complementary acceptance suite: all 40 pages for local image/link checks; targeted functional checks in four profiles.
 * Each page is isolated; one failure never suppresses later results.
 * Tests the locked production build locally; external providers are intentionally blocked.
 */
import assert from "node:assert/strict";
import {createServer} from "node:http";
import {readFile,stat,mkdir,writeFile} from "node:fs/promises";
import {createRequire} from "node:module";
import {resolve,extname,sep} from "node:path";
import {fileURLToPath} from "node:url";
const root=fileURLToPath(new URL("../../../",import.meta.url)),dist=resolve(root,"world/dist");
const output=resolve(process.env.RUNNER_TEMP||root,"profile-browser-evidence","acceptance");
await mkdir(output,{recursive:true});
const {chromium}=createRequire(import.meta.url)(resolve(process.env.PROFILE_BROWSER_MODULES,"playwright"));
const prefix="/brajesh31-dev/";
const types={".html":"text/html; charset=utf-8",".js":"application/javascript",".css":"text/css",".json":"application/json",".svg":"image/svg+xml",".png":"image/png",".jpg":"image/jpeg",".jpeg":"image/jpeg",".gif":"image/gif",".webp":"image/webp",".xml":"application/xml",".woff2":"font/woff2"};
const server=createServer(async(req,res)=>{
 try{
  const path=decodeURIComponent(new URL(req.url,"http://localhost").pathname);
  if(!path.startsWith(prefix)){res.writeHead(404);res.end();return}
  let file=resolve(dist,path.slice(prefix.length));
  if(file!==dist&&!file.startsWith(dist+sep)){res.writeHead(403);res.end();return}
  if((await stat(file)).isDirectory())file=resolve(file,"index.html");
  res.writeHead(200,{"content-type":types[extname(file)]||"application/octet-stream"});
  res.end(await readFile(file));
 }catch{
  res.writeHead(404,{"content-type":"text/html; charset=utf-8"});
  res.end(await readFile(resolve(dist,"404.html")).catch(()=>Buffer.from("Not found")));
 }
});
await new Promise(r=>server.listen(0,"127.0.0.1",r));
const origin="http://127.0.0.1:"+server.address().port,base=origin+prefix;
const configs=[["desktop-dark",1440,900,"dark","no-preference"],["desktop-light",1440,900,"light","no-preference"],["mobile-dark-reduced",390,844,"dark","reduce"],["mobile-light-reduced",390,844,"light","reduce"]];
const nav=["home","world","journey","projects","analytics","control","rpg","museum","contributions","knowledge"];
const targetedPages=new Set([10,20,22,24,26,28,30,32,34,36,38,40]);
const expected=40+3*targetedPages.size;
const report={revision:process.env.GITHUB_SHA||"local",scope:"All 40 canonical routes in desktop dark for local images/links, 12 targeted functional regressions in four configurations. The separate route audit covers all 160 page/profile combinations. Not a live-host or exhaustive accessibility assessment.",pages:[],extra:[],errors:[],links:[]};
const localLinks=new Set();
let browser;
const text=async(p,s)=>await p.locator(s).innerText();
const waitText=async(p,s,needle)=>await p.locator(s).filter({hasText:needle}).waitFor({state:"visible",timeout:7000});
const changed=async(p,s,action)=>{const before=await text(p,s);await action();await p.waitForFunction(({s,before})=>document.querySelector(s)?.textContent?.trim()!==before.trim(),{s,before},{timeout:7000});};
async function functional(p,n){
 switch(n){
 case 10:{
  await p.locator(".kj-books button").first().click();
  await p.locator(".kj-dialog[open]").waitFor();
  await p.getByRole("button",{name:"Close volume"}).click();
  await p.locator(".kj-dialog").waitFor({state:"hidden"});
  await p.goto(base+"#kj-volume-4",{waitUntil:"domcontentloaded"});
  await p.locator(".kj-dialog[open]").waitFor({timeout:10000});
  assert.match(await text(p,".kj-dialog h3"),/inorganic chemical reaction/i);
  await p.getByRole("button",{name:"Close volume"}).click();
  await p.locator(".kj-dialog").waitFor({state:"hidden"});
  await p.goto(base+"#knowledge",{waitUntil:"domcontentloaded"});
  await p.goto(base+"#kj-volume-4",{waitUntil:"domcontentloaded"});
  await p.locator(".kj-dialog[open]").waitFor({timeout:10000});
  assert.match(await text(p,".kj-dialog h3"),/inorganic chemical reaction/i);
  break;
 }
 case 20:
  await p.getByRole("button",{name:/Short break/}).click();
  assert.equal((await p.getByRole("timer",{name:"Time remaining"}).innerText()).trim(),"05:00");
  await p.getByRole("button",{name:"Start session"}).click();
  await p.getByRole("button",{name:"Pause",exact:true}).click();
  await p.getByRole("button",{name:/Reset/}).first().click();
  assert.equal((await p.getByRole("timer",{name:"Time remaining"}).innerText()).trim(),"05:00");
  await changed(p,".dl-note blockquote",()=>p.getByRole("button",{name:/Next note/}).click());
  break;
 case 22:
  await p.locator("#ct-name").fill("Browser fixture");
  await p.locator("#ct-email").fill("fixture@example.invalid");
  await p.locator("#ct-topic").selectOption({label:"General inquiry"});
  await p.locator("#ct-subject").fill("Local verification");
  await p.locator("#ct-message").fill("Synthetic test message; not sent.");
  await p.getByRole("button",{name:/Prepare message/}).click();
  assert.match(await p.locator("#ct-output").inputValue(),/Synthetic test message/);
  await p.locator('#ct-form button[type="reset"]').click();
  assert.equal(await p.locator("#ct-output").count(),0);
  break;
 case 24:
  await p.locator("[data-case-feature]").nth(1).click();
  assert.equal(await p.locator("[data-case-feature]").nth(1).getAttribute("aria-pressed"),"true");
  await p.locator("[data-case-node]").nth(1).click();
  assert.equal(await p.locator("[data-case-node]").nth(1).getAttribute("aria-pressed"),"true");
  break;
 case 26:
  await p.locator("#ob-scenario").selectOption({index:1});
  await p.locator("#ob-run").click();
  assert(await p.locator("#ob-waterfall button").count()>0);
  await p.locator("#ob-waterfall button").last().click();
  assert((await text(p,"#ob-span-detail")).trim().length>0);
  break;
 case 28:
  await p.locator("[data-ax-device]").last().click();
  assert.equal(await p.locator("#ax-browser").getAttribute("data-device"),await p.locator("[data-ax-device]").last().getAttribute("data-ax-device"));
  await changed(p,"#ax-slide-num",()=>p.locator("#ax-next").click());
  break;
 case 30:
  await p.locator("#ar-camera").click();
  assert.equal(await p.locator("#ar-camera").getAttribute("aria-pressed"),"true");
  await p.locator("#ar-capture").click();
  assert.match(await text(p,"#ar-capture-status"),/simulated/i);
  await p.locator("#ar-upload").click();
  await waitText(p,"#ar-upload-status","Simulation complete");
  break;
 case 32:
  await p.locator("#sed-sample").selectOption({index:1});
  await p.locator("#sed-run").click();
  assert((await text(p,"#sed-label")).trim().length>0);
  await p.locator("#sed-length-slider").evaluate(input=>{input.value="64";input.dispatchEvent(new Event("input",{bubbles:true}))});
  await p.waitForFunction(()=>document.querySelector("#sed-input-length")?.textContent?.includes("64"));
  break;
 case 34:
  await p.locator("#cl-history input").fill("zz_no_matching_fixture");
  await waitText(p,"#cl-history","No matching records");
  await p.locator("#cl-history input").fill("");
  assert(await p.locator(".cl-entry").count()>0);
  await p.locator(".cl-entry summary").first().click();
  assert.equal(await p.locator(".cl-entry details[open]").count(),1);
  break;
 case 36:
  await p.getByRole("button",{name:"High contrast",exact:true}).click();
  assert.equal(await p.locator(".ac-sample-contrast").count(),1);
  await p.getByRole("button",{name:"Start keyboard exercise"}).click();
  assert.equal(await p.locator(".ac-key-lab a").evaluate(a=>document.activeElement===a),true);
  await p.locator('#ac-contrast input[type=color]').first().fill("#ffffff");
  await p.locator('#ac-contrast input[type=color]').last().fill("#000000");
  await waitText(p,".ac-ratio","21.00:1");
  break;
 case 38:
  await p.locator("#lc-attribution input").fill("Fixture <test>");
  await p.getByRole("button",{name:"HTML",exact:true}).click();
  const credit=await p.getByRole("textbox",{name:"Generated source credit"}).inputValue();
  assert.match(credit,/Fixture &lt;test&gt;/);
  await p.locator("#lc-checklist input[type=checkbox]").first().check();
  assert.equal(await p.locator("#lc-checklist progress").getAttribute("value"),"1");
  break;
 case 40:
  await p.locator("#nf-query").fill("accessibility");
  assert(await p.locator("#nf-results a:not([hidden])").count()>0);
  await p.locator("#nf-path").fill("/flagship-projects/ar-core-studo/");
  await p.locator("#nf-inspect").click();
  await waitText(p,"#nf-match-title","AR Core Studio");
  assert.match(await p.locator("#nf-match-link").getAttribute("href"),/ar-core-studio/);
  break;
 default:return false;
 }
 return true;
}
try{
 browser=await chromium.launch({headless:true});
 const discover=await browser.newPage();
 await discover.route("**/*",r=>r.request().url().startsWith(origin+"/")?r.continue():r.abort());
 await discover.goto(base+"sitemap/",{waitUntil:"domcontentloaded"});
 const entries=await discover.locator("[data-sm-number]").evaluateAll(rows=>rows.map(row=>({number:Number(row.dataset.smNumber),title:row.dataset.smTitle,href:row.querySelector(".sm-links a")?.href,anchor:new URL(document.querySelector("[data-sm-section=\""+row.dataset.smNumber+"\"] a")?.href||location.href).hash})));
 await discover.close();
 assert.deepEqual(entries.map(e=>e.number).sort((a,b)=>a-b),Array.from({length:40},(_,i)=>i+1),"Sitemap must enumerate all 40 numbered pages");
 assert(entries.every(e=>e.href),"Every canonical page must have a destination");
 for(const [name,width,height,theme,motion] of configs){
  const context=await browser.newContext({viewport:{width,height},colorScheme:theme,reducedMotion:motion});
  await context.route("**/*",r=>r.request().url().startsWith(origin+"/")?r.continue():r.abort());
  for(const e of entries.filter(e=>name==="desktop-dark"||targetedPages.has(e.number))){
   const p=await context.newPage();p.setDefaultTimeout(8500);
   const errors=[],failed=[];p.on("pageerror",err=>errors.push(String(err)));
   p.on("response",res=>{if(res.url().startsWith(origin+"/")&&res.status()>=400)failed.push({url:res.url(),status:res.status()})});
   const result={configuration:name,number:e.number,title:e.title,route:e.href,status:"failed",checks:{}};
   try{
    const url=new URL(e.href,base);
    assert.equal(url.origin,origin,"Canonical destination must stay within local build");
    const res=await p.goto(url.href,{waitUntil:"domcontentloaded",timeout:25000});
    assert.equal(res?.status(),200);
    await p.locator("main h1").first().waitFor({state:"visible"});
    const heading=await p.locator("main h1").first().innerText();assert(heading.trim().length>0);
    const navLinks=p.locator(".site-nav a,.static-nav a");
    assert.deepEqual(await navLinks.evaluateAll(as=>as.map(a=>new URL(a.href).hash)),nav.map(v=>"#"+v));
    if(e.number!==40)assert.equal(await p.locator(".nf-page").count(),0,"Canonical route unexpectedly reached 404");
    result.checks.route=true;result.checks.navigation=true;
    const appearance=p.locator(".app.electric-shell");
    if(await appearance.count()){
     // Use the shared semantic appearance control.
     const target=p.locator('.site-header button[aria-label*="theme" i]').first();
     if(await target.count()&&await target.isVisible()){
      const desired=theme==="light"?"aurora":"nebula";
      const current=await appearance.getAttribute("class");
      if(!current?.includes(desired))await target.click();
     }
     assert((await appearance.getAttribute("class")).includes(theme==="light"?"aurora":"nebula"),"Requested application theme");
    }else if(await p.locator("#case-theme").count()){
     await p.waitForFunction(()=>["dark","light"].includes(document.documentElement.dataset.caseTheme));
     assert.equal(await p.locator("html").getAttribute("data-case-theme"),theme,"Static page theme follows system");
    }
    if(e.anchor){await p.locator("[id]").evaluateAll((nodes,anchor)=>{if(!nodes.some(n=>n.id===anchor.slice(1)))throw Error("Canonical top section missing: "+anchor)},e.anchor);}
    result.checks.canonicalSection=true;
    const broken=await p.evaluate(async()=>{const imgs=[...document.querySelectorAll("main img")].filter(i=>{try{return new URL(i.currentSrc||i.src).origin===location.origin}catch{return false}});return (await Promise.all(imgs.map(async i=>{i.loading="eager";try{await Promise.race([i.decode(),new Promise((_,reject)=>setTimeout(()=>reject(Error("image decode timeout")),8000))]);return i.naturalWidth?null:i.src}catch{return i.src}}))).filter(Boolean)});
    assert.deepEqual(broken,[],"Local content images must decode");
    result.checks.localImages=true;
    const overflow=await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth+2);
    assert.equal(overflow,false,"Document horizontal overflow");
    result.checks.reflow=true;
    if(name==="desktop-dark"){
     const hrefs=await p.locator("a[href]").evaluateAll(as=>as.flatMap(a=>{try{const u=new URL(a.href);return u.origin===location.origin&&u.pathname.startsWith("/brajesh31-dev/")?[u.pathname]:[]}catch{return []}}));
     hrefs.forEach(h=>localLinks.add(h));
    }
    result.checks.targetedInteraction=await functional(p,e.number)?"passed":"covered separately or smoke only";
    assert.deepEqual(errors,[],"Uncaught JavaScript exceptions");
    assert.deepEqual(failed,[],"Local HTTP errors");
    result.checks.runtime=true;result.status="passed";
   }catch(err){result.error=String(err.stack||err);report.errors.push(name+" page "+e.number+": "+String(err));}
   finally{
    result.runtimeErrors=errors;result.httpErrors=failed;
    await p.screenshot({path:resolve(output,name+"-page-"+String(e.number).padStart(2,"0")+".png"),timeout:10000}).catch(()=>{});
    report.pages.push(result);console.log(name+" page "+e.number+" "+result.status+" "+e.title+(result.error?" — "+result.error.split("\n")[0]:""));
    await p.close();
   }
  }
  for(const [label,path,http] of [["unknown hash","#__acceptance_missing__",200],["missing static URL","__acceptance_missing__/nested/",404]]){
   const p=await context.newPage();p.setDefaultTimeout(8000);
   try{const res=await p.goto(base+path,{waitUntil:"domcontentloaded"});assert.equal(res?.status(),http);await p.locator(".nf-page").waitFor();await p.locator("#nf-query").fill("projects");assert(await p.locator("#nf-results a:not([hidden])").count()>0);assert.equal(await p.locator('meta[name="robots"][content*="noindex"]').count(),1);report.extra.push({name,label,status:"passed"})}
   catch(err){report.extra.push({name,label,status:"failed",error:String(err)});report.errors.push(name+" "+label+": "+String(err))}
   finally{await p.close()}
  }
  await context.close();
 }
 for(const path of localLinks){const res=await fetch(origin+path,{signal:AbortSignal.timeout(10000)});report.links.push({path,status:res.status});if(!res.ok)report.errors.push("Internal resource HTTP "+res.status+": "+path);await res.body?.cancel()}
 const xml=await(await fetch(base+"sitemap.xml")).text();assert(!xml.includes("404.html"),"Error document must not be indexed");
 const nojs=await browser.newContext({javaScriptEnabled:false});const p=await nojs.newPage();await p.goto(base+"__acceptance_nojs_missing__/");await p.getByRole("link",{name:/Return to homepage/}).waitFor();assert(await p.locator("#nf-results a").count()>=40-1);await nojs.close();
 report.extra.push({label:"No-JavaScript recovery and XML exclusion",status:"passed"});
}catch(err){report.errors.push(String(err.stack||err))}
finally{
 if(browser)await browser.close();
 await new Promise(r=>server.close(r));
 await writeFile(resolve(output,"report.json"),JSON.stringify(report,null,2)+"\n");
 console.log(JSON.stringify({revision:report.revision,expected,passed:report.pages.filter(p=>p.status==="passed").length,failed:report.pages.filter(p=>p.status==="failed").length,extra:report.extra,errors:report.errors},null,2));
}
if(report.pages.length!==expected||report.errors.length)process.exitCode=1;

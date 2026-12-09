/** Independent, exhaustive route and sitemap-anchor smoke audit.
 * Each route is checked even if another route fails. Local Chromium only.
 */
import { createRequire } from "node:module";
import { readFile, writeFile, mkdir, stat } from "node:fs/promises";
import { createServer } from "node:http";
import { resolve, extname, sep } from "node:path";
import { fileURLToPath } from "node:url";
import assert from "node:assert/strict";

const root=fileURLToPath(new URL("../../../",import.meta.url));
const dist=resolve(root,"world/dist");
const output=resolve(process.env.RUNNER_TEMP||root,"profile-browser-evidence");
await mkdir(output,{recursive:true});
const require=createRequire(import.meta.url);
const {chromium}=require(resolve(process.env.PROFILE_BROWSER_MODULES,"playwright"));
const prefix="/brajesh31-dev/";
const types={".html":"text/html; charset=utf-8",".js":"application/javascript",".css":"text/css",".svg":"image/svg+xml",".json":"application/json",".xml":"application/xml",".png":"image/png",".jpg":"image/jpeg",".jpeg":"image/jpeg",".gif":"image/gif",".webp":"image/webp",".woff2":"font/woff2"};
const server=createServer(async(req,res)=>{
 try{
  const path=decodeURIComponent(new URL(req.url,"http://localhost").pathname);
  if(!path.startsWith(prefix)){res.writeHead(404);res.end();return}
  let file=resolve(dist,path.slice(prefix.length));
  if(file!==dist&&!file.startsWith(dist+sep)){res.writeHead(403);res.end();return}
  if((await stat(file)).isDirectory())file=resolve(file,"index.html");
  const body=await readFile(file);res.writeHead(200,{"Content-Type":types[extname(file)]||"application/octet-stream"});res.end(body);
 }catch{res.writeHead(404);res.end()}
});
await new Promise(r=>server.listen(0,"127.0.0.1",r));
const base="http://127.0.0.1:"+server.address().port;
const selectors=[
 ".electric-home",".electric-world",".electric-journey",".electric-projects",".electric-intelligence",".electric-control",".electric-rpg",".electric-museum",".electric-contributions",".electric-knowledge",
 ".electric-about",".electric-engineering",".electric-expertise",".electric-open-source",".electric-repository",".electric-research",".electric-publications",".electric-hackathons",".electric-arcade",".dl-page",".electric-exploring",".ct-page",
 ".bharat-case","#ag-top",".glaucoma-case",".ob-page",".campaign-case",".ax-page",".ambassador-case",".ar-page",".ids-case",".sed-page",
 ".sitemap-page",".cl-page",".transparency-page",".ac-page",".privacy-page",".lc-page",".status-page",".nf-page"
];
const primary=["home","world","journey","projects","analytics","control","rpg","museum","contributions","knowledge"];
const profiles=[["desktop-dark",1440,900,"dark","no-preference"],["desktop-light",1440,900,"light","no-preference"],["mobile-dark-reduced",390,844,"dark","reduce"],["mobile-light-reduced",390,844,"light","reduce"]];
const report={revision:process.env.GITHUB_SHA||"local",scope:"All 40 generated sitemap destinations, declared section IDs, primary navigation, visible headings, local response errors and horizontal overflow. This is not exhaustive feature or external-provider testing.",routes:[],errors:[]};
let browser;
try{
 browser=await chromium.launch({headless:true});
 const discovery=await browser.newPage();
 await discovery.route("**/*",r=>r.request().url().startsWith(base+"/")?r.continue():r.abort());
 await discovery.goto(base+prefix+"sitemap/",{waitUntil:"domcontentloaded"});
 const entries=await discovery.locator("#sm-results [data-sm-number]").evaluateAll(rows=>rows.map(row=>{
  const a=row.querySelector("a[href]");
  const number=Number(row.dataset.smNumber);
  return {number,title:row.dataset.smTitle,href:a?new URL(a.href).pathname+new URL(a.href).hash:null,sections:[...document.querySelectorAll('[data-sm-section="'+number+'"] a[href]')].map(a=>new URL(a.href).hash.slice(1))};
 }));
 await discovery.close();
 assert.deepEqual(entries.map(e=>e.number),Array.from({length:40},(_,i)=>i+1));
 assert(entries.every(e=>e.href),"Every numbered destination must have a real link");
 assert.equal(new Set(entries.map(e=>e.href)).size,40,"No duplicate numbered destinations");
 for(const [name,width,height,colorScheme,reducedMotion] of profiles){
  const context=await browser.newContext({viewport:{width,height},colorScheme,reducedMotion});
  await context.route("**/*",r=>r.request().url().startsWith(base+"/")?r.continue():r.abort());
  for(const entry of entries){
   const page=await context.newPage();
   const result={profile:name,page:entry.number,title:entry.title,route:entry.href,status:"failed",sections:entry.sections.length,findings:[]};
   const errors=[],missingResponses=[];
   page.on("pageerror",e=>errors.push(e.message));
   page.on("response",r=>{if(r.url().startsWith(base+"/")&&r.status()>=400)missingResponses.push(new URL(r.url()).pathname+" ("+r.status()+")")});
   try{
    const response=await page.goto(base+entry.href,{waitUntil:"domcontentloaded",timeout:20000});
    assert.equal(response?.status(),200,"Registered route response");
    await page.locator(selectors[entry.number-1]).first().waitFor({state:"visible",timeout:12000});
    await page.locator("h1").first().waitFor({state:"visible",timeout:12000});
    const data=await page.evaluate(({sections})=>{
     const nav=document.querySelector('[data-site-header] nav[aria-label="Primary navigation"]');
     return {heading:document.querySelector("h1")?.textContent?.trim(),links:nav?[...nav.querySelectorAll("a[href]")].map(a=>new URL(a.href).hash.slice(1)):[],missing:sections.filter(id=>!document.getElementById(id)),overflow:document.documentElement.scrollWidth>innerWidth+2};
    },{sections:entry.sections});
    result.heading=data.heading;
    if(!data.heading)result.findings.push("Empty heading");
    if(JSON.stringify(data.links)!==JSON.stringify(primary))result.findings.push("Primary navigation mismatch");
    if(data.missing.length)result.findings.push("Missing sitemap section IDs: "+data.missing.join(", "));
    if(data.overflow)result.findings.push("Horizontal overflow");
    if(entry.number===40){
     const robots=await page.locator('meta[name="robots"]').getAttribute("content");
     if(!robots?.includes("noindex"))result.findings.push("404 must be noindex");
    }
   }catch(e){result.findings.push(String(e.message||e))}
   if(errors.length)result.findings.push("JavaScript errors: "+[...new Set(errors)].join("; "));
   if(missingResponses.length)result.findings.push("Local HTTP errors: "+[...new Set(missingResponses)].join("; "));
   result.status=result.findings.length?"failed":"passed";
   report.routes.push(result);
   for(const finding of result.findings)report.errors.push(name+" / page "+entry.number+": "+finding);
   await page.close();
  }
  await context.close();
 }
}catch(e){report.errors.push(e.stack||String(e))}
finally{
 if(browser)await browser.close();
 await new Promise(r=>server.close(r));
 await writeFile(resolve(output,"website-route-audit.json"),JSON.stringify(report,null,2)+"\n");
 console.log(JSON.stringify(report,null,2));
}
if(report.errors.length||report.routes.length!==160)process.exitCode=1;

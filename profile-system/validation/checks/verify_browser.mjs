/**
 * E24 Chromium smoke checks for the existing site and local README image markup.
 * This is a local preview, not a substitute for GitHub's own Markdown renderer.
 * Browser dependencies are installed in an isolated CI temp directory.
 */
import { createRequire } from "node:module";
import { readFile, mkdir, writeFile, stat } from "node:fs/promises";
import { createServer } from "node:http";
import { resolve, extname, sep } from "node:path";
import { fileURLToPath } from "node:url";
import assert from "node:assert/strict";

const root = fileURLToPath(new URL("../../../", import.meta.url));
const output = resolve(process.env.RUNNER_TEMP || root, "profile-browser-evidence");
await mkdir(output, { recursive: true });
const require = createRequire(import.meta.url);
const { chromium } = require(resolve(process.env.PROFILE_BROWSER_MODULES, "playwright"));
const readme = await readFile(resolve(root, "README.md"), "utf8");
const pictures = [...readme.matchAll(/<picture\b[\s\S]*?<\/picture>|<img\b[^>]*>/gi)]
  .map(x => x[0]).filter(x => /<img\b[^>]*\bsrc=["']\.\//i.test(x));
assert(pictures.length > 0, "No local README images discovered");
const preview = '<!doctype html><html><head><meta name="viewport" content="width=device-width,initial-scale=1">' +
  '<style>body{margin:0;padding:12px;background:Canvas;color:CanvasText;color-scheme:light dark}main{max-width:896px;margin:auto}img{max-width:100%;height:auto}picture{display:block;margin:8px auto}section{max-width:100%}</style></head><body><main>' +
  pictures.map(x => '<section>' + x + '</section>').join("") + '</main></body></html>';
const types = { ".html":"text/html; charset=utf-8", ".svg":"image/svg+xml", ".gif":"image/gif", ".png":"image/png",
  ".jpg":"image/jpeg", ".jpeg":"image/jpeg", ".webp":"image/webp", ".css":"text/css", ".js":"application/javascript",
  ".json":"application/json", ".ico":"image/x-icon" };
const server = createServer(async (req,res) => {
  try {
    const pathname = decodeURIComponent(new URL(req.url,"http://127.0.0.1").pathname);
    if(pathname === "/__readme_preview") {
      res.writeHead(200,{"content-type":"text/html; charset=utf-8"});res.end(preview);return;
    }
    const site = pathname.startsWith("/brajesh31-dev/");
    const base = resolve(root,site?"world/dist":".");
    const relative = site?pathname.slice("/brajesh31-dev/".length):pathname.slice(1);
    let file=resolve(base,relative);
    if(file!==base&&!file.startsWith(base+sep)) {res.writeHead(403);res.end();return;}
    if((await stat(file)).isDirectory()) file=resolve(file,"index.html");
    const body=await readFile(file);
    res.writeHead(200,{"content-type":types[extname(file)]||"application/octet-stream"});res.end(body);
  } catch {res.writeHead(404);res.end();}
});
await new Promise(r=>server.listen(0,"127.0.0.1",r));
const base = "http://127.0.0.1:"+server.address().port;
const report={revision:process.env.GITHUB_SHA||"local",scope:"Local build and isolated image preview; GitHub sanitization and full visual inspection are separate.",checks:[],errors:[],observations:[]};
let browser;
const views=["home","world","journey","projects","analytics","control","rpg","museum","contributions","knowledge"];
try {
  browser=await chromium.launch({headless:true});
  for(const [name,width,height,theme,motion] of [["desktop-dark",1440,900,"dark","no-preference"],["desktop-light",1440,900,"light","no-preference"],["mobile-dark-reduced",390,844,"dark","reduce"],["mobile-light-reduced",390,844,"light","reduce"]]) {
    const context=await browser.newContext({viewport:{width,height},colorScheme:theme,reducedMotion:motion});
    const page=await context.newPage();
    // The local test never contacts external image/CDN providers.
    await page.route("**/*",route=>route.request().url().startsWith(base+"/")?route.continue():route.abort());
    page.on("pageerror",error=>report.errors.push(name+": "+error.message));
    await page.goto(base+"/__readme_preview",{waitUntil:"domcontentloaded",timeout:30000});
    const images=await page.evaluate(async()=>{
      const all=[...document.images];
      await Promise.all(all.map(img=>Promise.race([img.decode().catch(()=>{}),new Promise(r=>setTimeout(r,15000))])));
      return {count:all.length,broken:all.filter(i=>!i.complete||i.naturalWidth===0).map(i=>i.currentSrc||i.src),
        overflow:all.filter(i=>i.getBoundingClientRect().right>innerWidth+1).map(i=>i.currentSrc||i.src),
        wrongTheme:all.filter(i=>{
          const p=i.closest("picture");
          if(!p)return false;
          const dark=matchMedia("(prefers-color-scheme: dark)").matches;
          const source=[...p.querySelectorAll("source")].find(s=>s.media.includes(dark?"dark":"light"));
          return source&&source.srcset&&!i.currentSrc.includes(new URL(source.srcset.split(/\s+/)[0],location.href).pathname);
        }).map(i=>i.currentSrc||i.src)};
    });
    report.checks.push({name,localReadmeImages:images});
    if(images.broken.length||images.overflow.length||images.wrongTheme.length)report.errors.push(name+": local README image rendering findings");
    await page.screenshot({path:resolve(output,name+"-readme.png")});
    await page.goto(base+"/brajesh31-dev/#home",{waitUntil:"domcontentloaded"});
    for(const view of views) {
      await page.evaluate(view=>location.hash=view,view);
      await page.waitForFunction(view=>location.hash==="#"+view,view);
      await page.locator("main h1").first().waitFor({state:"visible"});
      // Allow the hashchange event and React state update to settle.
      await page.waitForTimeout(120);
      const heading=await page.locator("main h1").first().innerText();
      const overflow=await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+2);
      report.checks.push({name,view,heading,horizontalOverflow:overflow});
      if(overflow)report.observations.push(name+"/"+view+": horizontal overflow");
    }
    await page.goto(base+"/brajesh31-dev/#home",{waitUntil:"domcontentloaded"});
    const app=page.locator(".app");
    await app.waitFor();
    await page.getByRole("button",{name:"Switch theme"}).click();
    assert((await app.getAttribute("class")).includes("aurora"),"Theme button did not switch");
    if(width<600){
      const menu=page.getByRole("button",{name:"Toggle navigation"});
      await menu.click();assert.equal(await menu.getAttribute("aria-expanded"),"true");
      await menu.click();assert.equal(await menu.getAttribute("aria-expanded"),"false");
    }
    await page.screenshot({path:resolve(output,name+"-website.png")});
    await context.close();
  }
} catch(error){report.errors.push(error.stack||String(error));}
finally{
  if(browser)await browser.close();
  await new Promise(r=>server.close(r));
  await writeFile(resolve(output,"report.json"),JSON.stringify(report,null,2)+"\n");
  console.log(JSON.stringify(report,null,2));
}
if(report.errors.length)process.exitCode=1;

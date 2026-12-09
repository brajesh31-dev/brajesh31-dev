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
const companion = readme.split("\n").find(line => line.includes('alt="Original Octocat Activity GIF"'));
assert(companion && companion.includes("activity-field-guide/dark/visual.svg") &&
       companion.includes("activity-field-guide/light/visual.svg"), "Missing paired Octocat row");
// Offline layout fixture preserves exact row markup and substitutes only the remote GIF.
// The hosted check below separately attempts the actual original image.
const squareFixture = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 520"><rect width="520" height="520" fill="#f6f8fa"/><text x="260" y="260" text-anchor="middle" font-size="24">Original GIF fixture</text></svg>';
const localPair = companion.replace(/(<img\b[^>]*\bsrc=")https:[^"]+(" alt="Original Octocat Activity GIF")/, "$1/__octocat_fixture.svg$2");
const pairPreview = '<!doctype html><html><head><meta name="viewport" content="width=device-width,initial-scale=1"><style>body{margin:0;padding:12px;background:Canvas;color:CanvasText;color-scheme:light dark}main{max-width:896px;margin:auto}img{max-width:100%;height:auto;vertical-align:middle}</style></head><body><main>'+localPair+'</main></body></html>';
const preview = '<!doctype html><html><head><meta name="viewport" content="width=device-width,initial-scale=1">' +
  '<style>body{margin:0;padding:12px;background:Canvas;color:CanvasText;color-scheme:light dark}main{max-width:896px;margin:auto}img{max-width:100%;height:auto}picture{display:block;margin:8px auto}section{max-width:100%}</style></head><body><main>' +
  pictures.map(x => '<section>' + x + '</section>').join("") + '</main></body></html>';
const types = { ".html":"text/html; charset=utf-8", ".svg":"image/svg+xml", ".gif":"image/gif", ".png":"image/png",
  ".jpg":"image/jpeg", ".jpeg":"image/jpeg", ".webp":"image/webp", ".css":"text/css", ".js":"application/javascript",
  ".json":"application/json", ".ico":"image/x-icon" };
const server = createServer(async (req,res) => {
  try {
    const pathname = decodeURIComponent(new URL(req.url,"http://127.0.0.1").pathname);
    if(pathname === "/__octocat_fixture.svg"){res.writeHead(200,{"content-type":"image/svg+xml"});res.end(squareFixture);return;}
    if(pathname === "/__octocat_pair"){res.writeHead(200,{"content-type":"text/html; charset=utf-8"});res.end(pairPreview);return;}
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
    await page.goto(base+"/__octocat_pair",{waitUntil:"load"});
    const paired = await page.evaluate(async()=>{
      const images=[...document.images];
      await Promise.all(images.map(img=>img.decode()));
      const [a,b]=images.map(img=>img.getBoundingClientRect());
      return {count:images.length,sideBySide:b.left>=a.right-1 && Math.abs(a.top-b.top)<3,
              widthDifference:Math.abs(a.width-b.width),heightDifference:Math.abs(a.height-b.height),
              overflow:document.documentElement.scrollWidth>innerWidth+1};
    });
    report.checks.push({name,octocatCompanion:paired});
    assert(paired.count===2&&paired.sideBySide&&!paired.overflow&&paired.widthDifference<3&&paired.heightDifference<3,
           "Unbalanced Octocat row: "+JSON.stringify(paired));
    await page.screenshot({path:resolve(output,name+"-octocat-pair.png")});
    await page.goto(base+"/brajesh31-dev/#home",{waitUntil:"domcontentloaded"});
    const shared=page.locator('[data-site-header="shared"]');
    await shared.waitFor();
    const nav=shared.getByRole("navigation",{name:"Primary navigation",includeHidden:true});
    const expected=views.map(view=>"#"+view);
    assert.deepEqual(await nav.locator("a").evaluateAll(links=>links.map(a=>a.getAttribute("href"))),expected,"All ten canonical routes in fixed order");
    await shared.evaluate(el=>el.setAttribute("data-persistence-test","original"));
    for(const view of views) {
      if(width<=900){
        const toggle=shared.getByRole("button",{name:"Toggle navigation"});
        await toggle.click();
        assert.equal(await toggle.getAttribute("aria-expanded"),"true");
      }
      await nav.locator('a[href="#'+view+'"]').click();
      await page.waitForFunction(view=>location.hash==="#"+view,view);
      await nav.locator('a[href="#'+view+'"][aria-current="page"]').waitFor({state:"attached"});
      assert.equal(await shared.getAttribute("data-persistence-test"),"original","Header must remain mounted across routes");
      assert.equal(await page.locator('[data-site-header="shared"]').count(),1,"Only one site header");
      assert.deepEqual(await nav.locator("a").evaluateAll(links=>links.map(a=>a.getAttribute("href"))),expected);
      await page.locator("main h1").first().waitFor({state:"visible"});
      const heading=await page.locator("main h1").first().innerText();
      const overflow=await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+2);
      const headerOverflow=await shared.evaluate(el=>el.scrollWidth>el.clientWidth+2);
      assert(!headerOverflow,"Shared header horizontal overflow");
      if(width<=900)assert.equal(await shared.getByRole("button",{name:"Toggle navigation"}).getAttribute("aria-expanded"),"false");
      report.checks.push({name,view,heading,horizontalOverflow:overflow,sharedHeader:true,activeRoute:view,headerOverflow});
      if(overflow)report.observations.push(name+"/"+view+": horizontal overflow");
    }
    // Cross-route section deep links must land on the right page, not on a blank route.
    await page.evaluate(()=>location.hash="#e-research");
    await page.locator("#e-research").waitFor({state:"visible"});
    await nav.locator('a[href="#home"][aria-current="page"]').waitFor({state:"attached"});
    await page.evaluate(()=>location.hash="#ew-districts");
    await page.locator("#ew-districts").waitFor({state:"visible"});
    await nav.locator('a[href="#world"][aria-current="page"]').waitFor({state:"attached"});
    await page.goto(base+"/brajesh31-dev/#home",{waitUntil:"domcontentloaded"});
    const home=page.locator(".electric-home");
    await home.waitFor();
    const sections=await home.locator('main section[id^="e-"]').count();
    assert.equal(sections,23,"Electric homepage section inventory");
    assert.equal(await home.locator(".e-social-grid a").count(),9,"Nine social destinations");
    const portrait=home.locator(".e-portrait img");
    await portrait.waitFor({state:"visible"});
    const photo=await portrait.evaluate(async img=>{
      await img.decode();
      const bytes=await (await fetch(img.currentSrc)).arrayBuffer();
      const digest=await crypto.subtle.digest("SHA-256",bytes);
      return {width:img.naturalWidth,height:img.naturalHeight,bytes:bytes.byteLength,sha256:Array.from(new Uint8Array(digest),b=>b.toString(16).padStart(2,"0")).join("")};
    });
    assert.equal(photo.width,759);
    assert.equal(photo.height,1347);
    assert.equal(photo.bytes,220077);
    assert.equal(photo.sha256,"8ab47ff21997379ec6750d567d6c6219ad2540f76ff24f925b085a88b4a56937","Uploaded and served JPEG must be byte-identical");
    // Check that the displayed headline fits its actual grid cell, not just
    // the document viewport (overflow clipping must not hide its words).
    const heroFit=await home.locator("h1").evaluate(h=>h.scrollWidth<=h.clientWidth+2);
    assert(heroFit,"Hero headline clipped or overflows its column");
    await page.screenshot({path:resolve(output,name+"-electric-hero.png")});
    await page.getByRole("button",{name:"Search and command palette"}).click();
    const search=page.getByRole("dialog",{name:"Search Developer Universe"});
    await search.waitFor({state:"visible"});
    await search.getByRole("textbox",{name:"Search sections, projects and technologies"}).fill("Self-Healing");
    assert(await search.getByRole("link",{name:/Self-Healing/i}).count()>0,"Project search result not found");
    await page.keyboard.press("Escape");
    await search.waitFor({state:"hidden"});
    const normalMotion=motion==="no-preference";
    const motionButton=page.locator(".site-header").getByRole("button",{name:normalMotion?"Pause motion":"Resume motion",exact:true});
    assert.equal(await motionButton.getAttribute("aria-pressed"),String(!normalMotion));
    let artChecks=0;
    if(normalMotion){
      const assets=await home.locator(".e-art img").evaluateAll(async imgs=>{
        return await Promise.all(imgs.map(async img=>{
          img.loading="eager";
          try{await img.decode();return {src:img.currentSrc,ok:img.naturalWidth>0};}
          catch{return {src:img.currentSrc,ok:false};}
        }));
      });
      assert(assets.length>=12,"Original homepage art did not load");
      assert(assets.every(x=>x.ok&&(x.src.startsWith(base+"/brajesh31-dev/")||x.src.startsWith("data:image/"))),"Expected locally bundled original artwork");
      artChecks=assets.length;
    }
    const gallery=home.locator("#e-universe");
    await gallery.getByRole("button",{name:"Solar System",exact:true}).click();
    assert.equal(await gallery.getByRole("button",{name:"Solar System",exact:true}).getAttribute("aria-pressed"),"true");
    if(normalMotion){
      const image=gallery.locator(".e-art img");
      await image.waitFor({state:"visible"});
      assert(await image.evaluate(async img=>{await img.decode();return img.naturalWidth>0;}),"Selected Solar System artwork not decoded");
    }
    const terminal=home.locator("#e-playground");
    await terminal.getByRole("textbox",{name:"Developer terminal command"}).fill("help");
    await terminal.getByRole("button",{name:"Run",exact:true}).click();
    assert((await terminal.locator(".e-terminal-output").innerText()).includes("projects"),"Safe terminal help command failed");
    await page.evaluate(()=>window.scrollTo(0,0));
    report.checks.push({name,electricHomepage:{sections,socialLinks:9,portrait:photo,heroFit,search:true,artChecks,gallery:true,terminal:true,reducedMotion:!normalMotion}});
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
    // Verify the new world route independently from the homepage.
    await page.goto(base+"/brajesh31-dev/#world",{waitUntil:"domcontentloaded"});
    const world=page.locator(".electric-world");
    await world.waitFor({state:"visible"});
    assert.equal(await world.locator(".ew-marker").count(),10,"World map destination count");
    assert.equal(await world.locator(".ew-directory button").count(),10,"World directory destination count");
    const worldScenes=[];
    for(const label of ["Earth","Transit","Orbit"]){
      const tab=world.locator(".ew-selector").getByRole("button",{name:label,exact:true});
      await tab.click();
      assert.equal(await tab.getAttribute("aria-pressed"),"true");
      const image=world.locator(".ew-artboard img");
      const loaded=await image.evaluate(async img=>{await img.decode();return {width:img.naturalWidth,static:img.dataset.static,src:img.currentSrc};});
      assert(loaded.width>0,"World scene image must decode");
      assert.equal(loaded.static,String(!normalMotion));
      assert(loaded.src.startsWith("data:image/svg+xml")||loaded.src.startsWith(base+"/brajesh31-dev/"),"World art must be locally sourced");
      worldScenes.push(label);
    }
    await world.locator(".ew-map").getByRole("button",{name:"Security Fortress",exact:true}).click();
    assert.equal(await world.locator(".ew-detail h3").innerText(),"Security Fortress");
    await world.getByRole("button",{name:"Search destinations",exact:true}).click();
    const worldSearch=world.getByRole("dialog",{name:"Search world destinations"});
    await worldSearch.getByRole("textbox",{name:"Find a destination"}).fill("Cloud");
    await worldSearch.getByRole("button",{name:/Cloud & DevOps City/}).click();
    assert.equal(await world.locator(".ew-detail h3").innerText(),"Cloud & DevOps City");
    await worldSearch.waitFor({state:"hidden"});
    const worldMotion=page.locator(".site-header button[aria-pressed]");
    await worldMotion.click();
    assert.equal(await world.locator(".ew-artboard img").getAttribute("data-static"),String(normalMotion));
    await worldMotion.click();
    assert.equal(await world.locator(".ew-artboard img").getAttribute("data-static"),String(!normalMotion));
    const worldTheme=page.locator(".site-header").getByRole("button",{name:"Switch theme",exact:true});
    assert((await page.locator(".app").getAttribute("class")).includes("aurora"),"Homepage theme must persist into World on hash navigation");
    await worldTheme.click();
    assert((await page.locator(".app").getAttribute("class")).includes("nebula"),"World theme switch to dark");
    await worldTheme.click();
    assert((await page.locator(".app").getAttribute("class")).includes("aurora"),"World theme switch back to light");
    if(width<600){
      const worldMenu=page.locator(".site-header").getByRole("button",{name:"Toggle navigation"});
      await worldMenu.click();
      assert.equal(await page.locator("#site-main-navigation nav a").count(),10,"All ten main routes available on mobile");
      await worldMenu.click();
    }
    await world.locator(".ew-selector").getByRole("button",{name:"Earth",exact:true}).click();
    await page.evaluate(()=>window.scrollTo({top:0,behavior:"instant"}));
    await world.locator(".ew-artboard img").evaluate(img=>img.decode());
    const worldOverflow=await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+2);
    const worldTitleFit=await world.locator("h1").evaluate(h=>h.scrollWidth<=h.clientWidth+2);
    assert(!worldOverflow&&worldTitleFit,"World page or headline overflows");
    await page.screenshot({path:resolve(output,name+"-electric-world.png")});
    await world.locator(".ew-map").scrollIntoViewIfNeeded();
    await page.screenshot({path:resolve(output,name+"-electric-world-map.png")});
    await world.locator(".ew-detail").getByRole("button",{name:"Explore destination"}).click();
    await page.waitForFunction(()=>location.hash==="#control");
    await page.locator(".electric-world").waitFor({state:"detached"});
    await page.locator('.site-nav a[href="#control"][aria-current="page"]').waitFor({state:"attached"});
    report.checks.push({name,electricWorld:{scenes:worldScenes,destinations:10,search:true,locationSelection:true,routeNavigation:true,theme:true,motion:true,reducedMotion:!normalMotion,worldOverflow,worldTitleFit}});
    // Page 03 shares navigation and theme state and preserves the five Odyssey artworks.
    await page.goto(base+"/brajesh31-dev/#journey",{waitUntil:"domcontentloaded"});
    const odyssey=page.locator(".electric-journey");
    await odyssey.waitFor({state:"visible"});
    assert.equal(await odyssey.locator(".ej-world-menu button").count(),7);
    assert.equal(await odyssey.locator(".ej-timeline article").count(),10);
    assert.equal(await odyssey.locator(".ej-checkpoints button").count(),5);
    assert.equal(await odyssey.locator(".ej-process article").count(),5);
    await odyssey.locator(".ej-world-menu").getByRole("button",{name:/Intelligent Systems/}).click();
    assert.equal(await odyssey.locator(".ej-world-detail h3").innerText(),"Intelligent Systems");
    await odyssey.getByRole("button",{name:/View the original Seven Worlds artwork/}).click();
    const odysseyAssets=await odyssey.locator(".ej-art img").evaluateAll(async imgs=>Promise.all(imgs.map(async img=>{
      img.loading="eager";await img.decode();
      return {name:img.dataset.art,static:img.dataset.static,src:img.currentSrc,width:img.naturalWidth};
    })));
    assert.equal(odysseyAssets.length,5);
    assert(odysseyAssets.every(a=>a.width>0&&a.static===String(!normalMotion)&&(a.src.startsWith(base+"/brajesh31-dev/")||a.src.startsWith("data:image/"))),"All five Odyssey artworks must decode from local sources");
    await odyssey.locator(".ej-timeline").getByRole("button",{name:/AI & machine learning/}).click();
    assert.equal(await odyssey.locator("#ej-chapter-3 button").getAttribute("aria-expanded"),"true");
    await odyssey.locator(".ej-checkpoints").getByRole("button",{name:/Research/}).click();
    assert.equal(await odyssey.locator(".ej-checkpoint-detail strong").innerText(),"Research Pass");
    await page.locator(".site-header button[aria-pressed]").click();
    assert.equal(await odyssey.locator(".ej-art-engineering-expedition img").getAttribute("data-static"),String(normalMotion));
    await page.locator(".site-header button[aria-pressed]").click();
    const journeyTheme=page.locator(".site-header").getByRole("button",{name:"Switch theme",exact:true});
    const themeBefore=await page.locator(".app").getAttribute("class");
    await journeyTheme.click();
    assert.notEqual(await page.locator(".app").getAttribute("class"),themeBefore);
    await journeyTheme.click();
    await page.getByRole("button",{name:"Search and command palette"}).click();
    const journeySearch=page.getByRole("dialog",{name:"Search Developer Universe"});
    await journeySearch.getByRole("textbox",{name:"Search sections, projects and technologies"}).fill("Programming & problem solving");
    await journeySearch.locator('a[href="#ej-chapter-1"]').click();
    await page.waitForFunction(()=>location.hash==="#ej-chapter-1");
    await odyssey.locator('#ej-chapter-1 button[aria-expanded="true"]').waitFor({state:"visible"});
    await page.locator('.site-nav a[href="#journey"][aria-current="page"]').waitFor({state:"attached"});
    await page.evaluate(()=>location.hash="#journey");
    await page.waitForFunction(()=>location.hash==="#journey");
    await page.evaluate(()=>window.scrollTo({top:0,behavior:"instant"}));
    const journeyOverflow=await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+2);
    const journeyTitleFit=await odyssey.locator("h1").evaluate(h=>h.scrollWidth<=h.clientWidth+2);
    assert(!journeyOverflow&&journeyTitleFit,"Journey page or headline overflows");
    await page.screenshot({path:resolve(output,name+"-electric-journey.png")});
    await odyssey.locator("#ej-next").getByRole("link",{name:/Flagship Projects/}).click();
    await page.waitForFunction(()=>location.hash==="#projects");
    await page.locator('.site-nav a[href="#projects"][aria-current="page"]').waitFor({state:"attached"});
    report.checks.push({name,electricJourney:{worlds:7,chapters:10,checkpoints:5,lifecycleSteps:5,originalArtworks:5,chapterSearch:true,contextualNavigation:true,theme:true,motion:true,journeyOverflow,journeyTitleFit}});
    // Electric flagship exhibition: exercise the original artwork and real case study links.
    await page.goto(base+"/brajesh31-dev/#projects",{waitUntil:"domcontentloaded"});
    const exhibition=page.locator(".electric-projects");
    await exhibition.waitFor({state:"visible"});
    assert.equal(await exhibition.locator(".ep-card").count(),10);
    assert.equal(await exhibition.locator(".ep-directory-row").count(),10);
    assert.equal((await exhibition.locator(".ep-metric-grid strong").allTextContents()).join(","),"10,20,10");
    await exhibition.locator(".ep-feature img").evaluate(img=>img.decode());
    await exhibition.getByRole("button",{name:"Next project",exact:true}).click();
    assert.equal(await exhibition.locator(".ep-feature-caption h3").innerText(),"AgroTech AI");
    await exhibition.getByRole("button",{name:"Previous project",exact:true}).click();
    await exhibition.getByRole("button",{name:"Security",exact:true}).click();
    assert.equal(await exhibition.locator(".ep-card").count(),1);
    await exhibition.getByRole("button",{name:"All projects",exact:true}).click();
    await exhibition.getByRole("textbox",{name:"Search projects",exact:true}).fill("XGBoost");
    assert.equal(await exhibition.locator(".ep-card").count(),1);
    await exhibition.getByRole("button",{name:"Switch to technical view",exact:false}).click();
    await exhibition.locator(".ep-card img").evaluate(img=>img.decode());
    assert((await exhibition.locator(".ep-card img").getAttribute("alt")).includes("technical view"));
    await exhibition.getByRole("button",{name:"List layout",exact:true}).click();
    assert.equal(await exhibition.locator(".ep-grid.is-list").count(),1);
    await exhibition.locator(".ep-card-actions button").click();
    const caseDialog=exhibition.getByRole("dialog",{name:"Project case study"});
    await caseDialog.waitFor({state:"visible"});
    await caseDialog.getByRole("button",{name:"Technical architecture",exact:true}).click();
    await caseDialog.locator("img").evaluate(img=>img.decode());
    assert((await caseDialog.getByRole("link",{name:"Read full case study",exact:false}).getAttribute("href")).endsWith("/flagship-projects/self-healing-ids/"));
    await page.keyboard.press("Escape");
    await caseDialog.waitFor({state:"hidden"});
    await exhibition.getByRole("button",{name:"Clear",exact:true}).click();
    assert.equal(await exhibition.locator(".ep-card").count(),10);
    await exhibition.getByRole("button",{name:"Gallery layout",exact:true}).click();
    await page.goto(base+"/brajesh31-dev/#ep-catalog",{waitUntil:"domcontentloaded"});
    await page.locator('.site-nav a[href="#projects"][aria-current="page"]').waitFor({state:"attached"});
    assert(!(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+2)),"Project exhibition horizontal overflow");
    await page.screenshot({path:resolve(output,name+"-electric-projects.png")});
    report.checks.push({name,electricProjects:{projects:10,artwork:20,filters:true,search:true,caseStudy:true,deepLink:true}});
    // Page 06: the local interpreter, six workspace modules, artwork and canonical navigation.
    await page.goto(base+"/brajesh31-dev/#control",{waitUntil:"domcontentloaded"});
    const control=page.locator(".electric-control");
    await control.waitFor({state:"visible"});
    const workspace=control.locator(".bos-window");
    const cli=workspace.getByRole("textbox",{name:"Developer terminal command"});
    await cli.fill("help"); await cli.press("Enter");
    assert((await workspace.locator(".bos-output").innerText()).includes("whoami"));
    await cli.fill("whoami"); await cli.press("Enter");
    assert((await workspace.locator(".bos-output").innerText()).includes("brajesh31-dev"));
    await cli.press("ArrowUp"); assert.equal(await cli.inputValue(),"whoami");
    await cli.press("ArrowDown"); assert.equal(await cli.inputValue(),"");
    await cli.fill("ls"); await cli.press("Enter");
    assert((await workspace.locator(".bos-output").innerText()).includes("creative-lab/"));
    await cli.fill("unsupported command"); await cli.press("Enter");
    assert((await workspace.locator(".bos-output").innerText()).includes("Unknown command"));
    await cli.fill("clear"); await cli.press("Enter");
    assert.equal((await workspace.locator(".bos-output").innerText()).trim(),"");
    const dock=workspace.locator(".bos-dock");
    assert.equal(await dock.locator("button").count(),6);
    await dock.getByRole("button",{name:"Open Explorer",exact:true}).click();
    await workspace.locator(".bos-inline-folders").getByRole("button",{name:"ai-systems/",exact:true}).click();
    assert.equal(await workspace.locator(".bos-pane h3").innerText(),"Models & agents");
    assert.equal(await workspace.getByRole("link",{name:"Explore AI research",exact:false}).getAttribute("href"),"#e-research");
    await dock.getByRole("button",{name:"Open workspace.py",exact:true}).click();
    assert((await workspace.locator(".bos-code").innerText()).includes("class Developer:"));
    await dock.getByRole("button",{name:"Open Architecture",exact:true}).click();
    await workspace.getByRole("img",{name:"Conceptual engineering domains connected to developer"}).waitFor();
    await dock.getByRole("button",{name:"Open Delivery",exact:true}).click();
    assert.equal(await workspace.locator(".bos-work-card").count(),5);
    await dock.getByRole("button",{name:"Open System",exact:true}).click();
    assert((await workspace.locator(".bos-code").innerText()).includes("REMOTE EXEC  Disabled"));
    const controlGallery=control.locator("#bos-architecture");
    for(const label of ["Command center","Boot sequence","File explorer"]){
      await controlGallery.getByRole("button",{name:label,exact:true}).click();
      await controlGallery.locator("img").scrollIntoViewIfNeeded();
      await controlGallery.locator("img").evaluate(img=>img.decode());
    }
    await page.waitForFunction(()=>document.querySelector(".bos-signals strong")?.textContent!=="—");
    assert.equal(await control.locator(".bos-reference button").count(),13);
    await control.locator(".bos-reference").getByRole("button",{name:/\$ projects/}).click();
    await workspace.getByRole("link",{name:/View all flagship projects/}).waitFor();
    await page.goto(base+"/brajesh31-dev/#bos-files",{waitUntil:"domcontentloaded"});
    await page.locator('.site-nav a[href="#control"][aria-current="page"]').waitFor({state:"attached"});
    await page.evaluate(()=>window.scrollTo({top:0,behavior:"instant"}));
    assert(!(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+2)),"BrajeshOS horizontal overflow");
    await page.screenshot({path:resolve(output,name+"-electric-control.png")});
    report.checks.push({name,electricControl:{modules:6,commands:13,history:true,unknownCommand:true,clear:true,explorer:true,originalGallery:3,publicSnapshot:true,sectionDeepLink:true}});
    // Page 05 uses generated data, not a hard-coded language or repository list.
    await page.goto(base+"/brajesh31-dev/#analytics",{waitUntil:"domcontentloaded"});
    const intelligence=page.locator(".electric-intelligence");
    await intelligence.waitFor({state:"visible"});
    const publicData=JSON.parse(await readFile(resolve(root,"world/public/data/github-profile.json"),"utf8"));
    const headerData=JSON.parse(await readFile(resolve(root,"profile-system/data/analytics/status/header-snapshot.json"),"utf8")).sources;
    await intelligence.locator(".ei-lang-rows").waitFor({state:"visible"});
    assert.equal(await intelligence.locator(".ei-lang-rows button").count(),Object.keys(publicData.languages).length);
    assert.equal(await intelligence.locator(".ei-repo").count(),publicData.repositories.length);
    const firstLanguage=Object.entries(publicData.languages).sort((a,b)=>b[1]-a[1])[0]?.[0];
    if(firstLanguage){
      await intelligence.locator(".ei-lang-rows button").filter({has:page.locator("strong",{hasText:firstLanguage})}).first().click();
      assert.equal(await intelligence.getByRole("combobox",{name:"Filter by primary language"}).inputValue(),firstLanguage);
      assert.equal(await intelligence.locator(".ei-repo").count(),publicData.repositories.filter(r=>r.language===firstLanguage).length);
    }
    await intelligence.getByRole("button",{name:"Reset",exact:true}).click();
    if(publicData.repositories.length){
      const repoName=publicData.repositories[0].name;
      await intelligence.getByRole("textbox",{name:"Search repositories"}).fill(repoName);
      assert((await intelligence.locator(".ei-repo strong").allTextContents()).includes(repoName));
    }
    await intelligence.getByRole("button",{name:"Reset",exact:true}).click();
    const testedArt=[];
    for(const id of ["visuals","activity","health","impact"]){
      const section=intelligence.locator("#ei-"+id);
      const tabs=section.locator(".ei-gallery .e-tabs button");
      for(let i=0;i<await tabs.count();i++){
        await tabs.nth(i).click();
        const img=section.locator(".ei-gallery .ei-art img");
        await img.waitFor({state:"attached"});
        const loaded=await img.evaluate(async el=>{el.loading="eager";await el.decode();return {width:el.naturalWidth,src:el.currentSrc};});
        assert(loaded.width>0&&(loaded.src.startsWith(base+"/brajesh31-dev/")||loaded.src.startsWith("data:image/")),"Analytics original artwork must decode locally");
        testedArt.push(await tabs.nth(i).innerText());
      }
    }
    const galleryImg=intelligence.locator("#ei-visuals .ei-gallery .ei-art img");
    await page.locator(".site-header button[aria-pressed]").click();
    await intelligence.locator('#ei-visuals .ei-gallery .ei-art img[data-static="'+String(normalMotion)+'"]').waitFor({state:"attached"});
    await galleryImg.evaluate(async el=>{el.loading="eager";await el.decode()});
    await page.locator(".site-header button[aria-pressed]").click();
    await intelligence.locator('#ei-visuals .ei-gallery .ei-art img[data-static="'+String(!normalMotion)+'"]').waitFor({state:"attached"});
    for(const days of [7,30,90]){
      await intelligence.getByRole("button",{name:days+"D",exact:true}).click();
      const total=headerData.downloads?.data?.totals?.[String(days)];
      assert.equal(await intelligence.locator(".ei-download-total").innerText(),typeof total==="number"?total.toLocaleString("en-US"):"—");
      assert.equal(await intelligence.locator(".ei-bars button").count(),headerData.downloads?.data?.daily?.slice(-days).length??0);
    }
    await intelligence.getByRole("button",{name:"30D",exact:true}).click();
    await page.getByRole("button",{name:"Search and command palette"}).click();
    const intelSearch=page.getByRole("dialog",{name:"Search Developer Universe"});
    await intelSearch.getByRole("textbox",{name:"Search sections, projects and technologies"}).fill("Package and release intelligence");
    await intelSearch.locator('a[href="#ei-packages"]').click();
    await page.waitForFunction(()=>location.hash==="#ei-packages");
    await page.locator('.site-nav a[href="#analytics"][aria-current="page"]').waitFor({state:"attached"});
    await page.goto(base+"/brajesh31-dev/#analytics",{waitUntil:"domcontentloaded"});
    await page.evaluate(()=>window.scrollTo({top:0,behavior:"instant"}));
    const intelOverflow=await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+2);
    const intelTitleFit=await intelligence.locator("h1").evaluate(h=>h.scrollWidth<=h.clientWidth+2);
    assert(!intelOverflow&&intelTitleFit,"Intelligence page or heading overflows");
    await page.screenshot({path:resolve(output,name+"-electric-intelligence.png")});
    report.checks.push({name,electricIntelligence:{languages:Object.keys(publicData.languages).length,repositories:publicData.repositories.length,originalGallerySelections:testedArt.length,filters:true,downloadWindows:true,search:true,motion:true,intelOverflow,intelTitleFit}});
    // Page 07: RPG character workshop, domain relationships, inventory and quest filters.
    {
      await page.goto(base+"/brajesh31-dev/#rpg",{waitUntil:"domcontentloaded"});
      const rpg=page.locator(".electric-rpg");
      await rpg.waitFor({state:"visible"});
      assert.equal(await rpg.locator(".rg-node").count(),8);
      await rpg.getByRole("button",{name:"AI / ML",exact:true}).click();
      assert.equal(await rpg.locator(".rg-detail h3").innerText(),"AI / ML");
      assert((await rpg.locator(".rg-detail .e-tags").innerText()).includes("PyTorch"));
      assert.equal(await rpg.locator(".rg-detail .rg-project-link").count(),2);
      await rpg.getByRole("button",{name:"Automation",exact:true}).click();
      assert((await rpg.locator(".rg-detail .rg-project-link").getAttribute("href")).endsWith("/flagship-projects/self-healing-ids/"));
      assert.equal(await rpg.locator(".rg-item").count(),6);
      await rpg.locator(".rg-item").filter({hasText:"Coffee"}).click();
      assert.equal(await rpg.locator(".rg-item-detail h3").innerText(),"Coffee");
      assert.equal(await rpg.locator(".rg-item-detail a").getAttribute("href"),"#developer-lounge");
      const quests=rpg.locator("#rg-quests");
      assert.equal(await quests.locator(".rg-quest").count(),8);
      for(const [status,count] of [["Documented",5],["Ongoing",1],["Future lab",2],["All quests",8]]){
        await quests.getByRole("button",{name:status,exact:true}).click();
        assert.equal(await quests.locator(".rg-quest").count(),count);
      }
      assert.equal(await rpg.locator(".rg-art img").count(),3);
      for(const img of await rpg.locator(".rg-art img").all()){
        await img.scrollIntoViewIfNeeded();
        await img.evaluate(el=>el.decode());
      }
      await page.goto(base+"/brajesh31-dev/#rg-skills",{waitUntil:"domcontentloaded"});
      await page.locator('.site-nav a[href="#rpg"][aria-current="page"]').waitFor({state:"attached"});
      await page.goto(base+"/brajesh31-dev/#rpg",{waitUntil:"domcontentloaded"});
      await rpg.waitFor({state:"visible"});
      await page.evaluate(()=>window.scrollTo({top:0,behavior:"instant"}));
      assert(!(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+2)),"RPG Zone horizontal overflow");
      assert(await rpg.locator("h1").evaluate(h=>h.scrollWidth<=h.clientWidth+2),"RPG heading overflow");
      await page.screenshot({path:resolve(output,name+"-electric-rpg.png")});
      report.checks.push({name,electricRpg:{domains:8,inventory:6,quests:8,originalArtwork:3,domainSelection:true,questFilters:true,sectionDeepLink:true}});
    }
    // Page 08 preserves the canonical badge collection and event records.
    {
      await page.goto(base+"/brajesh31-dev/#museum",{waitUntil:"domcontentloaded"});
      const museum=page.locator(".electric-museum");
      await museum.waitFor({state:"visible"});
      const inventory=JSON.parse(await readFile(resolve(root,"profile-system/data/public/achievement-milestones.json"),"utf8"));
      const records=JSON.parse(await readFile(resolve(root,"profile-system/data/public/achievements.json"),"utf8")).events.filter(e=>e.publicationStatus==="publish");
      assert.equal(await museum.locator(".am-badge-grid .am-badge").count(),inventory.badges.length);
      assert.equal(await museum.locator(".am-awards>button").count(),records.length);
      assert.equal(await museum.locator(".am-cloud-grid .am-badge").count(),inventory.badges.filter(b=>/aws-|github-copilot/i.test(b.local)).length);
      assert.equal(await museum.locator(".am-gssoc-grid .am-badge").count(),inventory.badges.filter(b=>/gssoc-/i.test(b.local)).length);
      const images=await museum.locator(".am-badge-grid img").evaluateAll(async imgs=>Promise.all(imgs.map(async img=>{img.loading="eager";await img.decode();return {width:img.naturalWidth,src:img.currentSrc};})));
      assert.equal(images.length,inventory.badges.length);
      assert(images.every(i=>i.width>0&&(i.src.startsWith(base+"/brajesh31-dev/")||i.src.startsWith("data:image/"))),"All original badge assets decode locally");
      const originalFeature=await museum.locator(".am-feature-detail h3").innerText();
      await museum.getByRole("button",{name:"Next exhibit",exact:true}).click();
      assert.notEqual(await museum.locator(".am-feature-detail h3").innerText(),originalFeature);
      await museum.getByRole("button",{name:"Previous exhibit",exact:true}).click();
      assert.equal(await museum.locator(".am-feature-detail h3").innerText(),originalFeature);
      await museum.locator("#am-hall").getByRole("button",{name:"Participation",exact:true}).click();
      assert.equal(await museum.locator(".am-awards>button").count(),records.filter(e=>e.achievementType==="participation").length);
      await museum.locator("#am-hall").getByRole("button",{name:"All",exact:true}).click();
      await museum.locator("#am-archive").getByRole("button",{name:"GSSoC / Open Source",exact:true}).click();
      assert.equal(await museum.locator(".am-badge-grid .am-badge").count(),inventory.badges.filter(b=>/gssoc-/i.test(b.local)).length);
      await museum.getByRole("button",{name:"Reset",exact:true}).click();
      await museum.getByRole("textbox",{name:"Search badge archive"}).fill(inventory.badges[0].alt);
      await museum.locator(".am-badge-grid .am-badge").first().click();
      const exhibitDialog=museum.locator(".am-dialog");
      await exhibitDialog.waitFor({state:"visible"});
      assert.equal(await exhibitDialog.locator("h3").innerText(),inventory.badges[0].alt);
      await exhibitDialog.getByRole("button",{name:"Close exhibit"}).click();
      await exhibitDialog.waitFor({state:"hidden"});
      await museum.getByRole("button",{name:"Reset",exact:true}).click();
      await page.getByRole("button",{name:"Search and command palette"}).click();
      const museumSearch=page.getByRole("dialog",{name:"Search Developer Universe"});
      await museumSearch.getByRole("textbox",{name:"Search sections, projects and technologies"}).fill(inventory.badges[0].alt);
      await museumSearch.locator('a[href="#am-badge-0"]').click();
      await exhibitDialog.waitFor({state:"visible"});
      assert.equal(await exhibitDialog.locator("h3").innerText(),inventory.badges[0].alt);
      await exhibitDialog.getByRole("button",{name:"Close exhibit"}).click();
      await museum.locator(".am-trophy img").evaluate(async img=>{img.loading="eager";await img.decode()});
      const trophySource=await museum.locator(".am-trophy img").getAttribute("src");
      await page.locator(".site-header button[aria-pressed]").click();
      assert.notEqual(await museum.locator(".am-trophy img").getAttribute("src"),trophySource);
      await page.locator(".site-header button[aria-pressed]").click();
      await page.goto(base+"/brajesh31-dev/#museum",{waitUntil:"domcontentloaded"});
      await museum.waitFor({state:"visible"});
      await page.evaluate(()=>window.scrollTo({top:0,behavior:"instant"}));
      assert(!(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+2)),"Museum horizontal overflow");
      assert(await museum.locator("h1").evaluate(h=>h.scrollWidth<=h.clientWidth+2),"Museum heading overflow");
      await page.screenshot({path:resolve(output,name+"-electric-museum.png")});
      report.checks.push({name,electricMuseum:{badges:inventory.badges.length,events:records.length,localArtworkDecoded:images.length,featuredCarousel:true,awardFilters:true,badgeFilters:true,exhibitViewer:true,globalSearch:true,motion:true}});
    }
    // Page 09: canonical daily counts, calendar controls, exhibit gallery and route.
    {
      const contributionData=JSON.parse(await readFile(resolve(root,"profile-system/data/public/contribution-universe.json"),"utf8"));
      await page.goto(base+"/brajesh31-dev/#contributions",{waitUntil:"domcontentloaded"});
      const cu=page.locator(".electric-contributions");
      await cu.waitFor({state:"visible"});
      assert.equal(await cu.locator(".cu-directory-row").count(),14);
      if(contributionData.daily.length&&contributionData.status!=="unavailable"){
        const daily=contributionData.daily;
        assert.equal(await cu.locator(".cu-cell").count(),daily.length);
        const actual=await cu.locator(".cu-metric-grid strong").allTextContents();
        const expected=[daily.reduce((s,d)=>s+d.count,0),daily.filter(d=>d.count>0).length,Math.max(...daily.map(d=>d.count))].map(n=>n.toLocaleString("en-US"));
        assert.deepEqual(actual,expected);
        await cu.getByRole("button",{name:"Previous date",exact:true}).click();
        assert((await cu.locator(".cu-day-detail strong").innerText()).startsWith(daily[daily.length-2].count.toLocaleString("en-US")));
        await cu.getByRole("button",{name:"Next date",exact:true}).click();
        await cu.locator(".cu-bar").first().click();
        assert.equal(await cu.locator(".cu-bar").first().getAttribute("aria-pressed"),"true");
      }
      await cu.locator(".cu-observatory img").evaluate(img=>img.decode());
      await cu.locator("#cu-landscapes").getByRole("button",{name:"Skyline",exact:true}).click();
      await cu.locator("#cu-landscapes img").scrollIntoViewIfNeeded();
      await cu.locator("#cu-landscapes img").evaluate(img=>img.decode());
      await cu.locator("#cu-nature").getByRole("button",{name:"Fireflies",exact:true}).click();
      await cu.locator("#cu-nature img").scrollIntoViewIfNeeded();
      await cu.locator("#cu-nature img").evaluate(img=>img.decode());
      await cu.locator("#cu-arcade").getByRole("button",{name:"Pacman",exact:true}).click();
      await cu.locator("#cu-arcade img").scrollIntoViewIfNeeded();
      await cu.locator("#cu-arcade img").evaluate(img=>img.decode());
      await page.goto(base+"/brajesh31-dev/#cu-exhibit-lighthouse",{waitUntil:"domcontentloaded"});
      await page.locator('.site-nav a[href="#contributions"][aria-current="page"]').waitFor({state:"attached"});
      await cu.locator("#cu-nature button[aria-pressed=true]").filter({hasText:"Lighthouse"}).waitFor();
      await page.goto(base+"/brajesh31-dev/#contributions",{waitUntil:"domcontentloaded"});
      await page.evaluate(()=>window.scrollTo({top:0,behavior:"instant"}));
      assert(!(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+2)),"Contribution Universe horizontal overflow");
      await page.screenshot({path:resolve(output,name+"-electric-contributions.png")});
      report.checks.push({name,electricContributions:{exhibits:14,canonicalCounts:true,calendar:true,landscapes:true,livingWorlds:true,arcade:true,deepLink:true}});
    }
    // Page 10: canonical article links, research illustrations and publication volumes.
    {
      await page.goto(base+"/brajesh31-dev/#knowledge",{waitUntil:"domcontentloaded"});
      const library=page.locator(".electric-knowledge");
      await library.waitFor({state:"visible"});
      const journalBlock=readme.match(/<!-- BLOG-POST-LIST:START -->([\s\S]*?)<!-- BLOG-POST-LIST:END -->/)?.[1]??"";
      const journalLinks=[...journalBlock.matchAll(/<a\s+href="([^"]+)"[^>]*>\s*<img\s+src="\.\/profile-system\/generated\/engineering-journal\/article-\d+\.svg"/g)].map(m=>m[1].replace(/&amp;/g,"&").replace(/&quot;/g,'"'));
      assert(journalLinks.length>0,"Canonical journal links exist");
      assert.deepEqual(await library.locator(".kj-articles article>a").evaluateAll(links=>links.map(a=>a.getAttribute("href"))),journalLinks);
      assert.equal(await library.locator(".kj-modules article").count(),7);
      assert.equal(await library.locator(".kj-books button").count(),5);
      assert.equal(await library.locator(".kj-frontiers article").count(),5);
      const title=await library.locator(".kj-articles h3").first().innerText();
      await library.getByRole("textbox",{name:"Search technical articles"}).fill(title);
      assert.equal(await library.locator(".kj-articles article").count(),1);
      await library.getByRole("button",{name:"Reset",exact:true}).click();
      assert.equal(await library.locator(".kj-articles article").count(),journalLinks.length);
      const originalArt=new Set();
      for(const name of ["Foundation Models","Speech Intelligence","Efficient AI","Proposed Frontiers"]){
        await library.getByRole("button",{name,exact:true}).click();
        const art=library.locator(".kj-research-stage .kj-art");
        originalArt.add(await art.getAttribute("data-art"));
        const img=art.locator("img");
        assert(await img.evaluate(async el=>{el.loading="eager";await el.decode();return el.naturalWidth>0}));
      }
      const illustrations=await library.locator("main .kj-art").evaluateAll(async figures=>Promise.all(figures.map(async f=>{
        const img=f.querySelector("img");if(!img)throw Error("Missing artwork: "+f.dataset.art);img.loading="eager";await img.decode();
        return {path:f.dataset.art,src:img.currentSrc,width:img.naturalWidth};
      })));
      for(const image of illustrations){assert(image.width>0&&(image.src.startsWith(base+"/brajesh31-dev/")||image.src.startsWith("data:image/")));originalArt.add(image.path);}
      assert.equal(originalArt.size,13+journalLinks.length,"All original research and journal illustrations are represented");
      await library.locator("#kj-module-2 button").click();
      assert.equal(await library.locator("#kj-module-2 button").getAttribute("aria-expanded"),"true");
      await library.getByRole("textbox",{name:"Search publication references"}).fill("solar energy");
      assert.equal(await library.locator(".kj-books button").count(),1);
      await library.locator(".kj-books button").click();
      const volumeDialog=library.locator(".kj-dialog");
      await volumeDialog.waitFor({state:"visible"});
      assert.match(await volumeDialog.locator("h3").innerText(),/solar energy/i);
      await volumeDialog.getByRole("button",{name:"Close volume"}).click();
      await library.getByRole("textbox",{name:"Search publication references"}).fill("");
      // Original journal volume deep links remain valid; global search now opens the standalone library.
      await page.goto(base+"/brajesh31-dev/#kj-volume-4",{waitUntil:"domcontentloaded"});
      await volumeDialog.waitFor({state:"visible"});
      assert.match(await volumeDialog.locator("h3").innerText(),/inorganic chemical reaction/i);
      await volumeDialog.getByRole("button",{name:"Close volume"}).click();
      const image=library.locator(".kj-research-stage img");
      const oldSrc=await image.getAttribute("src");
      await page.locator(".site-header button[aria-pressed]").click();
      assert.notEqual(await image.getAttribute("src"),oldSrc);
      await page.locator(".site-header button[aria-pressed]").click();
      await page.goto(base+"/brajesh31-dev/#knowledge",{waitUntil:"domcontentloaded"});
      await page.evaluate(()=>window.scrollTo({top:0,behavior:"instant"}));
      assert(!(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+2)),"Knowledge page horizontal overflow");
      assert(await library.locator("h1").evaluate(h=>h.scrollWidth<=h.clientWidth+2),"Knowledge heading overflow");
      await page.screenshot({path:resolve(output,name+"-electric-knowledge.png")});
      report.checks.push({name,electricKnowledge:{articles:journalLinks.length,researchModules:7,publicationVolumes:5,proposedDirections:5,originalArtwork:originalArt.size,articleSearch:true,publicationSearch:true,volumeViewer:true,globalSearch:true,motion:true}});
    }
    // Page 11: contextual entry, original portrait, four mindset principles and persistent navigation.
    {
      await page.goto(base+"/brajesh31-dev/#home",{waitUntil:"domcontentloaded"});
      const header=page.locator("[data-site-header=shared]");
      await header.evaluate(el=>el.dataset.aboutPersistence="verified");
      await page.getByRole("link",{name:"More about me",exact:false}).click();
      const about=page.locator(".electric-about");
      await about.waitFor({state:"visible"});
      assert.equal(await header.getAttribute("data-about-persistence"),"verified");
      assert.deepEqual(await header.locator(".site-nav a").evaluateAll(links=>links.map(a=>a.hash)),views.map(v=>"#"+v));
      assert.equal(await about.locator(".ab-social a").count(),9);
      assert.equal(await about.locator(".ab-focus").count(),4);
      const portrait=about.locator(".ab-portrait img");
      await portrait.evaluate(img=>img.decode());
      assert.equal(await portrait.evaluate(img=>img.naturalWidth),759);
      assert.equal(await portrait.evaluate(img=>img.naturalHeight),1347);
      for(const [i,title] of ["Curiosity before assumptions.","Purpose before complexity.","Imagination beyond boundaries.","Progress over perfection."].entries()){
        await about.locator("#ab-principle-"+i).click();
        assert.equal(await about.locator(".ab-mind-panel h3").innerText(),title);
      }
      assert((await about.locator("#ab-education").innerText()).includes("GL Bajaj Group of Institutions, Mathura"));
      for(const img of await about.locator(".ab-art img").all()){await img.scrollIntoViewIfNeeded();await img.evaluate(el=>el.decode());}
      await page.goto(base+"/brajesh31-dev/#ab-principle-2",{waitUntil:"domcontentloaded"});
      await about.locator("#ab-principle-2[aria-pressed=true]").waitFor();
      await page.goto(base+"/brajesh31-dev/#about",{waitUntil:"domcontentloaded"});
      await about.waitFor({state:"visible"});
      await page.evaluate(()=>window.scrollTo({top:0,behavior:"instant"}));
      assert(!(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+2)),"About Me horizontal overflow");
      await page.screenshot({path:resolve(output,name+"-electric-about.png")});
      report.checks.push({name,electricAbout:{originalPortrait:true,principles:4,socialPlatforms:9,sharedHeader:true,contextualEntry:true,sectionDeepLink:true}});
    }
    // Page 13: exact README logo inventory, filters, project evidence, and persistent navigation.
    {
      const inventory=JSON.parse(await readFile(resolve(root,"world/src/technical-expertise.json"),"utf8"));
      const entries=inventory.domains.flatMap(d=>d.groups.flatMap(g=>g.technologies));
      assert.equal(entries.length,247);
      assert.equal(inventory.domains.length,8);
      assert.equal(inventory.domains.reduce((s,d)=>s+d.groups.length,0),26);
      const original=readme.split("<!-- PROFILE-SYSTEM:TECHNICAL-EXPERTISE-E13:START -->")[1].split("<!-- PROFILE-SYSTEM:TECHNICAL-EXPERTISE-E13:END -->")[0];
      const originalLogos=[...original.split("\n").filter(l=>!l.startsWith("###")&&!l.includes("getaiatlas.com/api/badge/")).join("\n").matchAll(/<img[^>]+src="([^"]+)"[^>]+alt="([^"]+)"/g)].map(m=>({name:m[2].replace(/ (icon|logo)$/,""),logo:m[1].replaceAll("&amp;","&")}));
      assert.deepEqual(entries,originalLogos,"Technology inventory must preserve original README logos");
      await page.goto(base+"/brajesh31-dev/#home",{waitUntil:"domcontentloaded"});
      const header=page.locator("[data-site-header=shared]");
      await header.evaluate(el=>el.dataset.expertisePersistence="verified");
      await page.getByRole("link",{name:/Explore full technical expertise/}).click();
      const expertise=page.locator(".electric-expertise");
      await expertise.waitFor({state:"visible"});
      assert.equal(await header.getAttribute("data-expertise-persistence"),"verified");
      assert.deepEqual(await header.locator(".site-nav a").evaluateAll(links=>links.map(a=>a.hash)),views.map(v=>"#"+v));
      assert.equal(await expertise.locator(".te-technology").count(),247);
      assert.equal(await expertise.locator(".te-node").count(),8);
      await expertise.locator(".te-node").filter({hasText:"AI / ML"}).click();
      assert.equal(await expertise.locator(".te-technology").count(),15);
      await expertise.getByRole("button",{name:"Clear filters",exact:true}).click();
      const input=expertise.getByRole("textbox",{name:"Search technologies"});
      await input.fill("Python");
      assert.equal(await expertise.locator(".te-technology").count(),1);
      await expertise.locator(".te-technology").click();
      const details=expertise.getByRole("dialog",{name:"Technology details"});
      await details.waitFor();
      assert.equal(await details.locator("h3").innerText(),"Python");
      assert(await details.locator(".te-evidence-link").count()>0);
      await page.keyboard.press("Escape");
      await details.waitFor({state:"hidden"});
      await expertise.getByRole("button",{name:"Clear filters",exact:true}).click();
      await expertise.getByRole("button",{name:"Documented in projects",exact:true}).click();
      const proofCount=await expertise.locator(".te-technology").count();
      assert(proofCount>0&&proofCount<247);
      assert.equal(await expertise.locator(".te-proof-dot").count(),proofCount);
      await expertise.getByRole("button",{name:"Toggle list layout"}).click();
      assert.equal(await expertise.locator(".te-list").count(),1);
      await expertise.getByRole("button",{name:"Clear filters",exact:true}).click();
      assert.equal(await expertise.locator(".te-technology").count(),247);
      assert.equal(await expertise.locator(".te-proof-tabs button").count(),10);
      for(const art of await expertise.locator(".te-banner img,.te-art img").all()){await art.scrollIntoViewIfNeeded();await art.evaluate(el=>el.decode());}
      const pythonIndex=entries.findIndex(t=>t.name==="Python");
      await page.goto(base+"/brajesh31-dev/#te-tech-"+pythonIndex,{waitUntil:"domcontentloaded"});
      await details.waitFor();
      assert.equal(await details.locator("h3").innerText(),"Python");
      await page.keyboard.press("Escape");
      await page.goto(base+"/brajesh31-dev/#expertise",{waitUntil:"domcontentloaded"});
      await expertise.waitFor({state:"visible"});
      await page.evaluate(()=>window.scrollTo({top:0,behavior:"instant"}));
      assert(!(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+2)),"Technical Expertise horizontal overflow");
      await page.screenshot({path:resolve(output,name+"-electric-expertise.png")});
      report.checks.push({name,electricExpertise:{technologies:247,domains:8,subcategories:26,originalInventory:true,projectEvidence:true,filters:true,inspector:true,sharedHeader:true}});
    }
    // Page 12: engineering studio with locally bundled originals and contextual navigation.
    {
      await page.goto(base+"/brajesh31-dev/#home",{waitUntil:"domcontentloaded"});
      const persistentHeader=page.locator("[data-site-header=shared]");
      await persistentHeader.evaluate(el=>el.dataset.engineeringPersistence="verified");
      await page.getByRole("link",{name:"Explore Engineering in Practice",exact:false}).click();
      const studio=page.locator(".electric-engineering");
      await studio.waitFor({state:"visible"});
      assert.equal(await persistentHeader.getAttribute("data-engineering-persistence"),"verified");
      assert.deepEqual(await persistentHeader.locator(".site-nav a").evaluateAll(links=>links.map(a=>a.hash)),views.map(v=>"#"+v));
      assert.equal(await studio.locator(".epr-stage-buttons button").count(),5);
      assert.equal(await studio.locator(".epr-security-grid button").count(),8);
      assert.equal(await studio.locator(".epr-decision-list button").count(),8);
      assert.equal(await studio.locator(".epr-pipeline button").count(),3);
      assert.equal(await studio.locator(".epr-innovation-steps>div").count(),8);
      assert.equal(await studio.locator(".epr-evidence-card").count(),8);
      const originals=await studio.locator(".epr-art").evaluateAll(async figures=>Promise.all(figures.map(async figure=>{
        const img=figure.querySelector("img");if(!img)throw Error("Missing original: "+figure.dataset.art);img.loading="eager";await img.decode();
        return {path:figure.dataset.art,width:img.naturalWidth,src:img.currentSrc};
      })));
      assert.equal(new Set(originals.map(x=>x.path)).size,13);
      assert(originals.every(x=>x.width>0&&(x.src.startsWith(base+"/brajesh31-dev/")||x.src.startsWith("data:image/"))));
      await studio.locator(".epr-stage-buttons").getByRole("button",{name:/How I secure/}).click();
      assert.equal(await studio.locator(".epr-studio-side h3").innerText(),"How I secure");
      await studio.getByRole("link",{name:/Open blueprint/}).click();
      await page.waitForFunction(()=>location.hash==="#epr-security");
      await studio.locator(".epr-security-grid").getByRole("button",{name:/Incident response/}).click();
      assert.equal(await studio.locator(".epr-security-detail h3").innerText(),"Incident response");
      await studio.locator(".epr-pipeline").getByRole("button",{name:/Release & GitOps/}).click();
      assert.equal(await studio.locator(".epr-pipeline-detail h3").innerText(),"Release & GitOps");
      await studio.locator(".epr-decision-list").getByRole("button",{name:/Maintainability/}).click();
      assert.equal(await studio.locator(".epr-decision-detail h3").innerText(),"Maintainability");
      await studio.locator(".epr-filters").getByRole("button",{name:"Quality",exact:true}).click();
      assert.equal(await studio.locator(".epr-evidence-card").count(),2);
      await studio.getByRole("button",{name:"Reset",exact:true}).click();
      await studio.getByRole("textbox",{name:"Search engineering evidence"}).fill("registry-verified");
      assert.equal(await studio.locator(".epr-evidence-card").count(),1);
      await studio.getByRole("button",{name:"Reset",exact:true}).click();
      const image=studio.locator("#epr-design .epr-art img");
      const originalSrc=await image.getAttribute("src");
      await page.locator(".site-header button[aria-pressed]").click();
      assert.notEqual(await image.getAttribute("src"),originalSrc);
      await image.evaluate(img=>img.decode());
      await page.locator(".site-header button[aria-pressed]").click();
      await page.getByRole("button",{name:"Search and command palette"}).click();
      const engineeringSearch=page.getByRole("dialog",{name:"Search Developer Universe"});
      await engineeringSearch.getByRole("textbox",{name:"Search sections, projects and technologies"}).fill("How I Make Decisions");
      await engineeringSearch.locator('a[href="#epr-decisions"]').click();
      await page.waitForFunction(()=>location.hash==="#epr-decisions");
      await page.goto(base+"/brajesh31-dev/#engineering-practice",{waitUntil:"domcontentloaded"});
      await studio.waitFor({state:"visible"});
      await page.evaluate(()=>window.scrollTo({top:0,behavior:"instant"}));
      assert(!(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+2)),"Engineering Studio horizontal overflow");
      assert(await studio.locator("h1").evaluate(el=>el.scrollWidth<=el.clientWidth+2),"Engineering heading overflow");
      await page.screenshot({path:resolve(output,name+"-electric-engineering.png")});
      report.checks.push({name,electricEngineering:{originalArtwork:13,disciplines:5,evidenceCategories:8,securityPrinciples:8,decisionCriteria:8,interactiveStages:true,filters:true,globalSearch:true,sharedHeader:true,motion:true}});
    }
    // Page 14: canonical data, package reporting windows, repository and release filters.
    {
      const headerData=JSON.parse(await readFile(resolve(root,"profile-system/data/analytics/status/header-snapshot.json"),"utf8")).sources;
      const inventory=JSON.parse(await readFile(resolve(root,"profile-system/data/public/project-universe.json"),"utf8"));
      const repos=inventory.repositories.filter(r=>r.visibility==="public"&&!r.archived&&!r.disabled&&!r.fork);
      const releaseData=JSON.parse(await readFile(resolve(root,"profile-system/data/analytics/status/engineering-snapshot.json"),"utf8")).releases.data??[];
      await page.goto(base+"/brajesh31-dev/#home",{waitUntil:"domcontentloaded"});
      const header=page.locator("[data-site-header=shared]");
      await header.evaluate(el=>el.dataset.openSourcePersistence="verified");
      await page.getByRole("link",{name:/Explore open-source ecosystem/}).click();
      const os=page.locator(".electric-open-source");
      await os.waitFor({state:"visible"});
      assert.equal(await header.getAttribute("data-open-source-persistence"),"verified");
      assert.deepEqual(await header.locator(".site-nav a").evaluateAll(links=>links.map(a=>a.hash)),views.map(v=>"#"+v));
      assert.equal(await os.locator(".os-repo").count(),repos.length);
      assert.equal(await os.locator(".os-release").count(),releaseData.length);
      const packages=headerData.registry.data?.packages??[];
      if(packages.length)assert.equal(await os.locator(".os-code code").innerText(),"npm install "+packages[0].name);
      if(headerData.downloads.data){
        for(const days of [7,90,30]){
          await os.getByRole("button",{name:days+" days",exact:true}).click();
          assert.equal(await os.locator(".os-download-number").innerText(),headerData.downloads.data.totals[String(days)].toLocaleString("en-US"));
          assert.equal(await os.locator(".os-chart button").count(),headerData.downloads.data.daily.slice(-days).length);
        }
        await os.locator(".os-chart button").last().click();
        assert.equal(await os.locator(".os-chart button").last().getAttribute("aria-pressed"),"true");
      }
      if(repos.length){
        const repo=repos[0];
        await os.getByRole("textbox",{name:"Search public repositories"}).fill(repo.name);
        assert(await os.locator(".os-repo").filter({has:page.getByRole("heading",{name:repo.name,exact:true})}).count());
        await os.getByRole("button",{name:"Clear filters",exact:true}).click();
        const lang=repo.language||"Unclassified";
        await os.locator("#os-repos").getByRole("button",{name:lang,exact:true}).click();
        assert.equal(await os.locator(".os-repo").count(),repos.filter(r=>(r.language||"Unclassified")===lang).length);
        await os.getByRole("button",{name:"Clear filters",exact:true}).click();
        await os.getByRole("button",{name:"Toggle repository list layout"}).click();
        assert.equal(await os.locator(".os-repo-grid.os-list").count(),1);
      }
      for(const [label,predicate] of [["Prerelease",r=>r.prerelease],["Stable",r=>!r.prerelease],["All releases",()=>true]]){
        await os.getByRole("button",{name:label,exact:true}).click();
        assert.equal(await os.locator(".os-release").count(),releaseData.filter(predicate).length);
      }
      assert.equal(await os.locator(".os-art img").count(),6);
      for(const img of await os.locator(".os-art img").all()){await img.scrollIntoViewIfNeeded();await img.evaluate(el=>el.decode());}
      if(repos.length){
        const id="os-repo-"+repos[0].name.toLowerCase();
        await page.goto(base+"/brajesh31-dev/#"+id,{waitUntil:"domcontentloaded"});
        await os.locator("#"+id).waitFor({state:"visible"});
      }
      await page.goto(base+"/brajesh31-dev/#open-source",{waitUntil:"domcontentloaded"});
      await os.waitFor({state:"visible"});
      await page.evaluate(()=>window.scrollTo({top:0,behavior:"instant"}));
      assert(!(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+2)),"Open-source ecosystem horizontal overflow");
      await page.screenshot({path:resolve(output,name+"-electric-open-source.png")});
      report.checks.push({name,electricOpenSource:{repositories:repos.length,releases:releaseData.length,packages:packages.length,canonicalData:true,downloadWindows:true,filters:true,sharedHeader:true,originalArtwork:6}});
    }
    // Page 16: locally bundled research illustrations, shared domain state and module inspector.
    {
      await page.goto(base+"/brajesh31-dev/#research-observatory",{waitUntil:"domcontentloaded"});
      const observatory=page.locator(".electric-research");
      await observatory.waitFor({state:"visible"});
      assert.deepEqual(await page.locator(".site-nav a").evaluateAll(links=>links.map(a=>a.hash)),views.map(v=>"#"+v));
      assert.equal(await observatory.locator(".ar-module").count(),7);
      assert.equal(await observatory.locator(".ar-frontiers article").count(),5);
      assert.equal(await observatory.locator(".ar-specs article").count(),2);
      const artSet=new Set();
      for(const label of ["Foundation models","Speech intelligence","Efficient AI","Research frontier"]){
        await observatory.getByRole("group",{name:"Research domains",exact:true}).getByRole("button",{name:label,exact:true}).click();
        assert.equal(await observatory.locator(".ar-labside h3").innerText(),label);
        const figure=observatory.locator(".ar-architecture-stage .ar-art");
        artSet.add(await figure.getAttribute("data-art"));
        assert.equal(await observatory.getByRole("group",{name:"Research architecture gallery",exact:true}).getByRole("button",{name:label,exact:true}).getAttribute("aria-pressed"),"true");
        assert(await figure.locator("img").evaluate(async img=>{img.loading="eager";await img.decode();return img.naturalWidth>0}));
      }
      for(const figure of await observatory.locator(".ar-art").all()){
        artSet.add(await figure.getAttribute("data-art"));
        assert(await figure.locator("img").evaluate(async img=>{img.loading="eager";await img.decode();return img.naturalWidth>0}));
      }
      assert.equal(artSet.size,5);
      await observatory.getByRole("group",{name:"Filter research modules"}).getByRole("button",{name:"Speech intelligence",exact:true}).click();
      assert.equal(await observatory.locator(".ar-module").count(),2);
      await observatory.getByRole("button",{name:"Reset",exact:true}).click();
      await observatory.getByRole("textbox",{name:"Search research modules"}).fill("Whisper");
      assert.equal(await observatory.locator(".ar-module").count(),1);
      await observatory.getByRole("button",{name:"Inspect Whisper",exact:true}).click();
      const moduleDialog=observatory.locator(".ar-dialog");
      await moduleDialog.waitFor({state:"visible"});
      assert.equal(await moduleDialog.locator("h3").innerText(),"Whisper");
      await moduleDialog.getByRole("button",{name:"Close research module"}).click();
      await moduleDialog.waitFor({state:"hidden"});
      await observatory.getByRole("button",{name:"Reset",exact:true}).click();
      await observatory.getByRole("group",{name:"Research methods",exact:true}).getByRole("button",{name:"Speech recognition",exact:true}).click();
      assert.equal(await observatory.locator(".ar-process strong").last().innerText(),"Transcript");
      const img=observatory.locator(".ar-architecture-stage img");
      const before=await img.getAttribute("src");
      await page.locator(".site-header button[aria-pressed]").click();
      assert.notEqual(await img.getAttribute("src"),before);
      await img.evaluate(el=>el.decode());
      await page.locator(".site-header button[aria-pressed]").click();
      await page.getByRole("button",{name:"Search and command palette"}).click();
      const researchSearch=page.getByRole("dialog",{name:"Search Developer Universe"});
      await researchSearch.getByRole("textbox",{name:"Search sections, projects and technologies"}).fill("Speculative decoding");
      await researchSearch.locator('a[href="#ar-module-6"]').click();
      await moduleDialog.waitFor({state:"visible"});
      assert.equal(await moduleDialog.locator("h3").innerText(),"Speculative decoding");
      await moduleDialog.getByRole("button",{name:"Close research module"}).click();
      await page.goto(base+"/brajesh31-dev/#research-observatory",{waitUntil:"domcontentloaded"});
      await observatory.waitFor({state:"visible"});
      await page.evaluate(()=>window.scrollTo({top:0,behavior:"instant"}));
      assert(!(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+2)),"Research observatory horizontal overflow");
      assert(await observatory.locator("h1").evaluate(el=>el.scrollWidth<=el.clientWidth+2),"Research heading overflow");
      await page.screenshot({path:resolve(output,name+"-electric-research.png")});
      report.checks.push({name,electricResearch:{researchModules:7,frontiers:5,originalArtwork:5,domainExplorer:true,filters:true,moduleInspector:true,methods:true,globalSearch:true,motion:true,sharedHeader:true}});
    }
    // Page 15: original animated environments, recent-only tracks and canonical language bytes.
    {
      const inventory=JSON.parse(await readFile(resolve(root,"profile-system/data/public/project-universe.json"),"utf8"));
      const repos=inventory.repositories.filter(r=>r.visibility==="public"&&!r.archived&&!r.disabled&&!r.fork).sort((a,b)=>b.createdAt.localeCompare(a.createdAt)||b.name.localeCompare(a.name));
      const languageTotals=new Map();
      for(const r of repos)for(const [l,n] of Object.entries(r.languages??{}))if(typeof n==="number"&&n>0)languageTotals.set(l,(languageTotals.get(l)??0)+n);
      await page.goto(base+"/brajesh31-dev/#home",{waitUntil:"domcontentloaded"});
      const header=page.locator("[data-site-header=shared]");
      await header.evaluate(el=>el.dataset.repositoryPersistence="verified");
      await page.getByRole("link",{name:"Open repository universe ↗",exact:true}).click();
      const ru=page.locator(".electric-repository");
      await ru.waitFor({state:"visible"});
      assert.equal(await header.getAttribute("data-repository-persistence"),"verified");
      assert.deepEqual(await header.locator(".site-nav a").evaluateAll(links=>links.map(a=>a.hash)),views.map(v=>"#"+v));
      assert.deepEqual(await ru.locator(".ru-metric-grid strong").allTextContents(),[String(repos.length),String(languageTotals.size),"7"]);
      assert.equal(await ru.locator(".ru-directory button").count(),7);
      for(const label of ["Galaxy","Solar System","Mixtape","Constellation","Launch Timeline","Metro Map","Project Map"]){
        await ru.getByRole("group",{name:"Repository universe environments"}).getByRole("button",{name:label,exact:true}).click();
        const img=ru.locator(".ru-cockpit img");
        await img.waitFor();
        await img.evaluate(el=>el.decode());
      }
      assert.equal(await ru.locator(".ru-language").count(),languageTotals.size);
      assert.equal(await ru.locator(".ru-launch button").count(),Math.min(6,repos.length));
      assert.deepEqual(await ru.locator(".ru-tracks strong").allTextContents(),repos.slice(0,10).map(r=>r.name));
      if(repos.length>1){
        await ru.getByRole("button",{name:"Next repository track",exact:true}).click();
        assert.equal(await ru.locator(".ru-mixtape h3").innerText(),repos[1].name);
        await ru.getByRole("button",{name:"Previous repository track",exact:true}).click();
        assert.equal(await ru.locator(".ru-mixtape h3").innerText(),repos[0].name);
      }
      assert.equal(await ru.locator(".ru-row").count(),repos.length);
      if(repos.length){
        await ru.getByRole("textbox",{name:"Search repositories",exact:true}).fill(repos[0].name);
        await ru.locator("#ru-repo-"+repos[0].id).click();
        const inspector=ru.getByRole("dialog",{name:"Repository details"});
        await inspector.waitFor();
        assert.equal(await inspector.locator("h3").innerText(),repos[0].name);
        await page.keyboard.press("Escape");
        await inspector.waitFor({state:"hidden"});
        await ru.getByRole("button",{name:"Clear filters",exact:true}).click();
        assert.equal(await ru.locator(".ru-row").count(),repos.length);
      }
      await page.goto(base+"/brajesh31-dev/#ru-scene-metro",{waitUntil:"domcontentloaded"});
      await ru.getByRole("group",{name:"Repository universe environments"}).getByRole("button",{name:"Metro Map",exact:true}).waitFor();
      assert.equal(await ru.getByRole("group",{name:"Repository universe environments"}).getByRole("button",{name:"Metro Map",exact:true}).getAttribute("aria-pressed"),"true");
      await page.goto(base+"/brajesh31-dev/#repository-universe",{waitUntil:"domcontentloaded"});
      await ru.waitFor({state:"visible"});
      await page.evaluate(()=>window.scrollTo({top:0,behavior:"instant"}));
      assert(!(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+2)),"Repository Universe horizontal overflow");
      await page.screenshot({path:resolve(output,name+"-electric-repository-universe.png")});
      report.checks.push({name,electricRepositoryUniverse:{environments:7,repositories:repos.length,languages:languageTotals.size,canonicalData:true,recentTracks:true,inspector:true,sharedHeader:true}});
    }
    // Page 18: original event records, trophy gallery, event inspector and workbench.
    {
      const dataset=JSON.parse(await readFile(resolve(root,"profile-system/data/public/achievements.json"),"utf8"));
      const events=dataset.events.filter(e=>e.publicationStatus==="publish");
      const awards=events.filter(e=>e.achievementType==="award");
      const participations=events.filter(e=>e.achievementType==="participation");
      const winners=awards.filter(e=>["win","track-win"].includes(e.awardCategory));
      await page.goto(base+"/brajesh31-dev/#museum",{waitUntil:"domcontentloaded"});
      const shared=page.locator("[data-site-header=shared]");
      await shared.evaluate(el=>el.dataset.hackathonPersistence="verified");
      await page.getByRole("link",{name:/Explore Hackathon Hall of Fame/}).click();
      const arena=page.locator(".electric-hackathons");
      await arena.waitFor({state:"visible"});
      assert.equal(await shared.getAttribute("data-hackathon-persistence"),"verified");
      assert.deepEqual(await shared.locator(".site-nav a").evaluateAll(links=>links.map(a=>a.hash)),views.map(v=>"#"+v));
      assert.deepEqual(await arena.locator(".hf-metrics strong").allTextContents(),[events.length,awards.length,winners.length,participations.length].map(n=>String(n).padStart(2,"0")));
      assert.equal(await arena.locator(".hf-award-card").count(),awards.length);
      assert.equal(await arena.locator(".hf-event-row").count(),events.length);
      assert.equal(await arena.locator(".hf-experience-grid article").count(),participations.length);
      assert.equal(await arena.locator(".hf-barrow").count(),4);
      if(awards.length>1){
        const title=await arena.locator(".hf-arena-copy h3").innerText();
        await arena.getByRole("button",{name:"Next award",exact:true}).click();
        assert.notEqual(await arena.locator(".hf-arena-copy h3").innerText(),title);
        await arena.getByRole("button",{name:"Previous award",exact:true}).click();
        assert.equal(await arena.locator(".hf-arena-copy h3").innerText(),title);
      }
      await arena.getByRole("group",{name:"Filter hackathon events"}).getByRole("button",{name:"Wins",exact:true}).click();
      assert.equal(await arena.locator(".hf-event-row").count(),winners.length);
      await arena.getByRole("group",{name:"Filter hackathon events"}).getByRole("button",{name:"Participation",exact:true}).click();
      assert.equal(await arena.locator(".hf-event-row").count(),participations.length);
      await arena.getByRole("button",{name:"Reset",exact:true}).click();
      const event=events.find(e=>e.event.includes("NASA"))??events[0];
      await arena.getByRole("textbox",{name:"Search hackathon events"}).fill(event.event);
      assert.equal(await arena.locator(".hf-event-row").count(),1);
      await arena.locator(".hf-event-row").click();
      const inspector=arena.locator(".hf-dialog");
      await inspector.waitFor({state:"visible"});
      assert.equal(await inspector.locator("h3").innerText(),event.event);
      await inspector.getByRole("button",{name:"Close event",exact:true}).click();
      await inspector.waitFor({state:"hidden"});
      await arena.getByRole("button",{name:"Reset",exact:true}).click();
      const original=arena.locator(".hf-art img");
      await original.evaluate(async img=>{img.loading="eager";await img.decode()});
      const originalSrc=await original.getAttribute("src");
      await page.locator(".site-header button[aria-pressed]").click();
      assert.notEqual(await original.getAttribute("src"),originalSrc);
      await original.evaluate(img=>img.decode());
      await page.locator(".site-header button[aria-pressed]").click();
      await arena.getByRole("group",{name:"Hackathon workbench stages"}).getByRole("button",{name:/Present/}).click();
      assert.equal(await arena.locator(".hf-process-detail h3").innerText(),"Present");
      await page.getByRole("button",{name:"Search and command palette"}).click();
      const search=page.getByRole("dialog",{name:"Search Developer Universe"});
      await search.getByRole("textbox",{name:"Search sections, projects and technologies"}).fill(event.event);
      await search.locator('a[href="#hf-event-'+events.indexOf(event)+'"]').click();
      await inspector.waitFor({state:"visible"});
      assert.equal(await inspector.locator("h3").innerText(),event.event);
      await inspector.getByRole("button",{name:"Close event",exact:true}).click();
      await page.goto(base+"/brajesh31-dev/#hackathon-hall-of-fame",{waitUntil:"domcontentloaded"});
      await arena.waitFor({state:"visible"});
      await page.evaluate(()=>window.scrollTo({top:0,behavior:"instant"}));
      assert(!(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+2)),"Hall of Fame horizontal overflow");
      assert(await arena.locator("h1").evaluate(el=>el.scrollWidth<=el.clientWidth+2),"Hall of Fame heading overflow");
      await page.screenshot({path:resolve(output,name+"-electric-hackathons.png")});
      report.checks.push({name,electricHackathons:{events:events.length,awards:awards.length,winners:winners.length,participations:participations.length,originalArtwork:true,carousel:true,filters:true,inspector:true,workbench:true,globalSearch:true,sharedHeader:true,motion:true}});
    }
    // Page 17: original publication covers, reading desk, filters and contextual navigation.
    {
      await page.goto(base+"/brajesh31-dev/#home",{waitUntil:"domcontentloaded"});
      const header=page.locator("[data-site-header=shared]");
      await header.evaluate(el=>el.dataset.publicationPersistence="verified");
      await page.getByRole("link",{name:"Open Publication Library ↗",exact:true}).click();
      const pl=page.locator(".electric-publications");
      await pl.waitFor({state:"visible"});
      assert.equal(await header.getAttribute("data-publication-persistence"),"verified");
      assert.deepEqual(await header.locator(".site-nav a").evaluateAll(links=>links.map(a=>a.hash)),views.map(v=>"#"+v));
      assert.equal(await pl.locator(".pl-book").count(),5);
      assert.equal(await pl.locator(".pl-volume").count(),5);
      assert.equal(await pl.locator(".pl-topics button").count(),5);
      assert.equal(await pl.locator(".pl-year-row").count(),5);
      const artworks=await pl.locator(".pl-books img,#pl-archive img").evaluateAll(async imgs=>Promise.all(imgs.map(async img=>{img.loading="eager";await img.decode();return img.naturalWidth;})));
      assert.equal(artworks.length,7);
      assert(artworks.every(w=>w>0));
      await pl.getByRole("button",{name:"Elsevier",exact:true}).click();
      assert.equal(await pl.locator(".pl-volume").count(),1);
      await pl.getByRole("button",{name:"Clear filters",exact:true}).click();
      await pl.getByRole("button",{name:"2025",exact:true}).click();
      assert.equal(await pl.locator(".pl-volume").count(),2);
      await pl.getByRole("button",{name:"Clear filters",exact:true}).click();
      await pl.getByRole("textbox",{name:"Search research references"}).fill("solar energy");
      assert.equal(await pl.locator(".pl-volume").count(),1);
      await pl.locator(".pl-volume").getByRole("button",{name:"Inspect volume ↗"}).click();
      const reader=pl.getByRole("dialog",{name:"Research reference viewer"});
      await reader.waitFor();
      assert.match(await reader.locator("h3").innerText(),/solar energy/i);
      await reader.getByRole("button",{name:"Next volume",exact:true}).click();
      assert.match(await reader.locator("h3").innerText(),/inorganic chemical reaction/i);
      await page.keyboard.press("Escape");
      await reader.waitFor({state:"hidden"});
      await pl.getByRole("button",{name:"Clear filters",exact:true}).click();
      const bookmark=pl.locator("#pl-volume-0 .pl-save");
      if(await bookmark.getAttribute("aria-pressed")!=="true")await bookmark.click();
      assert.equal(await pl.locator(".pl-reading-row").count(),1);
      await pl.getByRole("button",{name:"Toggle list layout"}).click();
      assert.equal(await pl.locator(".pl-catalog.pl-list").count(),1);
      await page.goto(base+"/brajesh31-dev/#knowledge",{waitUntil:"domcontentloaded"});
      await page.goto(base+"/brajesh31-dev/#publication-library",{waitUntil:"domcontentloaded"});
      await pl.waitFor();
      assert.equal(await pl.locator(".pl-reading-row").count(),1);
      await pl.getByRole("button",{name:"Remove saved reference 01"}).click();
      assert.equal(await pl.locator(".pl-reading-row").count(),0);
      await page.getByRole("button",{name:"Search and command palette"}).click();
      const search=page.getByRole("dialog",{name:"Search Developer Universe"});
      await search.getByRole("textbox",{name:"Search sections, projects and technologies"}).fill("inorganic chemical reaction");
      await search.locator('a[href="#pl-volume-4"]').click();
      await reader.waitFor();
      assert.match(await reader.locator("h3").innerText(),/inorganic chemical reaction/i);
      await page.keyboard.press("Escape");
      await reader.waitFor({state:"hidden"});
      await page.goto(base+"/brajesh31-dev/#publication-library",{waitUntil:"domcontentloaded"});
      await pl.waitFor();
      await page.evaluate(()=>window.scrollTo({top:0,behavior:"instant"}));
      assert(!(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+2)),"Publication Library horizontal overflow");
      await page.screenshot({path:resolve(output,name+"-electric-publications.png")});
      report.checks.push({name,electricPublications:{references:5,originalArtwork:7,filters:true,readingDesk:true,sessionPersistence:true,volumeViewer:true,globalSearch:true,sharedHeader:true}});
    }
    // Page 19: local gameplay, original arcade exhibits and persistent navigation.
    {
      await page.goto(base+"/brajesh31-dev/#home",{waitUntil:"domcontentloaded"});
      const header=page.locator("[data-site-header=shared]");
      await header.evaluate(el=>el.dataset.arcadePersistence="verified");
      await page.getByRole("link",{name:"Open Developer Arcade ↗",exact:true}).click();
      const arcade=page.locator(".electric-arcade");
      await arcade.waitFor();
      assert.equal(await header.getAttribute("data-arcade-persistence"),"verified");
      assert.deepEqual(await header.locator(".site-nav a").evaluateAll(links=>links.map(a=>a.hash)),views.map(v=>"#"+v));
      const console=arcade.locator(".da-console");
      const status=console.locator("[data-arcade-status]");
      assert.equal(await status.innerText(),"Ready");
      await console.getByRole("button",{name:"Start ▶",exact:true}).click();
      assert.equal(await status.innerText(),"Playing");
      await console.getByRole("button",{name:"Pause Ⅱ",exact:true}).click();
      assert.equal(await status.innerText(),"Paused");
      await console.getByRole("button",{name:"Resume ▶",exact:true}).click();
      await console.getByRole("button",{name:"Reset ↻",exact:true}).click();
      assert.equal(await status.innerText(),"Ready");
      const games=arcade.getByRole("group",{name:"Playable games",exact:true});
      await games.getByRole("button",{name:"Breakout",exact:true}).click();
      await console.getByRole("button",{name:"Start ▶",exact:true}).click();
      await console.getByRole("button",{name:"Left",exact:true}).click();
      await console.getByRole("button",{name:"Pause Ⅱ",exact:true}).click();
      assert.equal(await status.innerText(),"Paused");
      await games.getByRole("button",{name:"Minesweeper",exact:true}).click();
      const mines=console.getByRole("group",{name:"Minesweeper board",exact:true});
      assert.equal(await mines.locator("button").count(),64);
      await console.getByRole("button",{name:"Start ▶",exact:true}).click();
      await mines.locator("button").first().click();
      assert.notEqual(await status.innerText(),"Game over");
      assert(Number(await console.locator("[data-arcade-score]").innerText())>0);
      if(await status.innerText()==="Playing"){
        await console.getByRole("button",{name:"Flag mode ⚑",exact:true}).click();
        const hidden=mines.getByRole("button",{name:/unrevealed/}).first();
        await hidden.click();
        assert.equal(await mines.locator(".flagged").count(),1);
        await mines.locator(".flagged").click();
        assert.equal(await mines.locator(".flagged").count(),0);
      }
      await console.getByRole("button",{name:"Reset ↻",exact:true}).click();
      assert.equal(await mines.locator(".opened,.flagged").count(),0);
      const exhibits=arcade.getByRole("group",{name:"Original arcade exhibits",exact:true});
      for(const label of ["Snake","Pacman","Space Shooter","Breakout","Minesweeper"]){
        await exhibits.getByRole("button",{name:label,exact:true}).click();
        const art=arcade.locator("#da-exhibits .da-art");
        if(label==="Space Shooter"&&await arcade.evaluate(el=>el.classList.contains("e-paused"))){
          assert.match(await art.innerText(),/motion is paused/);
        }else{
          const img=art.locator("img");
          await img.scrollIntoViewIfNeeded();
          await img.evaluate(el=>el.decode());
        }
      }
      const tetris=arcade.locator("#da-tetris img");
      await tetris.scrollIntoViewIfNeeded();
      await tetris.evaluate(el=>el.decode());
      assert.equal(await arcade.getByRole("link",{name:"Play official Tetris ↗",exact:true}).getAttribute("href"),"https://play.tetris.com/play-now");
      await arcade.getByRole("button",{name:"Reset local records",exact:true}).click();
      assert.deepEqual(await arcade.locator(".da-score-row span:last-child").allTextContents(),["0 pts","0 pts","0 wins"]);
      await page.goto(base+"/brajesh31-dev/#da-game-snake",{waitUntil:"domcontentloaded"});
      await games.getByRole("button",{name:"Snake",exact:true}).waitFor();
      assert.equal(await games.getByRole("button",{name:"Snake",exact:true}).getAttribute("aria-pressed"),"true");
      await page.goto(base+"/brajesh31-dev/#developer-arcade",{waitUntil:"domcontentloaded"});
      await arcade.waitFor();
      await page.evaluate(()=>window.scrollTo({top:0,behavior:"instant"}));
      assert(!(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+2)),"Developer Arcade horizontal overflow");
      await page.screenshot({path:resolve(output,name+"-electric-arcade.png")});
      report.checks.push({name,electricArcade:{playableGames:3,originalArtwork:6,gameLifecycle:true,firstCellSafe:true,flagging:true,localRecords:true,sharedHeader:true}});
    }
    // Page 21: exploration radar, shared research topics and canonical recent activity.
    {
      const inventory=JSON.parse(await readFile(resolve(root,"profile-system/data/public/project-universe.json"),"utf8"));
      const recent=inventory.repositories.filter(r=>r.visibility==="public"&&!r.archived&&!r.disabled&&!r.fork&&r.pushedAt).sort((a,b)=>b.pushedAt.localeCompare(a.pushedAt)||a.name.localeCompare(b.name)).slice(0,6);
      await page.goto(base+"/brajesh31-dev/#home",{waitUntil:"domcontentloaded"});
      const header=page.locator("[data-site-header=shared]");
      await header.evaluate(el=>el.dataset.exploringPersistence="verified");
      await page.getByRole("link",{name:"Open Currently Exploring ↗",exact:true}).click();
      const ce=page.locator(".electric-exploring");
      await ce.waitFor();
      assert.equal(await header.getAttribute("data-exploring-persistence"),"verified");
      assert.deepEqual(await header.locator(".site-nav a").evaluateAll(links=>links.map(a=>a.hash)),views.map(v=>"#"+v));
      assert.equal(await ce.locator(".ce-focuscard").count(),4);
      const domains=ce.getByRole("group",{name:"Exploration radar domains"});
      for(const [label,title] of [["Agent systems","Intelligent Agents"],["AI efficiency","Efficient AI Systems"],["Engineering","Software Engineering"],["Creative technology","Creative Developer Experiences"]]){
        await domains.getByRole("button",{name:label,exact:true}).click();
        assert.equal(await ce.locator(".ce-inspector h3").innerText(),title);
      }
      assert.equal(await ce.locator(".ce-frontier").count(),5);
      const first=ce.locator("#ce-frontier-0 button");
      await first.click();
      assert.equal(await first.getAttribute("aria-expanded"),"true");
      assert.match(await ce.locator("#ce-f-body-0").innerText(),/Suggested investigation/);
      await first.click();
      assert.equal(await first.getAttribute("aria-expanded"),"false");
      assert.deepEqual(await ce.locator(".ce-feedrow strong").allTextContents(),recent.map(r=>r.name));
      if(recent.length){
        await ce.getByRole("textbox",{name:"Search recent repositories"}).fill(recent[0].name);
        assert(await ce.locator(".ce-feedrow strong").allTextContents().then(names=>names.includes(recent[0].name)));
        await ce.getByRole("button",{name:"Clear filters",exact:true}).click();
        const lang=recent[0].language||"Unclassified";
        await ce.getByRole("group",{name:"Recent repository languages"}).getByRole("button",{name:lang,exact:true}).click();
        assert.equal(await ce.locator(".ce-feedrow").count(),recent.filter(r=>(r.language||"Unclassified")===lang).length);
        await ce.getByRole("button",{name:"Clear filters",exact:true}).click();
      }
      const img=ce.locator(".ce-art img");
      await img.scrollIntoViewIfNeeded();
      await img.evaluate(el=>el.decode());
      await page.goto(base+"/brajesh31-dev/#ce-frontier-2",{waitUntil:"domcontentloaded"});
      await ce.locator("#ce-f-body-2").waitFor({state:"visible"});
      await page.goto(base+"/brajesh31-dev/#currently-exploring",{waitUntil:"domcontentloaded"});
      await ce.waitFor();
      await page.evaluate(()=>window.scrollTo({top:0,behavior:"instant"}));
      assert(!(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+2)),"Currently Exploring horizontal overflow");
      await page.screenshot({path:resolve(output,name+"-electric-exploring.png")});
      report.checks.push({name,electricExploring:{interests:4,frontiers:5,recentRepositories:recent.length,canonicalData:true,radar:true,filters:true,originalArtwork:true,sharedHeader:true}});
    }
    // Supplementary pages use the same main route catalog, not extra navbar entries.
    // Page 23: canonical Bharat XR case study, local artwork and shared navigation.
    {
      await page.goto(base+"/brajesh31-dev/flagship-projects/bharat-xr-platform/",{waitUntil:"domcontentloaded"});
      const bx=page.locator(".bharat-case");
      await bx.waitFor();
      assert.equal(await page.locator(".static-nav a").count(),10);
      assert.equal(await bx.locator(".case-node").count(),3);
      await bx.locator(".case-node").nth(1).click();
      assert.equal(await bx.locator("#case-node-title").innerText(),"AR / VR");
      await bx.locator("#bx-highlights summary").first().click();
      assert.equal(await bx.locator("#bx-highlights details[open]").count(),1);
      for(const kind of ["exhibition","technical-view","marker"]){
        await bx.locator('[data-case-art="'+kind+'"]').click();
        const img=bx.locator("#case-art");
        await img.scrollIntoViewIfNeeded();
        await img.evaluate(el=>el.decode());
        assert((await img.getAttribute("src")).includes(kind+"-"));
      }
      await page.locator("#case-theme").click();
      await bx.locator("#case-art").evaluate(el=>el.decode());
      await page.locator("#case-motion").click();
      await bx.locator("#case-art").evaluate(el=>el.decode());
      assert.equal(await bx.locator(".bx-directory a").count(),10);
      assert(!(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+2)),"Bharat XR horizontal overflow");
      await page.evaluate(()=>window.scrollTo(0,0));
      await page.screenshot({path:resolve(output,name+"-bharat-xr-case.png")});
      report.checks.push({name,bharatXRCase:{domains:3,originalViews:3,sharedNavigation:true}});
    }
    // Page 25: interactive research demonstrations, canonical metadata and original artwork.
    {
      const url=base+"/brajesh31-dev/flagship-projects/glaucoma-detection/";
      const response=await page.goto(url,{waitUntil:"domcontentloaded"});
      assert.equal(response?.status(),200);
      const gl=page.locator(".glaucoma-case");
      await gl.waitFor();
      assert.equal(await page.locator(".static-nav a").count(),10);
      assert.equal(await gl.locator("[data-case-node]").count(),6);
      await gl.locator("[data-case-node]").nth(3).click();
      assert.match(await gl.locator("#case-node-title").innerText(),/NSGA-II/);
      assert.equal(await gl.locator(".gl-foldrow").count(),5);
      for(let i=0;i<5;i++){
        const round=gl.locator("[data-gl-fold]").nth(i);
        await round.click();
        assert.equal(await round.getAttribute("aria-pressed"),"true");
        assert.equal(await round.locator(".val").count(),1);
        assert.match(await gl.locator("#gl-foldnote").innerText(),new RegExp("subset "+(i+1)));
      }
      for(let i=0;i<3;i++){
        await gl.locator("[data-gl-opt]").nth(i).click();
        assert.equal(await gl.locator(".gl-plot").getAttribute("data-opt"),String(i));
      }
      await gl.locator("#gl-opacity").fill("35");
      assert.equal(await gl.locator("#gl-heat-group").getAttribute("opacity"),"0.35");
      assert.equal(await gl.locator("#gl-opacity-value").innerText(),"35%");
      assert.equal(await gl.locator(".case-tech").count(),6);
      assert.equal(await gl.locator(".gl-directory a").count(),10);
      for(const kind of ["exhibition","technical-view","marker"]){
        await gl.locator('[data-case-art="'+kind+'"]').click();
        const img=gl.locator("#case-art");
        await img.scrollIntoViewIfNeeded();
        await img.evaluate(el=>el.decode());
        assert((await img.getAttribute("src")).includes(kind+"-"));
      }
      await page.locator("#case-theme").click();
      await gl.locator("#case-art").evaluate(el=>el.decode());
      await page.locator("#case-motion").click();
      await gl.locator("#case-art").evaluate(el=>el.decode());
      assert.equal(await gl.locator('input[type="file"]').count(),0);
      assert(!(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+2)),"Glaucoma horizontal overflow");
      await page.evaluate(()=>window.scrollTo(0,0));
      await page.screenshot({path:resolve(output,name+"-glaucoma-case.png")});
      report.checks.push({name,glaucomaCase:{pipelineStages:6,validationFolds:5,optimizationModes:3,overlay:true,originalViews:3,sharedNavigation:true}});
    }
    // Page 27: local campaign studio, API examples, scheduled checks and shared shell.
    {
      const url=base+"/brajesh31-dev/flagship-projects/influencer-sponsor-platform/";
      const response=await page.goto(url,{waitUntil:"domcontentloaded"});
      assert.equal(response?.status(),200);
      const ic=page.locator(".campaign-case");
      await ic.waitFor();
      assert.equal(await page.locator(".static-nav a").count(),10);
      assert.equal(await page.locator('link[rel="canonical"]').getAttribute("href"),"https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/influencer-sponsor-platform/");
      await ic.locator(".ic-request").first().waitFor();
      assert.equal(await ic.locator(".ic-request").count(),3);
      await ic.locator("#ic-create").click();
      assert.equal(await ic.locator(".ic-request").count(),4);
      await ic.locator('[data-ic-role="influencer"]').click();
      assert.equal(await ic.locator("#ic-create").isVisible(),false);
      const newRequest=ic.locator('[data-request-id="4"]');
      await newRequest.getByRole("button",{name:"Accept",exact:true}).click();
      assert.equal(await newRequest.locator(".ic-state").innerText(),"ACCEPTED");
      await ic.locator('[data-request-id="1"]').getByRole("button",{name:"Decline",exact:true}).click();
      await ic.locator('[data-ic-filter="declined"]').click();
      assert.equal(await ic.locator(".ic-request").count(),1);
      await ic.locator('[data-ic-role="sponsor"]').click();
      assert.equal(await ic.locator(".ic-request").count(),4);
      assert.equal(await ic.locator(".ic-request button").count(),0);
      await ic.locator("#ic-run-api").click();
      assert.equal(JSON.parse(await ic.locator("#ic-response-code").innerText()).count,4);
      for(const [op,status] of [["create",201],["update",200]]){
        await ic.locator("#ic-operation").selectOption(op);
        await ic.locator("#ic-run-api").click();
        const result=JSON.parse(await ic.locator("#ic-response-code").innerText());
        assert.equal(result.status,status);
        assert.equal(result.persisted,false);
        assert.equal(await ic.locator(".ic-request").count(),4);
      }
      await ic.locator("#ic-check").click();
      assert.equal(await ic.locator("#ic-scanned").innerText(),"4");
      assert.equal(await ic.locator("#ic-pending").innerText(),"1");
      assert.equal(await ic.locator("#ic-runs").innerText(),"1");
      await ic.locator("#ic-clear-log").click();
      assert.equal(await ic.locator("#ic-runs").innerText(),"0");
      await ic.locator("#ic-reset").click();
      assert.equal(await ic.locator(".ic-request").count(),3);
      assert.equal(await ic.locator("[data-case-node]").count(),5);
      await ic.locator("[data-case-node]").last().click();
      assert.equal(await ic.locator("#case-node-title").innerText(),"Scheduled checks");
      assert.equal(await ic.locator(".case-tech").count(),6);
      assert.equal(await ic.locator(".ic-directory a").count(),10);
      for(const kind of ["exhibition","technical-view","marker"]){
        await ic.locator('[data-case-art="'+kind+'"]').click();
        const img=ic.locator("#case-art");
        await img.scrollIntoViewIfNeeded();
        await img.evaluate(el=>el.decode());
        assert((await img.getAttribute("src")).includes(kind+"-"));
      }
      await page.locator("#case-theme").click();
      await ic.locator("#case-art").evaluate(el=>el.decode());
      await page.locator("#case-motion").click();
      await ic.locator("#case-art").evaluate(el=>el.decode());
      await page.locator("#case-search-open").click();
      await page.locator("#case-query").fill("Campaign Platform — REST API explorer");
      assert.equal(await page.locator("#case-search li:not([hidden])").count(),1);
      await page.locator("#case-search-close").click();
      assert(!(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+2)),"Campaign studio horizontal overflow");
      await page.evaluate(()=>window.scrollTo(0,0));
      await page.screenshot({path:resolve(output,name+"-campaign-case.png")});
      report.checks.push({name,campaignCase:{roles:2,requestLifecycle:true,apiExamples:3,scheduler:true,workflowStages:5,originalViews:3,sharedNavigation:true}});
    }
    // Page 29: local student/admin workflow, original artwork and persistent navigation.
    {
      const response=await page.goto(base+"/brajesh31-dev/flagship-projects/bharatxr-ambassador-portal/",{waitUntil:"domcontentloaded"});
      assert.equal(response?.status(),200);
      const amb=page.locator(".ambassador-case");
      await amb.waitFor();
      assert.equal(await page.locator(".static-nav a").count(),10);
      assert.equal(await page.locator('link[rel="canonical"]').getAttribute("href"),"https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/bharatxr-ambassador-portal/");
      const tab=id=>amb.locator('[data-amb-tab="'+id+'"]');
      const role=id=>amb.locator('[data-amb-role="'+id+'"]');
      const task=amb.locator('[data-task-id="1"]');
      await tab("onboarding").click();
      await amb.getByRole("button",{name:"Complete demo onboarding",exact:true}).click();
      assert.match(await amb.locator("#amb-content").innerText(),/completed/i);
      await tab("tasks").click();
      await task.getByRole("button",{name:"Submit example proof",exact:true}).click();
      assert.match(await task.locator(".amb-state").innerText(),/submitted/i);
      await role("admin").click();
      await tab("tasks").click();
      await task.getByRole("button",{name:"Request revision",exact:true}).click();
      assert.match(await task.locator(".amb-state").innerText(),/revision/i);
      await role("student").click();
      await tab("tasks").click();
      await task.getByRole("button",{name:"Resubmit example proof",exact:true}).click();
      await role("admin").click();
      await tab("tasks").click();
      await task.getByRole("button",{name:"Approve",exact:true}).click();
      assert.match(await task.locator(".amb-state").innerText(),/approved/i);
      await role("student").click();
      await tab("chapters").click();
      await amb.getByRole("button",{name:"Join demo chapter",exact:true}).click();
      await tab("events").click();
      await amb.getByRole("button",{name:"Register for demo",exact:true}).click();
      await role("admin").click();
      await tab("chapters").click();
      assert.match(await amb.locator("#amb-content").innerText(),/1 demo member/i);
      await tab("events").click();
      assert.match(await amb.locator("#amb-content").innerText(),/1 registration/i);
      await tab("finance").click();
      await amb.getByRole("button",{name:"Mark reviewed",exact:true}).click();
      assert.match(await amb.locator(".amb-state").innerText(),/reviewed/i);
      await amb.locator("#amb-reset").click();
      assert.equal(await role("student").getAttribute("aria-pressed"),"true");
      assert.equal(await tab("finance").count(),0);
      await tab("tasks").click();
      assert.match(await task.locator(".amb-state").innerText(),/available/i);
      assert.equal(await amb.locator("[data-case-node]").count(),5);
      await amb.locator("[data-case-node]").nth(3).click();
      assert.equal(await amb.locator("#case-node-title").innerText(),"Administrator review");
      assert.equal(await amb.locator("[data-amb-module]").count(),6);
      await amb.locator('[data-amb-module="finance"]').click();
      assert.equal(await role("admin").getAttribute("aria-pressed"),"true");
      assert.equal(await amb.locator("#amb-dash-title").innerText(),"Finance");
      assert.equal(await amb.locator(".case-tech").count(),6);
      assert.equal(await amb.locator(".amb-directory a").count(),10);
      for(const kind of ["exhibition","technical-view","marker"]){
        await amb.locator('[data-case-art="'+kind+'"]').click();
        const img=amb.locator("#case-art");
        await img.scrollIntoViewIfNeeded();
        await img.evaluate(el=>el.decode());
        assert((await img.getAttribute("src")).includes(kind+"-"));
      }
      await page.locator("#case-theme").click();
      await amb.locator("#case-art").evaluate(el=>el.decode());
      await page.locator("#case-motion").click();
      await amb.locator("#case-art").evaluate(el=>el.decode());
      await page.locator("#case-search-open").click();
      await page.locator("#case-query").fill("Ambassador Portal — Task and proof lifecycle");
      assert.equal(await page.locator("#case-search li:not([hidden])").count(),1);
      await page.locator("#case-search-close").click();
      assert.equal(await amb.locator('input[type="file"]').count(),0);
      assert(!(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+2)),"Ambassador portal horizontal overflow");
      await page.evaluate(()=>window.scrollTo(0,0));
      await page.screenshot({path:resolve(output,name+"-ambassador-case.png")});
      report.checks.push({name,ambassadorCase:{roles:2,onboarding:true,proofReview:true,chapters:true,events:true,finance:true,modules:6,originalViews:3,sharedNavigation:true}});
    }
    // Page 31: synthetic records only, with counter consistency and shared navigation.
    {
      const response=await page.goto(base+"/brajesh31-dev/flagship-projects/self-healing-ids/",{waitUntil:"domcontentloaded"});
      assert.equal(response?.status(),200);
      const ids=page.locator(".ids-case");
      await ids.waitFor();
      assert.equal(await page.locator(".static-nav a").count(),10);
      assert.equal(await page.locator('link[rel="canonical"]').getAttribute("href"),"https://brajesh31-dev.github.io/brajesh31-dev/flagship-projects/self-healing-ids/");
      const counter=async key=>Number(await ids.locator('[data-counter="'+key+'"] strong').innerText());
      await ids.locator("#ids-single").click();
      assert.equal(await counter("processed"),1);
      assert.equal(await counter("normal"),1);
      assert.equal(await counter("actions"),0);
      await ids.locator("#ids-scenario").selectOption("dos");
      await ids.locator("#ids-single").click();
      assert.match(await ids.locator("#ids-decision").innerText(),/Rate-limit/);
      assert.equal(await ids.locator('[data-ids-node="dos"]').getAttribute("data-active"),"true");
      await ids.locator("#ids-batch").click();
      assert.equal(await counter("processed"),52);
      assert.equal(await counter("normal"),31);
      assert.equal(await counter("alert"),21);
      assert.equal(await counter("actions"),21);
      assert.equal(await ids.locator(".ids-packet.normal").count(),30);
      assert.equal(await ids.locator(".ids-packet.alert").count(),20);
      assert.equal(await ids.locator(".ids-logrow").count(),52);
      await ids.locator("#ids-log-filter").selectOption("normal");
      assert.equal(await ids.locator(".ids-logrow").count(),31);
      await ids.locator("#ids-log-filter").selectOption("alert");
      assert.equal(await ids.locator(".ids-logrow").count(),21);
      await ids.locator("#ids-reset").click();
      assert.equal(await counter("processed"),0);
      assert.equal(await ids.locator(".ids-logrow").count(),0);
      await ids.locator('[data-ids-playbook="recon"]').click();
      assert.match(await ids.locator("#ids-decision").innerText(),/Filter source/);
      assert.equal(await counter("actions"),1);
      assert.equal(await ids.locator("[data-case-node]").count(),3);
      await ids.locator("[data-case-node]").nth(1).click();
      assert.match(await ids.locator("#case-node-title").innerText(),/Decision tree/);
      assert.equal(await ids.locator(".case-tech").count(),6);
      assert.equal(await ids.locator(".ids-directory a").count(),10);
      for(const kind of ["exhibition","technical-view","marker"]){
        await ids.locator('[data-case-art="'+kind+'"]').click();
        const img=ids.locator("#case-art");
        await img.scrollIntoViewIfNeeded();
        await img.evaluate(el=>el.decode());
        assert((await img.getAttribute("src")).includes(kind+"-"));
      }
      await page.locator("#case-theme").click();
      await ids.locator("#case-art").evaluate(el=>el.decode());
      await page.locator("#case-motion").click();
      await ids.locator("#case-art").evaluate(el=>el.decode());
      await page.locator("#case-search-open").click();
      await page.locator("#case-query").fill("Self-Healing IDS — Security operations center");
      assert.equal(await page.locator("#case-search li:not([hidden])").count(),1);
      await page.locator("#case-search-close").click();
      assert(!(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+2)),"IDS horizontal overflow");
      await page.evaluate(()=>window.scrollTo(0,0));
      await page.screenshot({path:resolve(output,name+"-ids-case.png")});
      report.checks.push({name,idsCase:{tiers:3,syntheticSequence:50,counters:true,filter:true,playbooks:4,originalViews:3,sharedNavigation:true}});
    }
    // Page 33: the HTML sitemap uses registered routes, not speculative live URLs.
    {
      const response=await page.goto(base+"/brajesh31-dev/sitemap/",{waitUntil:"domcontentloaded"});
      assert.equal(response?.status(),200);
      const sm=page.locator(".sitemap-page");
      await sm.waitFor();
      assert.equal(await page.locator(".static-nav a").count(),10);
      assert.equal(await page.locator('link[rel="canonical"]').getAttribute("href"),"https://brajesh31-dev.github.io/brajesh31-dev/sitemap/");
      const entries=sm.locator("[data-sm-number]");
      assert.equal(await entries.count(),40);
      assert.equal(new Set(await entries.evaluateAll(es=>es.map(e=>e.dataset.smNumber))).size,40);
      for(const [group,n] of [["main",10],["extra",12],["projects",10],["info",8]]){
        await sm.locator('[data-sm-filter="'+group+'"]').click();
        assert.equal(await sm.locator("[data-sm-number]:not([hidden])").count(),n);
      }
      assert.equal(await sm.locator('[data-sm-number="34"] a').getAttribute("href"),"/brajesh31-dev/#website-changelog");
      assert.equal(await sm.locator('[data-sm-number="33"] a').getAttribute("href"),"#sm-top");
      assert.equal(await sm.locator('[data-sm-number="35"] a').getAttribute("href"),"/brajesh31-dev/data-transparency/");
      assert.equal(await sm.locator('[data-sm-number="37"] a').getAttribute("href"),"/brajesh31-dev/privacy-policy/");
      assert.equal(await sm.locator('[data-sm-number="39"] a').getAttribute("href"),"/brajesh31-dev/website-status/");
      await sm.locator("#sm-clear").click();
      await sm.locator("#sm-query").fill("Self-Healing Intrusion Detection");
      assert.equal(await sm.locator("[data-sm-number]:not([hidden])").count(),1);
      assert.match(await sm.locator("[data-sm-number]:not([hidden]) a").getAttribute("href"),/self-healing-ids/);
      await sm.locator("#sm-query").fill("does-not-exist-xyz");
      assert.equal(await sm.locator("[data-sm-number]:not([hidden])").count(),0);
      await sm.locator("#sm-clear").click();
      await sm.locator("#sm-layout").selectOption("cards");
      assert.equal(await sm.locator("#sm-results.cards").count(),1);
      await sm.locator("#sm-sort").selectOption("az");
      const titles=await entries.evaluateAll(es=>es.map(e=>e.dataset.smTitle));
      assert.deepEqual(titles,[...titles].sort((a,b)=>a.localeCompare(b)));
      await sm.locator("#sm-sort").selectOption("number");
      await sm.locator("#sm-layout").selectOption("list");
      await sm.locator("#sm-expand").click();
      assert.equal(await sm.locator(".sm-tree details[open]").count(),4);
      await sm.locator("#sm-collapse").click();
      assert.equal(await sm.locator(".sm-tree details[open]").count(),0);
      await sm.locator("#sm-section-select").selectOption("31");
      assert.equal(await sm.locator("[data-sm-section]:not([hidden])").count(),1);
      assert.equal(await sm.locator('[data-sm-section="31"] a[href$="#ids-lab"]').count(),1);
      await page.locator("#case-theme").click();
      await page.locator("#case-motion").click();
      const xml=await page.request.get(base+"/brajesh31-dev/sitemap.xml");
      assert.equal(xml.status(),200);
      const urls=[...(await xml.text()).matchAll(/<loc>(.*?)<\/loc>/g)].map(m=>m[1]);
      assert(urls.includes("https://brajesh31-dev.github.io/brajesh31-dev/sitemap/"));
      assert(urls.includes("https://brajesh31-dev.github.io/brajesh31-dev/data-transparency/"));
      assert(urls.includes("https://brajesh31-dev.github.io/brajesh31-dev/privacy-policy/"));
      assert(urls.includes("https://brajesh31-dev.github.io/brajesh31-dev/website-status/"));
      assert.equal(new Set(urls).size,urls.length);
      assert(urls.every(url=>!url.includes("#")),"XML must contain canonical documents only");
      assert(!(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+2)),"Sitemap horizontal overflow");
      await page.evaluate(()=>window.scrollTo(0,0));
      await page.screenshot({path:resolve(output,name+"-sitemap.png")});
      report.checks.push({name,sitemap:{plannedPages:40,groups:4,filters:true,sorting:true,sectionLinks:true,xml:true,sharedNavigation:true}});
    }
    // Page 35: source provenance and public record inspection.
    {
      const response=await page.goto(base+"/brajesh31-dev/data-transparency/",{waitUntil:"domcontentloaded"});
      assert.equal(response?.status(),200);
      const dt=page.locator(".transparency-page");
      await dt.waitFor();
      assert.equal(await page.locator(".static-nav a").count(),10);
      const snapshot=JSON.parse(await readFile(resolve(root,"profile-system/data/analytics/status/header-snapshot.json"),"utf8"));
      const sources=Object.values(snapshot.sources);
      const current=sources.filter(s=>s.status==="current").length;
      assert.equal(await dt.locator("[data-source-status]").count(),sources.length);
      await dt.locator('[data-dt-source="current"]').click();
      assert.equal(await dt.locator("[data-source-status]:not([hidden])").count(),current);
      await dt.locator('[data-dt-source="other"]').click();
      assert.equal(await dt.locator("[data-source-status]:not([hidden])").count(),sources.length-current);
      await dt.locator('[data-dt-source="all"]').click();
      await dt.locator('[data-dt-inspect="githubTime"]').click();
      assert.equal(await dt.locator('[data-dt-detail="githubTime"]').isVisible(),true);
      await dt.locator('[data-dt-zone="Asia/Kolkata"]').click();
      assert.match(await dt.locator("[data-dt-time]").first().innerText(),/IST$/);
      await dt.locator('[data-dt-zone="UTC"]').click();
      assert.match(await dt.locator("[data-dt-time]").first().innerText(),/UTC$/);
      await dt.locator('[data-dt-metric="target_not_measured"]').click();
      assert.equal(await dt.locator("[data-metric-status]:not([hidden])").count(),1);
      await dt.locator('[data-dt-metric="unavailable"]').click();
      assert(await dt.locator("[data-metric-status]:not([hidden])").count()>=4);
      await dt.locator("#dt-query").fill("project-performance");
      assert.equal(await dt.locator("[data-dataset-name]:not([hidden])").count(),1);
      await dt.locator("#dt-clear").click();
      assert.equal(await dt.locator("[data-dataset-name]:not([hidden])").count(),await dt.locator("[data-dataset-name]").count());
      assert.equal(await dt.locator("[data-case-node]").count(),6);
      await dt.locator("[data-case-node]").last().click();
      assert.equal(await dt.locator("#case-node-title").innerText(),"Publish");
      await dt.locator('[data-dt-json="3"]').click();
      const data=JSON.parse(await dt.locator('[data-dt-excerpt="3"] pre').innerText());
      assert(data.metrics.every(m=>m.value===null&&m.status==="unavailable"));
      await page.locator("#case-search-open").click();
      await page.locator("#case-query").fill("Data & Transparency — Snapshot inspector");
      assert.equal(await page.locator("#case-search li:not([hidden])").count(),1);
      await page.locator("#case-search-close").click();
      await page.locator("#case-theme").click();
      await page.locator("#case-motion").click();
      assert(!(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+2)),"Transparency horizontal overflow");
      await page.evaluate(()=>window.scrollTo(0,0));
      await page.screenshot({path:resolve(output,name+"-data-transparency.png")});
      report.checks.push({name,dataTransparency:{sourceRegistry:true,provenance:true,timezone:true,publicInventory:true,nullValues:true}});
    }
    // Page 37: confirmed deletion of named keys only, plus policy navigation.
    {
      const response=await page.goto(base+"/brajesh31-dev/privacy-policy/",{waitUntil:"domcontentloaded"});
      assert.equal(response?.status(),200);
      const pv=page.locator(".privacy-page");
      await pv.waitFor();
      assert.equal(await page.locator(".static-nav a").count(),10);
      assert.equal(await page.locator('link[rel="canonical"]').getAttribute("href"),"https://brajesh31-dev.github.io/brajesh31-dev/privacy-policy/");
      const a="brajesh31-arcade-session-records",b="brajesh31-publication-reading-list",sentinel="privacy-test-unrelated";
      await page.evaluate(([a,b,c])=>{sessionStorage.setItem(a,'{"snake":12}');sessionStorage.setItem(b,"[1]");sessionStorage.setItem(c,"retain")},[a,b,sentinel]);
      await pv.locator("#pv-refresh").click();
      assert.match(await pv.locator("#pv-count").innerText(),/2 \/ 2/);
      await pv.locator('[data-pv-clear="'+a+'"]').click();
      await pv.locator("#pv-cancel").click();
      assert.equal(await page.evaluate(k=>sessionStorage.getItem(k),a),'{"snake":12}');
      await pv.locator('[data-pv-clear="'+a+'"]').click();
      await pv.locator("#pv-confirm-clear").click();
      assert.equal(await page.evaluate(k=>sessionStorage.getItem(k),a),null);
      assert.equal(await page.evaluate(k=>sessionStorage.getItem(k),b),"[1]");
      await pv.locator("#pv-clear-all").click();
      await pv.locator("#pv-confirm-clear").click();
      assert.match(await pv.locator("#pv-count").innerText(),/0 \/ 2/);
      assert.equal(await page.evaluate(k=>sessionStorage.getItem(k),b),null);
      assert.equal(await page.evaluate(k=>sessionStorage.getItem(k),sentinel),"retain");
      await page.evaluate(k=>sessionStorage.removeItem(k),sentinel);
      assert.equal(await pv.locator("[data-pv-category]").count(),12);
      await pv.locator('[data-pv-filter="Communication"]').click();
      assert.equal(await pv.locator("[data-pv-category]:not([hidden])").count(),2);
      await pv.locator("#pv-clear-search").click();
      await pv.locator("#pv-query").fill("Cookies and tracking");
      assert.equal(await pv.locator("[data-pv-category]:not([hidden])").count(),1);
      await pv.locator("#pv-clear-search").click();
      await pv.locator("#pv-expand").click();
      assert.equal(await pv.locator(".pv-article[open]").count(),12);
      await pv.locator("#pv-collapse").click();
      assert.equal(await pv.locator(".pv-article[open]").count(),0);
      await page.locator("#case-search-open").click();
      await page.locator("#case-query").fill("Privacy Policy — Privacy control center");
      assert.equal(await page.locator("#case-search li:not([hidden])").count(),1);
      await page.locator("#case-search-close").click();
      await page.locator("#case-theme").click();
      await page.locator("#case-motion").click();
      assert(!(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+2)),"Privacy policy horizontal overflow");
      await page.evaluate(()=>window.scrollTo(0,0));
      await page.screenshot({path:resolve(output,name+"-privacy-policy.png")});
      report.checks.push({name,privacyPolicy:{scopedRemoval:true,cancel:true,unrelatedStorageRetained:true,policySearch:true,sharedNavigation:true}});
    }
    // Page 39: recorded status, filtered history and explicitly requested public refresh.
    {
      const response=await page.goto(base+"/brajesh31-dev/website-status/",{waitUntil:"domcontentloaded"});
      assert.equal(response?.status(),200);
      const ws=page.locator(".status-page");
      await ws.waitFor();
      assert.equal(await page.locator(".static-nav a").count(),10);
      assert.equal(await page.locator('link[rel="canonical"]').getAttribute("href"),"https://brajesh31-dev.github.io/brajesh31-dev/website-status/");
      assert.equal(await ws.locator('a[href="https://wakatime.com/@Brajesh31"]').count(),1);
      assert.equal(await ws.locator("[data-ws-source-state]").count(),8);
      await ws.locator('[data-ws-source="current"]').click();
      assert.equal(await ws.locator('[data-ws-source-state]:not([hidden]):not([data-ws-source-state="current"])').count(),0);
      await ws.locator('[data-ws-source="all"]').click();
      assert.equal(await ws.locator("[data-ws-link-state]").count(),10);
      await ws.locator('[data-ws-link="verified"]').click();
      assert.equal(await ws.locator('[data-ws-link-state]:not([hidden]):not([data-ws-link-state="verified"])').count(),0);
      const endpoint="https://api.github.com/repos/brajesh31-dev/brajesh31-dev/actions/runs?per_page=30";
      await page.route(endpoint,route=>route.fulfill({status:200,contentType:"application/json",body:JSON.stringify({workflow_runs:[{name:"Deploy Developer Universe",html_url:"https://github.com/brajesh31-dev/brajesh31-dev/actions/runs/123",conclusion:"success",updated_at:"2026-12-09T18:49:23Z"},{name:"Audit repository structure",html_url:"https://github.com/brajesh31-dev/brajesh31-dev/actions/runs/124",conclusion:"failure",updated_at:"2026-12-09T18:50:23Z"}]})}));
      await ws.locator("#ws-refresh").click();
      await ws.locator("#ws-refresh-status").getByText("Public sample refreshed.",{exact:false}).waitFor();
      assert.equal(await ws.locator("[data-ws-run]").count(),2);
      await ws.locator('[data-ws-filter="success"]').click();
      assert.equal(await ws.locator("[data-ws-run]").count(),1);
      await ws.locator("#ws-clear").click();
      await ws.locator("#ws-query").fill("Audit");
      assert.equal(await ws.locator("[data-ws-run]").count(),1);
      await ws.locator("#ws-clear").click();
      await ws.locator("#ws-zone").selectOption("UTC");
      assert.match(await ws.locator("#ws-run-detail").innerText(),/UTC/);
      await page.unroute(endpoint);
      await page.route(endpoint,route=>route.fulfill({status:403,body:"rate limited"}));
      await ws.locator("#ws-refresh").click();
      await ws.locator("#ws-refresh-status").getByText("Existing observations retained.",{exact:false}).waitFor();
      assert.equal(await ws.locator("[data-ws-run]").count(),2);
      await page.unroute(endpoint);
      await page.locator("#case-search-open").click();
      await page.locator("#case-query").fill("Website Status — Workflow activity");
      assert.equal(await page.locator("#case-search li:not([hidden])").count(),1);
      await page.locator("#case-search-close").click();
      assert(!(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+2)),"Website status overflow");
      report.checks.push({name,websiteStatus:{history:true,refresh:true,retainedOnFailure:true,sourceFilters:true,timezone:true}});
    }
    for(const path of ["flagship-projects/","flagship-projects/self-healing-ids/","project-universe/"]){
      const response=await page.goto(base+"/brajesh31-dev/"+path,{waitUntil:"domcontentloaded"});
      assert.equal(response?.status(),200,"Supporting page resolves");
      const staticNav=page.locator(".static-site-header nav");
      assert.deepEqual(await staticNav.locator("a").evaluateAll(links=>links.map(a=>new URL(a.href).hash)),views.map(v=>"#"+v));
      if(width<=900){const toggle=page.locator(".static-menu");await toggle.click();}
      await staticNav.locator('a[href$="#world"]').waitFor({state:"visible"});
      await staticNav.locator('a[href$="#world"]').click();
      await page.locator(".electric-world").waitFor({state:"visible"});
      await page.locator('.site-nav a[href="#world"][aria-current="page"]').waitFor({state:"attached"});
    }
    report.checks.push({name,navigation:{mainRoutes:10,sharedHeaderPersistent:true,sectionDeepLinks:true,supplementaryPages:3}});
    await context.close();
  }
  // Inspect SVG documents directly, rather than relying only on image decode.
  // This checks CSS animation state in both preferences; SMIL is checked separately
  // for visible static output on the two hero variants.
  const manifest=JSON.parse(await readFile(resolve(root,"profile-system/ASSET_MANIFEST.json"),"utf8"));
  const animated=manifest.assets.filter(x=>x.animation?.length);
  const motionReport=[];
  for(const preference of ["no-preference","reduce"]){
    const ctx=await browser.newContext({viewport:{width:1200,height:800},reducedMotion:preference});
    const entries=animated.slice();
    const workers=Array.from({length:8},async()=>{
      const p=await ctx.newPage();
      await p.route("**/*",r=>r.request().url().startsWith(base+"/")?r.continue():r.abort());
      while(entries.length){
        const asset=entries.shift();
        await p.goto(base+"/profile-system/"+asset.path,{waitUntil:"load",timeout:15000});
        const measured=await p.evaluate(()=>{
          const all=document.getAnimations();
          return {activeCss:all.filter(a=>a.constructor.name==="CSSAnimation"&&(a.playState==="running"||a.pending)).length,
                  smil:document.querySelectorAll("animate,animateTransform,animateMotion,set").length,
                  reduced:matchMedia("(prefers-reduced-motion: reduce)").matches};
        });
        const entry={path:asset.path,preference,...measured};
        motionReport.push(entry);
        if(preference==="reduce"&&measured.smil){
          const first=await p.screenshot({animations:"allow"});
          await p.waitForTimeout(350);
          const second=await p.screenshot({animations:"allow"});
          entry.smilStaticFrame=first.equals(second);
        }
      }
      await p.close();
    });
    await Promise.all(workers);
    await ctx.close();
  }
  const reducedCss=motionReport.filter(r=>r.preference==="reduce"&&r.activeCss>0);
  const reducedSmil=motionReport.filter(r=>r.preference==="reduce"&&r.smilStaticFrame===false);
  const normalWithoutCss=motionReport.filter(r=>r.preference==="no-preference"&&!r.activeCss&&!r.smil);
  report.motion={declaredAnimatedAssets:animated.length,checks:motionReport.length,
                 reducedCss,reducedSmil,normalWithoutCss};
  await writeFile(resolve(output,"motion-audit.json"),JSON.stringify(motionReport,null,2)+"\n");
  if(reducedCss.length||reducedSmil.length)report.observations.push("Reduced-motion findings require review");
  if(normalWithoutCss.length)report.observations.push("Declared animation without observed running animation requires review");
  // Public GitHub rendering is a distinct availability check, with no authentication.
  const hosted=await browser.newContext({viewport:{width:1440,height:900},colorScheme:"dark"});
  const publicPage=await hosted.newPage();
  try {
    const response=await publicPage.goto("https://github.com/brajesh31-dev",{waitUntil:"domcontentloaded",timeout:30000});
    const original=publicPage.locator('img[alt="Original Octocat Activity GIF"]').first();
    const guide=publicPage.locator('img[alt^="Reading Activity Signals"]').first();
    await original.waitFor({state:"visible",timeout:15000});
    await guide.waitFor({state:"visible",timeout:15000});
    await original.scrollIntoViewIfNeeded();
    const layout=await publicPage.evaluate(async()=>{
      const a=document.querySelector('img[alt="Original Octocat Activity GIF"]');
      const b=document.querySelector('img[alt^="Reading Activity Signals"]');
      await Promise.all([a,b].map(x=>Promise.race([x.decode().catch(()=>{}),new Promise(r=>setTimeout(r,12000))])));
      const x=a.getBoundingClientRect(),y=b.getBoundingClientRect();
      return {loaded:!!(a.naturalWidth&&b.naturalWidth),sideBySide:y.left>=x.right-2&&Math.abs(x.top-y.top)<12,
              widthDifference:Math.abs(x.width-y.width)};
    });
    report.hostedReadme={http:response?.status(),...layout};
    if(!layout.loaded||!layout.sideBySide)report.observations.push("Hosted Octocat row requires review");
    await publicPage.screenshot({path:resolve(output,"hosted-readme-octocat.png")});
  } catch(error){report.hostedReadme={status:"unverified",detail:String(error).slice(0,240)};}
  await hosted.close();
} catch(error){report.errors.push(error.stack||String(error));}
finally{
  if(browser)await browser.close();
  await new Promise(r=>server.close(r));
  await writeFile(resolve(output,"report.json"),JSON.stringify(report,null,2)+"\n");
  console.log(JSON.stringify(report,null,2));
}
if(report.errors.length)process.exitCode=1;

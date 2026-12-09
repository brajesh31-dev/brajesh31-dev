import type { Plugin } from "vite";
import { notFoundPage } from "./site-information/not-found";
import { statusPage, statusSections } from "./site-information/website-status";
import { privacyPage, privacySections } from "./site-information/privacy-policy";
import { transparencyPage, transparencySections } from "./site-information/data-transparency";
import { sitemapPage, sitemapSections } from "./site-information/sitemap";
import { readFileSync } from "node:fs";
import { resolve } from "node:path";
import universe from "../profile-system/data/public/project-universe.json";
import collection from "../profile-system/data/public/flagship-projects.json";
import { mainPages, supplementaryPages } from "./src/navigation";
import { bharatXRCase, bharatXRSections } from "./project-case-studies/bharat-xr-platform";
import { agroTechCase, agroTechSections } from "./project-case-studies/agrotech-ai";
import { glaucomaCase, glaucomaSections } from "./project-case-studies/glaucoma-detection";
import { observabilityCase, observabilitySections } from "./project-case-studies/multi-agent-observability";
import { campaignCase, campaignSections } from "./project-case-studies/influencer-sponsor-platform";
import { arexaCase, arexaSections } from "./project-case-studies/arexa-website";
import { ambassadorCase, ambassadorSections } from "./project-case-studies/bharatxr-ambassador-portal";
import { arCoreCase, arCoreSections } from "./project-case-studies/ar-core-studio";
import { idsCase, idsSections } from "./project-case-studies/self-healing-ids";
import { speechCase, speechSections } from "./project-case-studies/speech-emotion-detection";

const base = "https://brajesh31-dev.github.io/brajesh31-dev/";
const gallery = base + "flagship-projects/";
const notFoundUrl = base + "404.html";
const sitemapUrl = base + "sitemap/";
const transparencyUrl = base + "data-transparency/";
const privacyUrl = base + "privacy-policy/";
const statusUrl = base + "website-status/";
const escape = (value: string) => value.replace(/[&<>"']/g, character =>
  ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[character] ?? character));
const htmlLink = (url: string, label: string) => `<a href="${escape(url)}">${escape(label)}</a>`;
const jsonLd = (value: object) => JSON.stringify(value).replace(/</g, "\\u003c");

const style = `color-scheme:dark light;--bg:#0c0d10;--fg:#f5f6f8;--panel:#15171d;--accent:#90a6ff;background:var(--bg);color:var(--fg);font:16px/1.6 system-ui`;
const css = `:root{${style}} @media(prefers-color-scheme:light){:root{--bg:#f6f8fa;--fg:#1f2328;--panel:#fff;--accent:#0756a0}} main{max-width:56rem;margin:0 auto;padding:2rem 1.25rem 4rem} h1{line-height:1.15} a{color:var(--accent)} section,article{background:var(--panel);padding:1rem 1.25rem;margin-block:1rem;border:1px solid #77818b45;border-radius:.65rem} img{display:block;max-width:100%;height:auto;margin-block:1.25rem} small{letter-spacing:.09em;text-transform:uppercase} nav{display:flex;gap:1rem;flex-wrap:wrap} li{margin-bottom:.35rem} body{margin:0} .static-site-header{position:sticky;top:0;z-index:20;background:var(--bg);border-bottom:1px solid #77818b45} .static-site-header a{text-decoration:none;color:var(--fg)} .static-site-top{max-width:1312px;margin:auto;padding:14px clamp(16px,4vw,64px);display:flex;align-items:center;justify-content:space-between;gap:10px} .static-brand{display:flex;align-items:center;gap:10px;font-weight:800;font-size:19px;letter-spacing:-1px;line-height:1.1} .static-mark{display:grid;place-items:center;background:#4265ff;color:white;width:36px;height:36px;font-size:22px;letter-spacing:-2px} .static-brand small{display:block;font-size:8px;font-weight:500;letter-spacing:1.4px;margin-top:4px} .static-site-header .static-nav{display:grid;grid-template-columns:repeat(10,minmax(0,1fr));gap:0;max-width:1312px;margin:auto;padding-inline:clamp(16px,4vw,64px);border-top:1px solid #77818b45} .static-nav a{text-align:center;font-size:13px;font-weight:600;padding:11px 4px 13px;line-height:1.3;display:flex;align-items:center;justify-content:center;border-bottom:2px solid transparent} .static-nav a:hover,.static-nav a[data-parent=true]{color:var(--accent);border-bottom-color:#4265ff} .static-menu{display:none} .static-site-header .static-contact{background:#3659ed;color:#fff;padding:8px 13px;font-size:12px} .static-site-header .static-nav a:focus-visible,.static-site-header a:focus-visible{outline:2px solid var(--accent);outline-offset:2px} @media(max-width:900px){.static-site-header .static-nav{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));padding-block:8px}.static-site-header details:not([open]) .static-nav{display:none}.static-menu{display:block;padding:9px 20px;cursor:pointer;font-size:13px}.static-nav a{justify-content:flex-start;text-align:left;padding:12px;border-bottom:1px solid #77818b45}} @media(min-width:901px){.static-site-header details:not([open]) .static-nav{display:grid}} @media(max-width:600px){.static-brand{font-size:15px}.static-brand small{font-size:7px;letter-spacing:.5px}.static-mark{width:31px;height:31px;font-size:19px}}`;

function page(title: string, description: string, url: string, schema: object, main: string, enhanced = false) {
  const caseAssets = new URL(base).pathname + "case-assets/";
  const searchEntries = [...mainPages, ...supplementaryPages].map<{label:string;href:string}>(p => ({label:p.title, href:new URL(base).pathname+"#"+p.id})).concat(collection.projects.map(p=>({label:p.name,href:gallery+p.id+"/"})), agroTechSections.map(([id,label])=>({label:"AgroTech AI — "+label,href:gallery+"agrotech-ai/#"+id})), bharatXRSections.map(([id,label])=>({label:"Bharat XR — "+label,href:gallery+"bharat-xr-platform/#"+id})), observabilitySections.map(([id,label])=>({label:"Multi-Agent Observability — "+label,href:gallery+"multi-agent-observability/#"+id})), glaucomaSections.map(([id,label])=>({label:"Glaucoma Detection — "+label,href:gallery+"glaucoma-detection/#"+id})), arexaSections.map(([id,label])=>({label:"Arexa Website — "+label,href:gallery+"arexa-website/#"+id})), campaignSections.map(([id,label])=>({label:"Campaign Platform — "+label,href:gallery+"influencer-sponsor-platform/#"+id})), arCoreSections.map(([id,label])=>({label:"AR Core Studio — "+label,href:gallery+"ar-core-studio/#"+id})), ambassadorSections.map(([id,label])=>({label:"Ambassador Portal — "+label,href:gallery+"bharatxr-ambassador-portal/#"+id})), speechSections.map(([id,label])=>({label:"Speech Emotion Detection — "+label,href:gallery+"speech-emotion-detection/#"+id})), idsSections.map(([id,label])=>({label:"Self-Healing IDS — "+label,href:gallery+"self-healing-ids/#"+id})));
  searchEntries.push({label:"Sitemap",href:sitemapUrl},...sitemapSections.map(([id,label])=>({label:"Sitemap — "+label,href:sitemapUrl+"#"+id})));
  searchEntries.push({label:"Data & Transparency",href:transparencyUrl},...transparencySections.map(([id,label])=>({label:"Data & Transparency — "+label,href:transparencyUrl+"#"+id})));
  searchEntries.push({label:"Privacy Policy",href:privacyUrl},...privacySections.map(([id,label])=>({label:"Privacy Policy — "+label,href:privacyUrl+"#"+id})));
  searchEntries.push({label:"Website Status",href:statusUrl},...statusSections.map(([id,label])=>({label:"Website Status — "+label,href:statusUrl+"#"+id})));
  const isSitemap=url===sitemapUrl, isTransparency=url===transparencyUrl, isPrivacy=url===privacyUrl,isStatus=url===statusUrl;
  const isNotFound=url===notFoundUrl;
  const rootPath=new URL(base).pathname;
  const body=main.replaceAll(`href="${rootPath}sitemap.xml">Sitemap</a>`,`href="${rootPath}sitemap/">Sitemap</a>`);
  return `<!doctype html>
<html lang="en"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${escape(title)}</title>
<meta name="description" content="${escape(description)}">
${isNotFound ? `<meta name="robots" content="noindex, follow">` : `<link rel="canonical" href="${escape(url)}">`}
<meta property="og:type" content="website">
<meta property="og:title" content="${escape(title)}">
<meta property="og:description" content="${escape(description)}">
<meta property="og:url" content="${escape(url)}">
<meta name="twitter:card" content="summary">
<script type="application/ld+json">${jsonLd(schema)}</script>
<style>${css}</style>
${enhanced ? `<link rel="stylesheet" href="${caseAssets}electric-case.css">` : ""}
${isNotFound ? `<link rel="stylesheet" href="${caseAssets}not-found.css">` : ""}
${isSitemap ? `<link rel="stylesheet" href="${caseAssets}sitemap.css">` : ""}
${isTransparency ? `<link rel="stylesheet" href="${caseAssets}data-transparency.css">` : ""}
${isPrivacy ? `<link rel="stylesheet" href="${caseAssets}privacy-policy.css">` : ""}
${isStatus ? `<link rel="stylesheet" href="${caseAssets}website-status.css">` : ""}
${url===gallery+"speech-emotion-detection/" ? `<link rel="stylesheet" href="${caseAssets}speech-emotion.css">` : ""}
${url===gallery+"self-healing-ids/" ? `<link rel="stylesheet" href="${caseAssets}ids.css">` : ""}
${url===gallery+"ar-core-studio/" ? `<link rel="stylesheet" href="${caseAssets}ar-core.css">` : ""}
${url===gallery+"bharatxr-ambassador-portal/" ? `<link rel="stylesheet" href="${caseAssets}ambassador.css">` : ""}
${url===gallery+"arexa-website/" ? `<link rel="stylesheet" href="${caseAssets}arexa.css">` : ""}
${url===gallery+"influencer-sponsor-platform/" ? `<link rel="stylesheet" href="${caseAssets}campaign.css">` : ""}
${url===gallery+"multi-agent-observability/" ? `<link rel="stylesheet" href="${caseAssets}observability.css">` : ""}
${url===gallery+"glaucoma-detection/" ? `<link rel="stylesheet" href="${caseAssets}glaucoma.css">` : ""}
</head><body><header class="static-site-header" data-site-header="shared-static"><div class="static-site-top"><a class="static-brand" href="${escape(new URL(base).pathname + "#home")}"><span class="static-mark">31.</span><span>brajesh.31<small>Developer Universe</small></span></a>${enhanced ? `<div class="case-tools"><button type="button" id="case-search-open" aria-label="Search website">⌕</button><button type="button" id="case-theme" aria-label="Toggle theme">☼</button><button type="button" id="case-motion" aria-label="Pause animations">Ⅱ</button><a class="static-contact" href="${escape(new URL(base).pathname + "#contact-collaboration")}">Connect ↗</a></div>` : `<a class="static-contact" href="${escape(new URL(base).pathname + "#contact-collaboration")}">Connect ↗</a>`}</div><details open><summary class="static-menu">Main navigation</summary><nav class="static-nav" aria-label="Primary navigation">${mainPages.map(p => `<a href="${escape(new URL(base).pathname + "#" + p.id)}" title="${escape(p.title)}"${!isNotFound && !isSitemap && !isTransparency && !isPrivacy && !isStatus && p.id === (url === base + "project-universe/" ? "world" : "projects") ? ' data-parent="true"' : ""}>${escape(p.label)}</a>`).join("")}</nav></details></header><script>const menu=document.querySelector(".static-site-header details");const media=matchMedia("(max-width:900px)");const sync=()=>{menu.open=!media.matches};sync();media.addEventListener("change",sync);</script><main>
${isNotFound ? `<nav aria-label="Breadcrumb">${htmlLink(rootPath+"#home","Home")} ${htmlLink(sitemapUrl,"Sitemap")} <span aria-current="page">Page not found</span></nav>` : isSitemap || isTransparency || isPrivacy || isStatus ? `<nav aria-label="Breadcrumb">${htmlLink(rootPath+"#home","Home")} ${isSitemap?"":htmlLink(sitemapUrl,"Sitemap")} <span aria-current="page">${isSitemap?"Sitemap":isPrivacy?"Privacy Policy":isStatus?"Website Status":"Data &amp; Transparency"}</span></nav>` : `<nav aria-label="Project navigation">${htmlLink(rootPath+"#projects","Developer Universe Projects")} ${htmlLink(new URL(gallery).pathname,"Flagship Projects")} ${htmlLink(sitemapUrl,"Sitemap")}</nav>`}
${body}
</main>${enhanced ? `<dialog class="case-search" id="case-search" aria-labelledby="case-search-title"><h2 id="case-search-title">Search Developer Universe</h2><button type="button" id="case-search-close" aria-label="Close search">×</button><label for="case-query">Search pages, projects and sections</label><input id="case-query" type="search" placeholder="Search…"><p id="case-search-status" role="status"></p><ul>${searchEntries.map(e=>`<li>${htmlLink(e.href,e.label)}</li>`).join("")}</ul></dialog><script src="${caseAssets}electric-case.js" defer></script>` : ""}${url===gallery+"multi-agent-observability/" ? `<script src="${caseAssets}observability.js" defer></script>` : ""}${url===gallery+"glaucoma-detection/" ? `<script src="${caseAssets}glaucoma.js" defer></script>` : ""}${url===gallery+"arexa-website/" ? `<script src="${caseAssets}arexa.js" defer></script>` : ""}${url===gallery+"influencer-sponsor-platform/" ? `<script src="${caseAssets}campaign.js" defer></script>` : ""}${url===gallery+"ar-core-studio/" ? `<script src="${caseAssets}ar-core.js" defer></script>` : ""}${url===gallery+"bharatxr-ambassador-portal/" ? `<script src="${caseAssets}ambassador.js" defer></script>` : ""}${url===gallery+"speech-emotion-detection/" ? `<script src="${caseAssets}speech-emotion.js" defer></script>` : ""}${url===gallery+"self-healing-ids/" ? `<script src="${caseAssets}ids.js" defer></script>` : ""}${isSitemap ? `<script src="${caseAssets}sitemap.js" defer></script>` : ""}${isTransparency ? `<script src="${caseAssets}data-transparency.js" defer></script>` : ""}${isPrivacy ? `<script src="${caseAssets}privacy-policy.js" defer></script>` : ""}${isStatus ? `<script src="${caseAssets}website-status.js" defer></script>` : ""}${isNotFound ? `<script type="module" src="${caseAssets}not-found-controls.js"></script>` : ""}</body></html>\n`;
}

export function flagshipPages(): Plugin {
  return {
    name: "flagship-public-pages",
    generateBundle() {
      // The profile workflow owns this dataset. Static HTML and React both
      // consume it so that tags, project links and copy cannot diverge.
      const person = { "@type": "Person", "@id": collection.portfolio + "#brajesh-kumar",
        name: collection.owner, url: collection.portfolio, sameAs: [collection.github] };
      const records = collection.projects.map(project => ({
        "@type": "CreativeWork", name: project.name, description: project.description,
        about: project.category, url: gallery + project.id + "/",
      }));
      const items = collection.projects.map(project => `<article>
<small>${escape(project.category)}</small><h2>${htmlLink(gallery + project.id + "/", project.name)}</h2>
<p>${escape(project.description)}</p></article>`).join("\n");
      this.emitFile({ type: "asset", fileName: "flagship-projects/index.html",
        source: page("Flagship Projects · Brajesh Kumar", collection.introduction, gallery,
          { "@context": "https://schema.org", "@type": "CollectionPage", name: "Flagship Projects",
            about: person, mainEntity: { "@type": "ItemList", itemListElement: records.map((item, index) =>
              ({ "@type": "ListItem", position: index + 1, item })) } },
          `<h1>Flagship Projects</h1><p>${escape(collection.introduction)}</p>${items}`) });
      for (const file of ["electric-case.css", "electric-case.js", "observability.css", "observability.js", "glaucoma.css", "glaucoma.js", "arexa.css", "arexa.js", "campaign.css", "campaign.js", "ar-core.css", "ar-core.js", "ambassador.css", "ambassador.js", "speech-emotion.css", "speech-emotion.js", "ids.css", "ids.js"]) {
        this.emitFile({type:"asset",fileName:"case-assets/"+file,source:readFileSync(resolve("project-case-studies",file))});
      }
      for (const project of collection.projects) {
        const url = gallery + project.id + "/";
        const enhanced = ["agrotech-ai","bharat-xr-platform","multi-agent-observability","glaucoma-detection","arexa-website","influencer-sponsor-platform","ar-core-studio","bharatxr-ambassador-portal","speech-emotion-detection","self-healing-ids"].includes(project.id);
        if (enhanced) for (const view of ["exhibition","technical-view","marker"]) for (const theme of ["dark","light"]) {
          const svg = readFileSync(resolve("../profile-system/generated/flagship-projects/projects",project.id,view,theme,"visual.svg"),"utf8");
          const name = "flagship-projects/"+project.id+"/artwork/"+view+"-"+theme;
          this.emitFile({type:"asset",fileName:name+".svg",source:svg});
          const still=svg.replace(/<(animate(?:Transform|Motion)?|set)\b[^>]*(?:\/>|>[\s\S]*?<\/\1\s*>)/gi,"").replace(/<\/svg\s*>/i,"<style>*{animation:none!important;transition:none!important}.moving{display:none!important}.still{display:inline!important}</style></svg>");
          this.emitFile({type:"asset",fileName:name+"-still.svg",source:still});
        }
        const list = (items: string[]) => `<ul>${items.map(item => `<li>${escape(item)}</li>`).join("")}</ul>`;
        this.emitFile({ type: "asset", fileName: `flagship-projects/${project.id}/index.html`,
          source: page(project.seoTitle, project.seoDescription, url,
            { "@context": "https://schema.org", "@graph": [person,
              { "@type": "WebPage", url, mainEntity: { "@type": "CreativeWork", name: project.name,
                description: project.description, about: project.category }, about: { "@id": person["@id"] } }] },
            project.id === "self-healing-ids" ? idsCase(project,base) : project.id === "speech-emotion-detection" ? speechCase(project,base) : project.id === "bharatxr-ambassador-portal" ? ambassadorCase(project,base) : project.id === "ar-core-studio" ? arCoreCase(project,base) : project.id === "influencer-sponsor-platform" ? campaignCase(project,base) : project.id === "arexa-website" ? arexaCase(project,base) : project.id === "glaucoma-detection" ? glaucomaCase(project,base) : project.id === "multi-agent-observability" ? observabilityCase(project,base) : project.id === "bharat-xr-platform" ? bharatXRCase(project,base) : enhanced ? agroTechCase(project,base) : `<small>${escape(project.category)}</small><h1>${escape(project.name)}</h1><p>${escape(project.description)}</p>
<img alt="${escape(project.name)} conceptual technical illustration" src="${escape(project.artwork)}" width="620" height="352">
<section><h2>Documented contribution</h2><p>${escape(project.contribution)}</p></section>
<section><h2>Technologies</h2>${list(project.technologies)}<h2>Highlights</h2>${list(project.highlights)}</section>
<p>${htmlLink(project.destination, "Explore Project")} · ${htmlLink(project.atlas, "README Project Atlas")} · ${htmlLink(collection.portfolio, "Portfolio")}</p>`, enhanced) });
      }
      const universeUrl = base + "project-universe/";
      const views = [["constellation", "Project Constellation"], ["launch", "Project Launch Sequence"],
        ["galaxy", "Developer Repo Galaxy"], ["solar", "Developer Solar System"],
        ["metro", "Commit Metro"], ["map", "Project Map"]];
      const universeViews = views.map(([id, title]) => {
        const path = (theme: string) => `project-universe/${id}/${theme}.svg`;
        for (const theme of ["dark", "light"]) {
          this.emitFile({ type: "asset", fileName: path(theme), source: readFileSync(resolve(
            `../profile-system/generated/project-universe/${id}/${theme}/visual.svg`)) });
        }
        return `<section><h2>${escape(title)}</h2><picture><source media="(prefers-color-scheme:light)" srcset="${base + path("light")}"><img alt="${escape(title)}" src="${base + path("dark")}"></picture></section>`;
      }).join("\n");
      const inventory = universe.repositories.filter(repo => !repo.disabled && !repo.archived && !repo.fork);
      const description = "Six animated views of Brajesh Kumar’s public GitHub repositories, languages, and relationships.";
      this.emitFile({ type: "asset", fileName: "project-universe/index.html",
        source: page("My Project Universe · Brajesh Kumar", description, universeUrl,
          { "@context": "https://schema.org", "@type": "CollectionPage", name: "My Project Universe", url: universeUrl,
            about: person, mainEntity: { "@type": "ItemList", itemListElement: inventory.map((repo, index) =>
              ({ "@type": "ListItem", position: index + 1, name: repo.name, url: repo.url })) } },
          `<h1>My Project Universe</h1><p>${description}</p>
<p><a href="${escape(new URL(base).pathname+"#repository-universe")}">Explore the interactive Electric Repository Universe ↗</a></p>\n<p>${universe.eligibleRepositoryCount} eligible repositories · ${universe.eligibleRepositoryStars} stars in scope. GitHub account total: ${universe.publicRepositoryCount} public repositories.</p>
${universeViews}<section><h2>Repository inventory</h2><ul>${inventory.map(repo => `<li>${htmlLink(repo.url, repo.name)} · ${escape(repo.language ?? "Unclassified")} · ${escape(repo.createdAt.slice(0, 10))} · ${repo.stars} stars</li>`).join("")}</ul></section>`) });
      this.emitFile({ type: "asset", fileName: "data/project-universe.json", source: JSON.stringify(universe) + "\n" });
      const urls = [...new Set([base, gallery, universeUrl, sitemapUrl, transparencyUrl, privacyUrl, statusUrl, ...records.map(record => record.url)])];
      for (const file of ["sitemap.css","sitemap.js","data-transparency.css","data-transparency.js","privacy-policy.css","privacy-policy.js","website-status.css","website-status.js", "not-found.css","not-found-controls.js"]) this.emitFile({type:"asset",fileName:"case-assets/"+file,source:readFileSync(resolve("site-information",file))});
      this.emitFile({type:"asset",fileName:"website-status/index.html",source:page("Website Status · Brajesh Kumar","Inspect recorded workflow results, deployments, data integrations and verification boundaries.",statusUrl,{"@context":"https://schema.org","@type":"WebPage",name:"Website Status",url:statusUrl,about:person},statusPage(base),true)});
      this.emitFile({type:"asset",fileName:"privacy-policy/index.html",source:page("Privacy Policy · Brajesh Kumar","Review website privacy practices, session storage controls and external service boundaries.",privacyUrl,{"@context":"https://schema.org","@type":"WebPage",name:"Privacy Policy",url:privacyUrl,about:person},privacyPage(base),true)});
      this.emitFile({type:"asset",fileName:"data-transparency/index.html",source:page("Data & Transparency · Brajesh Kumar","Inspect canonical data sources, collection timestamps, metric provenance and measurement limits.",transparencyUrl,{"@context":"https://schema.org","@type":"WebPage",name:"Data & Transparency",url:transparencyUrl,about:person},transparencyPage(base),true)});
      this.emitFile({type:"asset",fileName:"sitemap/index.html",source:page("Sitemap · Brajesh Kumar","Search the Developer Universe page directory, project case studies and section links.",sitemapUrl,{"@context":"https://schema.org","@type":"CollectionPage",name:"Developer Universe Sitemap",url:sitemapUrl,about:person},sitemapPage(base,urls.length),true)});
      this.emitFile({type:"asset",fileName:"404.html",source:page("Page not found · Brajesh Kumar","Find your way back to the Developer Universe with the navigation recovery centre.",notFoundUrl,{"@context":"https://schema.org","@type":"WebPage",name:"Page not found"},notFoundPage(base,true),true)});
      this.emitFile({ type: "asset", fileName: "sitemap.xml",
        source: `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">${urls.map(url => `<url><loc>${escape(url)}</loc></url>`).join("")}</urlset>\n` });
      this.emitFile({ type: "asset", fileName: "data/flagship-projects.json", source: JSON.stringify(collection) + "\n" });
    },
  };
}

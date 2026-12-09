import { useEffect, useRef, useState } from "react";
import { records as changelogRecords } from "./changelog-data";
import {interests as explorationInterests,frontiers as explorationFrontiers,recentRepositories as explorationRepos} from "./exploration-data";
import { mainPages, homeSections, worldSections, journeySections, projectSections, controlSections, intelligenceSections, rpgSections, museumSections, contributionSections, contributionExhibits, knowledgeSections, supplementaryPages, aboutSections, expertiseSections, engineeringSections, openSourceSections, researchSections, repositorySections, hackathonSections, publicationSections, arcadeSections, loungeSections, contactSections, exploringSections, changelogSections, accessibilitySections, licenseSections, type View, type Theme } from "./navigation";
import {gameCatalog} from "./arcade-engine";
import {arcadeExhibits} from "./ElectricArcade";
import { projects, technologies, journey } from "./data";
import {repositories as openRepositories,packages as openPackages,releases as openReleases,documentation as openDocumentation,repoAnchor,packageAnchor,releaseAnchor} from "./open-source-data";
import {scenes as universeScenes,repositories as universeRepositories,repoAnchor as universeRepoAnchor} from "./repository-universe-data";
import technologyInventory from "./technical-expertise.json";
import badgeInventory from "../../profile-system/data/public/achievement-milestones.json";
import achievementRecords from "../../profile-system/data/public/achievements.json";
import { journalArticles, researchModules, researchFrontiers } from "./knowledge-data";
import {publicationVolumes,publicationAnchor} from "./publication-data";
import { evidence, engineeringDocuments, engineeringDocs } from "./engineering-data";
import "./site-navigation.css";

type SearchItem = { title: string; href: string; keywords: string; group: string };
const base = import.meta.env.BASE_URL;
const catalog: SearchItem[] = [
  ...mainPages.map(p => ({ title: p.title, href: "#" + p.id, keywords: p.label, group: "Main pages" })),
  ...supplementaryPages.map(p=>({title:p.title,href:"#"+p.id,keywords:p.id==="engineering-practice"?"engineering studio design ship secure innovate decision architecture proof of work":p.title,group:"Supplementary pages"})),
  ...arcadeSections.map(([id,title])=>({title,href:"#"+id,keywords:"arcade playable games game controls scores",group:"Developer Arcade sections"})),
  ...gameCatalog.map(g=>({title:g.title,href:"#da-game-"+g.id,keywords:g.description,group:"Playable arcade games"})),
  ...arcadeExhibits.map(a=>({title:a[2],href:"#da-exhibit-"+a[0],keywords:a[3],group:"Arcade artwork"})),
  ...repositorySections.map(([id,title])=>({title,href:"#"+id,keywords:"repository cosmos universe galaxy solar metro constellation mixtape",group:"Repository Universe sections"})),
  ...universeScenes.map(([id,,title,keywords])=>({title,href:"#ru-scene-"+id,keywords,group:"Repository environments"})),
  ...universeRepositories.map(r=>({title:"Inspect "+r.name,href:"#"+universeRepoAnchor(r.id),keywords:(r.description||"")+" "+(r.language||""),group:"Repository inspector"})),
  ...openSourceSections.map(([id,title])=>({title,href:"#"+id,keywords:"open source npm packages repositories release documentation",group:"Open-source sections"})),
  ...openRepositories.map(r=>({title:r.name,href:"#"+repoAnchor(r.name),keywords:(r.description||"")+" "+(r.language||""),group:"Public repositories"})),
  ...openPackages.map((p,i)=>({title:p.name,href:"#"+packageAnchor(i),keywords:"npm package install",group:"Published packages"})),
  ...openReleases.map((r,i)=>({title:r.repository+" "+r.tag,href:"#"+releaseAnchor(i),keywords:r.prerelease?"prerelease":"stable release",group:"Public releases"})),
  ...openDocumentation.map(([title,keywords,href])=>({title,keywords,href,group:"Open-source documentation"})),
  ...engineeringSections.map(([id,title])=>({title,href:"#"+id,keywords:"engineering studio practice architecture delivery security innovation decisions",group:"Engineering Studio sections"})),
  ...evidence.map(([title,,group,description,href])=>({title:"Engineering evidence: "+title,href,keywords:group+" "+description,group:"Engineering evidence"})),
  ...engineeringDocuments.map(([title,description,file])=>({title,href:engineeringDocs+file,keywords:description,group:"Engineering documents"})),
  ...aboutSections.map(([id,title])=>({title,href:"#"+id,keywords:"About Me personal profile",group:"About Me sections"})),
  ...["Explore","Engineer","Create","Evolve"].map((title,i)=>({title:"Mindset: "+title,href:"#ab-principle-"+i,keywords:"engineering philosophy",group:"Engineering mindset"})),
  ...expertiseSections.map(([id,title])=>({title,href:"#"+id,keywords:"technology skills expertise engineering stack",group:"Technical Expertise sections"})),
  ...technologyInventory.domains.map(d=>({title:d.title,href:"#te-domain-"+d.id,keywords:"technology domain",group:"Technology domains"})),
  ...technologyInventory.domains.flatMap(d=>d.groups.flatMap(g=>g.technologies.map(t=>({title:t.name,keywords:d.title+" "+g.title})))).map((t,i)=>({...t,href:"#te-tech-"+i,group:"Technology inventory"})),
  ...homeSections.filter(s => s[0] !== "home").map(([id,title,keywords]) => ({ title, href: "#e-" + id, keywords: id === "skills" ? keywords + " " + technologies.map(t=>t[0]).join(" ") : keywords, group: "Homepage sections" })),
  ...worldSections.map(([id,title]) => ({ title, href: "#" + id, keywords: "developer world", group: "World sections" })),
  ...journeySections.map(([id,title]) => ({ title, href: "#"+id, keywords: "developer journey odyssey", group: "Journey sections" })),
  ...journey.map(([title,description,tools],i) => ({ title, href:"#ej-chapter-"+i, keywords:description+" "+tools.join(" "), group:"Journey chapters" })),
  ...projectSections.map(([id,title]) => ({ title, href: "#" + id, keywords: "flagship projects exhibition", group: "Project exhibition sections" })),
  ...controlSections.map(([id,title]) => ({ title, href: "#"+id, keywords: "BrajeshOS terminal workspace explorer code editor commands help ls pwd whoami architecture delivery", group: "BrajeshOS sections" })),
  ...intelligenceSections.map(([id,title]) => ({ title, href: "#"+id, keywords: "analytics developer intelligence data observatory "+(id==="ei-coding"?"WakaTime commit clock weather":id==="ei-packages"?"npm downloads releases":id==="ei-languages"?"programming languages bytes":""), group: "Intelligence sections" })),
  ...rpgSections.map(([id,title]) => ({ title, href: "#"+id, keywords: "RPG character workshop "+(id==="rg-skills"?"frontend backend AI ML cloud DevOps automation open source":id==="rg-inventory"?"terminal AI systems APIs containers coffee map":id==="rg-quests"?"documented ongoing future lab":""), group: "RPG Zone sections" })),
  ...hackathonSections.map(([id,title])=>({title,href:"#"+id,keywords:"hackathon hall of fame competition awards innovation arena",group:"Hall of Fame sections"})),
  ...museumSections.map(([id,title]) => ({ title, href:"#"+id, keywords:"achievement museum awards badges recognition", group:"Museum sections" })),
  ...badgeInventory.badges.map((b,i) => ({ title:b.alt, href:"#am-badge-"+i, keywords:"original badge artwork", group:"Museum exhibits" })),
  ...achievementRecords.events.filter(e=>e.publicationStatus==="publish").map((e,i)=>({ title:e.event, href:"#hf-event-"+i, keywords:e.result, group:"Hackathon records" })),
  ...contributionSections.map(([id,title])=>({title,href:"#"+id,keywords:"contribution calendar activity landscapes arcade",group:"Contribution sections"})),
  ...contributionExhibits.map(([id,title])=>({title,href:"#cu-exhibit-"+id,keywords:"original contribution artwork",group:"Contribution exhibits"})),
  ...projects.map(p => ({ title:p.title, href:base+"flagship-projects/"+p.id+"/", keywords:p.description+" "+p.technologies.join(" "), group:"Project case studies" })),
  { title:"Full flagship project index", href:base+"flagship-projects/", keywords:"all projects cases", group:"Supporting pages" },
  { title:"Original Repository Universe archive", href:base+"project-universe/", keywords:"galaxy solar metro constellation repository map", group:"Supporting pages" },
  { title:"Website Status", href:base+"website-status/", keywords:"workflow deployment audit uptime operations automation status", group:"Website information" },
  { title:"Privacy Policy", href:base+"privacy-policy/", keywords:"privacy cookies session storage contact information data controls", group:"Website information" },
  { title:"Data & Transparency", href:base+"data-transparency/", keywords:"sources metrics evidence data freshness JSON provenance", group:"Website information" },
  { title:"Sitemap", href:base+"sitemap/", keywords:"navigation directory all pages site map", group:"Website information" },
  { title:"XML sitemap", href:base+"sitemap.xml", keywords:"search engine canonical URLs", group:"Supporting pages" },
  ...journalArticles.map(a=>({title:a.title,href:a.url,keywords:a.category,group:"Engineering articles"})),
  ...researchSections.map(([id,title])=>({title,href:"#"+id,keywords:"AI research observatory models architectures speech optimization",group:"Research observatory sections"})),
  ...researchFrontiers.map(([title,description])=>({title,href:"#ar-frontier",keywords:description,group:"Proposed research directions"})),
  ...knowledgeSections.map(([id,title])=>({title,href:"#"+id,keywords:"journal research knowledge library",group:"Knowledge sections"})),
  ...researchModules.map(([title,description,tags],i)=>({title,href:"#ar-module-"+i,keywords:description+" "+tags.join(" "),group:"Research modules"})),
  ...contactSections.map(([id,title])=>({title,href:"#"+id,keywords:"contact collaboration opportunities jobs research speaking community message professional networking",group:"Contact & Collaboration sections"})),
  ...exploringSections.map(([id,title])=>({title,href:"#"+id,keywords:"currently exploring learning interests research recent activity",group:"Exploration sections"})),
  ...changelogSections.map(([id,title])=>({title,href:"#"+id,keywords:"website changelog updates archive development verification",group:"Changelog sections"})),
  ...accessibilitySections.map(([id,title])=>({title,href:"#"+id,keywords:"accessibility inclusive design keyboard focus reading preferences contrast reduced motion feedback",group:"Accessibility sections"})),
  ...licenseSections.map(([id,title])=>({title,href:"#"+id,keywords:"MIT license copyright attribution reuse rights provenance asset ledger open source",group:"License and attribution sections"})),
  ...changelogRecords.map(r=>({title:r.title,href:"#cl-change-"+r.id,keywords:[r.phase,r.category,r.description].join(" "),group:"Website change records"})),
  ...explorationInterests.map(f=>({title:f[1],href:"#ce-interest-"+f[0],keywords:f[3],group:"Current interests"})),
  ...explorationFrontiers.map(f=>({title:f.title+" — exploration",href:"#ce-frontier-"+f.index,keywords:f.description+" "+f.question,group:"Exploration research directions"})),
  ...explorationRepos.map(r=>({title:r.name+" — recent activity",href:"#ce-repo-"+r.id,keywords:(r.description||"")+" "+(r.language||""),group:"Recent engineering activity"})),
  ...loungeSections.map(([id,title])=>({title,href:"#"+id,keywords:"developer lounge midnight coding studio sanctuary focus timer pomodoro quotes life between commits",group:"Developer Lounge sections"})),
  ...publicationSections.map(([id,title])=>({title,href:"#"+id,keywords:"research publications IEEE Elsevier bibliography reference library",group:"Publication library sections"})),
  ...publicationVolumes.map(v=>({title:v.title,href:"#"+publicationAnchor(v.index),keywords:[v.topic,v.venue,v.year,v.subject].join(" "),group:"Publication references"})),
];

export function SiteHeader({ view, theme, paused, toggleTheme, toggleMotion, navigate }: { view: View; theme: Theme; paused: boolean; toggleTheme: () => void; toggleMotion: () => void; navigate: (hash: string) => void }) {
  const [menu,setMenu]=useState(false);
  const [query,setQuery]=useState("");
  const [progress,setProgress]=useState(0);
  const dialog=useRef<HTMLDialogElement>(null);
  const searchButton=useRef<HTMLButtonElement>(null);
  const input=useRef<HTMLInputElement>(null);
  const header=useRef<HTMLElement>(null);
  const openSearch=()=>{setMenu(false);setQuery("");if(!dialog.current?.open)dialog.current?.showModal();input.current?.focus();};
  const follow=(href:string)=>{setMenu(false);if(dialog.current?.open)dialog.current.close();navigate(href);};
  const results=catalog.filter(item=>(item.title+" "+item.keywords).toLowerCase().includes(query.trim().toLowerCase()));
  const groups=[...new Set(results.map(item=>item.group))];
  useEffect(()=>{
    const measure=()=>setProgress(Math.min(100,Math.max(0,window.scrollY/Math.max(1,document.documentElement.scrollHeight-innerHeight)*100)));
    const key=(event:KeyboardEvent)=>{
      if((event.ctrlKey||event.metaKey)&&event.key.toLowerCase()==="k"){event.preventDefault();openSearch();}
      if(event.key==="Escape"){setMenu(false);}
    };
    const outside=(event:PointerEvent)=>{if(!header.current?.contains(event.target as Node))setMenu(false);};
    window.addEventListener("scroll",measure,{passive:true});window.addEventListener("resize",measure);window.addEventListener("keydown",key);
    document.addEventListener("pointerdown",outside);measure();
    return()=>{window.removeEventListener("scroll",measure);window.removeEventListener("resize",measure);window.removeEventListener("keydown",key);document.removeEventListener("pointerdown",outside);};
  },[]);
  useEffect(()=>{setMenu(false);setProgress(0);},[view]);
  const link=(href:string,event:React.MouseEvent<HTMLAnchorElement>)=>{if(event.metaKey||event.ctrlKey||event.shiftKey||event.altKey)return;if(href.startsWith("#")){event.preventDefault();follow(href);}else if(dialog.current?.open)dialog.current.close();};
  return <header className="site-header e-header" ref={header} data-site-header="shared">
    <a className="site-skip" href="#main-content" onClick={event=>{event.preventDefault();const main=document.querySelector<HTMLElement>(".app main");main?.setAttribute("tabindex","-1");main?.focus({preventScroll:true});main?.scrollIntoView({block:"start"});}}>Skip to content</a>
    <div className="site-wrap site-top">
      <a className="site-brand" href="#home" onClick={event=>link("#home",event)}><span className="site-mark">31.</span><span className="site-name">brajesh.31<small>DEVELOPER UNIVERSE</small></span></a>
      <div className="site-tools">
        <button className="site-tool" ref={searchButton} aria-label="Search and command palette" title="Search (Ctrl+K)" onClick={openSearch}>⌕</button>
        <button className="site-tool" aria-label="Switch theme" title="Switch theme" onClick={toggleTheme}>{theme==="aurora"?"☀":"◐"}</button>
        <button className="site-tool" aria-label={paused?"Resume motion":"Pause motion"} aria-pressed={paused} onClick={toggleMotion}>{paused?"▶":"Ⅱ"}</button>
        <a className="site-tool site-github" href="https://github.com/brajesh31-dev" aria-label="GitHub" target="_blank" rel="noreferrer">GH</a>
        <a className="site-connect" href="#contact-collaboration" onClick={event=>link("#contact-collaboration",event)}>Connect ↗</a>
        <button className="site-tool site-mobile" aria-label="Toggle navigation" aria-expanded={menu} aria-controls="site-main-navigation" onClick={()=>setMenu(!menu)}>☰</button>
      </div>
    </div>
    <div className={"site-nav-wrap"+(menu?" is-open":"")} id="site-main-navigation">
      <nav className="site-wrap site-nav" aria-label="Primary navigation">{mainPages.map(p=><a key={p.id} href={"#"+p.id} title={p.title} aria-current={view===p.id?"page":undefined} onClick={event=>link("#"+p.id,event)}>{p.label}</a>)}</nav>
      {menu&&<div className="site-wrap site-mobile-contact"><a href="#contact-collaboration" onClick={event=>link("#contact-collaboration",event)}>Connect ↗</a></div>}
    </div>
    <div className="site-progress" style={{width:progress+"%"}} aria-hidden="true"/>
    <dialog className="site-dialog" ref={dialog} aria-label="Search Developer Universe" onClose={()=>searchButton.current?.focus()} onClick={event=>{if(event.target===dialog.current)dialog.current.close();}}>
      <div className="site-searchbar"><span aria-hidden="true">⌕</span><input ref={input} aria-label="Search sections, projects and technologies" placeholder="Search pages, sections, projects…" value={query} onChange={event=>setQuery(event.target.value)} onKeyDown={event=>{if(event.key==="Enter"&&results.length){const href=results[0].href;if(href.startsWith("#"))follow(href);else if(href.startsWith("https://")){dialog.current?.close();window.open(href,"_blank","noopener,noreferrer");}else window.location.assign(href);}}}/><button className="site-tool" aria-label="Close search" onClick={()=>dialog.current?.close()}>×</button></div>
      <div className="site-results">{groups.length?groups.map(group=><div key={group}><h3>{group}</h3>{results.filter(item=>item.group===group).map(item=><a key={item.title+item.href} href={item.href} {...(item.href.startsWith("https://")?{target:"_blank",rel:"noreferrer"}:{})} onClick={event=>link(item.href,event)}><span>{item.title}</span><span aria-hidden="true">↗</span></a>)}</div>):<p>No matching content.</p>}</div>
    </dialog>
  </header>;
}

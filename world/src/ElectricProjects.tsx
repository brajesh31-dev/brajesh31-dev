import { useMemo, useRef, useState, type ReactNode } from "react";
import { projects, type Project } from "./data";
import { mainPages, type View } from "./navigation";
import "./electric.css";
import "./electric-projects.css";

const base = import.meta.env.BASE_URL;
const profile = "https://github.com/brajesh31-dev";
const portfolio = "https://brajesh31.com";
const prefix = "../../profile-system/generated/flagship-projects/projects/";
const assets = import.meta.glob("../../profile-system/generated/flagship-projects/projects/*/{exhibition,technical-view}/dark/visual.svg", {eager:true,query:"?url",import:"default"}) as Record<string,string>;
const rawAssets = import.meta.glob("../../profile-system/generated/flagship-projects/projects/*/{exhibition,technical-view}/dark/visual.svg", {eager:true,query:"?raw",import:"default"}) as Record<string,string>;
type Mode = "exhibition" | "technical-view";
const filters = ["All projects","AI & Research","XR & Web","Full-Stack","Security"] as const;
type Filter = typeof filters[number];
const groups: Record<string,Filter> = {
  "bharat-xr-platform":"XR & Web", "agrotech-ai":"AI & Research", "glaucoma-detection":"AI & Research",
  "multi-agent-observability":"AI & Research", "influencer-sponsor-platform":"Full-Stack", "arexa-website":"XR & Web",
  "bharatxr-ambassador-portal":"Full-Stack", "ar-core-studio":"XR & Web", "self-healing-ids":"Security", "speech-emotion-detection":"AI & Research",
};
const caseHref=(p:Project)=>base+"flagship-projects/"+p.id+"/";
const keyFor=(p:Project,mode:Mode)=>prefix+p.id+"/"+mode+"/dark/visual.svg";
const num=(i:number)=>String(i+1).padStart(2,"0");
const staticCache = new Map<string,string>();
function still(key:string):string|undefined {
  const cached=staticCache.get(key);if(cached)return cached;
  const raw=rawAssets[key];if(!raw)return undefined;
  const doc=new DOMParser().parseFromString(raw,"image/svg+xml");
  doc.querySelectorAll("animate,animateTransform,animateMotion,set").forEach(node=>node.remove());
  const style=doc.createElementNS("http://www.w3.org/2000/svg","style");
  style.textContent="*{animation:none!important;transition:none!important}.moving{display:none!important}.still{display:inline!important}";
  doc.documentElement.append(style);
  const value="data:image/svg+xml;charset=utf-8,"+encodeURIComponent(new XMLSerializer().serializeToString(doc));
  staticCache.set(key,value);return value;
}
function Art({project,mode="exhibition",paused,label,lazy=true}:{project:Project;mode?:Mode;paused:boolean;label?:string;lazy?:boolean}){
  const key=keyFor(project,mode);
  const src=useMemo(()=>paused?still(key):assets[key],[key,paused]);
  const [failed,setFailed]=useState<string|undefined>();
  return <div className="ep-art">{src&&failed!==src?<img src={src} alt={project.title+" — original "+(mode==="exhibition"?"exhibition":"technical view")+" artwork"} data-static={paused} loading={lazy?"lazy":"eager"} decoding="async" onError={()=>setFailed(src)}/>:<div className="ep-art-fail">Original artwork unavailable.<br/><a href={caseHref(project)}>Read the project case study ↗</a></div>}{label&&<span className="ep-art-label">{label}</span>}</div>;
}
function Tags({items}:{items:string[]}){return <div className="e-tags">{items.map(t=><span key={t}>{t}</span>)}</div>}
function Section({id,label,index,tone="",children}:{id:string;label:string;index:string;tone?:string;children:ReactNode}){
  return <section id={id} className={"e-section "+tone}><div className="e-wrap"><div className="e-section-label e-mono"><span><b>{index}</b>{label}</span><span>Engineering project atlas</span></div>{children}</div></section>;
}
export function ElectricProjects({paused,go}:{paused:boolean;go:(view:View)=>void}){
  const [featured,setFeatured]=useState(0);
  const [filter,setFilter]=useState<Filter>("All projects");
  const [query,setQuery]=useState("");
  const [mode,setMode]=useState<Mode>("exhibition");
  const [layout,setLayout]=useState<"grid"|"list">("grid");
  const [selected,setSelected]=useState<Project|null>(null);
  const [caseMode,setCaseMode]=useState<Mode>("exhibition");
  const dialog=useRef<HTMLDialogElement>(null);
  const opener=useRef<HTMLElement|null>(null);
  const featuredProject=projects[featured];
  const filtered=projects.filter(p=>(filter==="All projects"||groups[p.id]===filter)&&[p.title,p.category,p.description,...p.technologies,...p.highlights].join(" ").toLowerCase().includes(query.trim().toLowerCase()));
  const security=projects.find(p=>p.id==="self-healing-ids");
  const shift=(delta:number)=>setFeatured(i=>(i+delta+projects.length)%projects.length);
  const open=(p:Project)=>{opener.current=document.activeElement as HTMLElement|null;setSelected(p);setCaseMode("exhibition");if(!dialog.current?.open)dialog.current?.showModal();};
  const jump=(id:string)=>document.getElementById(id)?.scrollIntoView({block:"start",behavior:paused?"auto":"smooth"});
  const local=(id:string,label:string)=> <a href={"#"+id} onClick={e=>{if(e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return;e.preventDefault();jump(id)}}>{label}</a>;
  const artworkCount=projects.reduce((n,p)=>n+Number(Boolean(assets[keyFor(p,"exhibition")]))+Number(Boolean(assets[keyFor(p,"technical-view")])),0);
  return <div className={"electric-home electric-projects"+(paused?" e-paused":"")}>
    <main>
      <section className="ep-hero" id="ep-top"><div className="e-wrap">
        <div className="e-meta e-mono"><span><a href="#home">Home</a> / Flagship Projects</span><span>PAGE / 04</span></div>
        <div className="e-mono e-muted" style={{marginTop:28}}>Brajesh Kumar — The engineering exhibition</div>
        <h1>Ideas made<span>real.</span></h1>
        <div className="ep-hero-copy"><p>{projects.length} engineering projects. From spatial computing and intelligent agents to medical research and autonomous cybersecurity. Discover the systems behind the work.</p><button className="e-button" onClick={()=>jump("ep-catalog")}>Explore all projects ↓</button></div>
        <div className="ep-feature"><Art project={featuredProject} paused={paused} lazy={false} label={"FEATURED EXHIBIT / "+num(featured)}/><div className="ep-feature-caption"><div><span className="ep-category">{featuredProject.category}</span><h3>{featuredProject.title}</h3><button className="e-textlink" onClick={()=>open(featuredProject)}>Explore project case study ↗</button></div><div className="ep-arrows"><button className="e-tool" aria-label="Previous project" onClick={()=>shift(-1)}>←</button><button className="e-tool" aria-label="Next project" onClick={()=>shift(1)}>→</button></div></div></div>
        <div className="e-meta e-mono" style={{marginTop:14}}><span>Original README exhibition</span><span aria-live="polite">{num(featured)} / {projects.length}</span></div>
      </div></section>
      <div className="ep-metrics"><div className="e-wrap ep-metric-grid"><div><strong>{projects.length}</strong><small>Flagship projects</small></div><div><strong>{artworkCount}</strong><small>Original project artworks</small></div><div><strong>{projects.length}</strong><small>Dedicated case studies</small></div></div></div>
      <Section id="ep-catalog" index="01" label="The project catalog">
        <h2>Explore the<br/><em>engineering.</em></h2><p>Browse by engineering domain, search technologies or switch to technical view to inspect the underlying systems.</p>
        <div className="e-tabs" role="group" aria-label="Project categories">{filters.map(f=><button key={f} aria-pressed={filter===f} onClick={()=>setFilter(f)}>{f}</button>)}</div>
        <div className="ep-toolbar"><label className="ep-search"><span aria-hidden="true">⌕</span><input aria-label="Search projects" placeholder="Search projects or technologies…" value={query} onChange={e=>setQuery(e.target.value)}/>{query&&<button className="e-textlink" onClick={()=>setQuery("")}>Clear</button>}</label><div className="ep-arrows" role="group" aria-label="Project layout"><button className="e-tool ep-toggle" aria-label="Gallery layout" aria-pressed={layout==="grid"} onClick={()=>setLayout("grid")}>▦</button><button className="e-tool ep-toggle" aria-label="List layout" aria-pressed={layout==="list"} onClick={()=>setLayout("list")}>☰</button></div></div>
        <div className="ep-results"><span className="e-mono e-muted" aria-live="polite">{filtered.length} project{filtered.length===1?"":"s"} found</span><button className="e-textlink" onClick={()=>setMode(m=>m==="exhibition"?"technical-view":"exhibition")}>{mode==="exhibition"?"Switch to technical view":"Switch to exhibition view"} ↗</button></div>
        <div className={"ep-grid"+(layout==="list"?" is-list":"")}>{filtered.map(p=><article className="ep-card" key={p.id}><button className="ep-art-button" aria-label={"Inspect "+p.title} onClick={()=>open(p)}><Art project={p} mode={mode} paused={paused} label={"EXHIBIT / "+num(projects.indexOf(p))+" · "+(mode==="exhibition"?"EXHIBITION":"TECHNICAL")}/></button><div className="ep-card-copy"><span className="ep-category">{p.category}</span><h3><a href={caseHref(p)}>{p.title}</a></h3><p>{p.description}</p><Tags items={p.technologies.slice(0,4)}/><div className="ep-card-actions"><button className="e-textlink" onClick={()=>open(p)}>Inspect project ↗</button><a className="e-textlink" href={caseHref(p)}>Full case study ↗</a></div></div></article>)}</div>
        {!filtered.length&&<p>No matching projects. Try another category or technology.</p>}
      </Section>
      {security&&<Section id="ep-spotlight" index="02" label="Under the hood" tone="e-paper"><h2>Beyond the<br/><em>interface.</em></h2><p>A closer look at the engineering decisions behind a research prototype.</p><div className="e-split"><Art project={security} mode="technical-view" paused={paused}/><div><span className="ep-category">{security.category}</span><h3 style={{fontSize:"clamp(22px,3vw,36px)",letterSpacing:"-.04em"}}>Autonomous Self-Healing Network Security</h3><p>{security.description}</p><Tags items={security.technologies.slice(0,3)}/><button className="e-button" onClick={()=>{open(security);setCaseMode("technical-view")}}>Explore architecture ↗</button></div></div><div className="ep-pipeline">{["Threat detection","Automated triage","Simulated response"].map((s,i)=><div key={s}><b className="e-mono">Tier {num(i)}</b>{s}</div>)}</div></Section>}
      <Section id="ep-directory" index="03" label="Project directory"><h2>Find your<br/><em>next discovery.</em></h2><div className="ep-directory">{projects.map((p,i)=><a className="ep-directory-row" key={p.id} href={caseHref(p)}><span className="e-mono e-muted">{num(i)}</span><strong>{p.title}</strong><small>{p.category}</small><span className="e-arrow">↗</span></a>)}</div></Section>
      <Section id="ep-open-source" index="04" label="Open-source engineering" tone="e-blue"><h2>Good ideas deserve<br/>to be <em>shared.</em></h2><p>Explore public repositories, experiments, libraries and developer tools beyond the curated exhibition.</p><div className="e-actions"><a className="e-button" style={{background:"#fff",color:"#14244d",borderColor:"#fff"}} href={profile+"?tab=repositories"} target="_blank" rel="noreferrer">Browse GitHub repositories ↗</a><a className="e-button e-outline" href={base+"project-universe/"}>Repository Universe ↗</a></div></Section>
      <Section id="ep-next" index="05" label="Continue exploring"><h2>More than<br/><em>the finished work.</em></h2><div className="ep-related">{([["journey","Developer Journey"],["analytics","Developer Intelligence"],["knowledge","Knowledge & Engineering Journal"]] as [View,string][]).map(([id,title],i)=><a key={id} href={"#"+id} onClick={e=>{if(e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return;e.preventDefault();go(id)}}><span className="e-mono e-muted">{num(i)} / Explore</span><strong>{title}</strong><span className="e-arrow">↗</span></a>)}</div></Section>
    </main>
    <footer className="e-footer"><div className="e-wrap e-footer-inner"><div className="e-section-label e-mono"><span>Brajesh Kumar / Engineering without limits</span><span>Always building.</span></div><h2>Build things<br/>that <span>matter.</span></h2><p className="e-muted">Software, intelligent systems, research and meaningful digital experiences.</p><a className="e-button" href="#e-connect">Let's connect ↗</a><div className="e-footer-grid"><div><strong>Connect</strong><a href={portfolio} target="_blank" rel="noreferrer">Portfolio ↗</a><a href={profile} target="_blank" rel="noreferrer">GitHub ↗</a><a href="https://www.linkedin.com/in/brajesh-kumar-9b58651a8" target="_blank" rel="noreferrer">LinkedIn ↗</a></div><div><strong>Exhibition</strong>{local("ep-catalog","Project exhibition")}{local("ep-spotlight","Architecture spotlight")}{local("ep-directory","Project directory")}<a href={base+"flagship-projects/"}>Full case study index</a></div><div><strong>Universe</strong>{mainPages.filter(p=>p.id!=="projects").map(p=><a key={p.id} href={"#"+p.id}>{p.label}</a>)}</div><div><strong>Elsewhere</strong><a href="https://medium.com/@brajesh31" target="_blank" rel="noreferrer">Medium ↗</a><a href="https://x.com/lord_Brajesh" target="_blank" rel="noreferrer">X ↗</a><a href="https://getaiatlas.com/u/brajesh31-dev" target="_blank" rel="noreferrer">AI Atlas ↗</a><a href="https://www.instagram.com/_brajesh31/" target="_blank" rel="noreferrer">Instagram ↗</a></div></div><div className="e-signature" aria-hidden="true">brajesh<b>.</b>31</div><div className="e-footer-bottom"><span>© Brajesh Kumar</span><span>Electric Signature / Project Exhibition</span>{local("ep-top","Back to top ↑")}</div></div></footer>
    <dialog className="e-dialog ep-case" ref={dialog} aria-label="Project case study" onClose={()=>{setSelected(null);opener.current?.focus()}} onClick={e=>{if(e.target===dialog.current)dialog.current.close()}}>
      <div className="ep-case-head"><span className="e-mono e-muted">Engineering exhibit / Case study</span><button className="e-tool" aria-label="Close project details" onClick={()=>dialog.current?.close()}>×</button></div>
      {selected&&<div className="ep-case-body"><span className="ep-category">{selected.category}</span><h2>{selected.title}</h2><p>{selected.description}</p><div className="e-tabs" role="group" aria-label="Case study artwork"><button aria-pressed={caseMode==="exhibition"} onClick={()=>setCaseMode("exhibition")}>Exhibition</button><button aria-pressed={caseMode==="technical-view"} onClick={()=>setCaseMode("technical-view")}>Technical architecture</button></div><Art project={selected} mode={caseMode} paused={paused} lazy={false}/><h3 style={{marginTop:24}}>Core engineering highlights</h3><div className="ep-highlights">{selected.highlights.map(h=><div key={h}>{h}</div>)}</div><h3>Technology stack</h3><Tags items={selected.technologies}/><div className="e-actions"><a className="e-button" href={caseHref(selected)}>Read full case study ↗</a><a className="e-button e-outline" href={selected.url} target="_blank" rel="noreferrer">Open project destination ↗</a></div></div>}
    </dialog>
  </div>;
}

import {useEffect,useMemo,useRef,useState,type ReactNode} from "react";
import {projects} from "./data";
import {mainPages,type Theme} from "./navigation";
import inventory from "./technical-expertise.json";
import "./electric.css";
import "./electric-expertise.css";

const base=import.meta.env.BASE_URL, profile="https://github.com/brajesh31-dev", repo=profile+"/brajesh31-dev";
const domains=inventory.domains;
const names=["Languages","Frontend","Backend","Data","AI / ML","Cloud","Dev Tools","Emerging"];
const symbols=["</>","◫","⇄","▤","✳","☁","⌘","◇"];
const positions=[[50,12],[79,23],[87,50],[79,77],[50,88],[21,77],[13,50],[21,23]];
const entries=domains.flatMap((d,di)=>d.groups.flatMap(g=>g.technologies.map(t=>({...t,domain:d.title,domainId:d.id,domainIndex:di,category:g.title}))));
const domainCount=(id:string)=>entries.filter(t=>t.domainId===id).length;
const normalize=(n:string)=>n.toLowerCase().trim().replace(/^express\.js$/,"express");
const related=(n:string)=>projects.filter(p=>p.technologies.some(t=>normalize(t)===normalize(n)));
const num=(i:number)=>String(i+1).padStart(2,"0");
const artworks=import.meta.glob(["../../assets/technical-expertise/premium/*.svg","../../assets/technical-expertise/logos/*.svg","../../profile-system/generated/technical-expertise/engineering-stack/*/visual.svg"],{eager:true,query:"?url",import:"default"}) as Record<string,string>;
const raws=import.meta.glob(["../../assets/technical-expertise/premium/*.svg","../../profile-system/generated/technical-expertise/engineering-stack/*/visual.svg"],{eager:true,query:"?raw",import:"default"}) as Record<string,string>;
const cache=new Map<string,string>();
function still(key:string){
  if(cache.has(key))return cache.get(key);
  if(!raws[key])return undefined;
  const doc=new DOMParser().parseFromString(raws[key],"image/svg+xml");
  doc.querySelectorAll("animate,animateTransform,animateMotion,set").forEach(n=>n.remove());
  const style=doc.createElementNS("http://www.w3.org/2000/svg","style");
  style.textContent="*{animation:none!important;transition:none!important}.moving{display:none!important}.still{display:inline!important}";
  doc.documentElement.append(style);
  const src="data:image/svg+xml;charset=utf-8,"+encodeURIComponent(new XMLSerializer().serializeToString(doc));
  cache.set(key,src);return src;
}
function Art({path,title,paused,banner=false}:{path:string;title:string;paused:boolean;banner?:boolean}){
  const key="../../"+path;
  const src=useMemo(()=>paused?still(key):artworks[key],[key,paused]);
  const [failed,setFailed]=useState<string>();
  return <div className={banner?"te-banner":"te-art"}>{src&&failed!==src?<img src={src} alt={title+" — original README artwork"} data-static={paused} loading="lazy" decoding="async" onError={()=>setFailed(src)}/>:<div className="te-fallback"><strong>{title}</strong><a href={repo+"/blob/main/"+path} target="_blank" rel="noreferrer">View original artwork ↗</a></div>}</div>;
}
function Logo({name,logo}:{name:string;logo:string}){
  const src=logo.startsWith("./")?artworks["../../"+logo.slice(2)]:logo;
  const [failed,setFailed]=useState(false);
  return <span className="te-logo" aria-hidden="true"><span>{name.slice(0,3)}</span>{src&&!failed&&<img src={src} alt="" loading="lazy" decoding="async" onError={()=>setFailed(true)}/>}</span>;
}
function Section({id,index,title,tone="",children}:{id:string;index:string;title:string;tone?:string;children:ReactNode}){
  return <section id={id} className={"e-section "+tone}><div className="e-wrap"><div className="e-section-label e-mono"><span><b>{index}</b>{title}</span><span>Engineering technology atlas</span></div>{children}</div></section>;
}
type Technology=typeof entries[number];
export function ElectricExpertise({theme,paused,anchor}:{theme:Theme;paused:boolean;anchor?:string}){
  const [domain,setDomain]=useState(-1),[query,setQuery]=useState(""),[proof,setProof]=useState(false),[list,setList]=useState(false);
  const [project,setProject]=useState(0);
  const [selected,setSelected]=useState<Technology|null>(null);
  const [badgeFailed,setBadgeFailed]=useState(false);
  const dialog=useRef<HTMLDialogElement>(null),opener=useRef<HTMLElement|null>(null);
  const searchRef=useRef<HTMLInputElement>(null);
  const choose=(i:number,scroll=false)=>{setDomain(i);if(scroll){setQuery("");setProof(false);document.getElementById("te-catalog")?.scrollIntoView({block:"start",behavior:paused?"auto":"smooth"})}};
  useEffect(()=>{
    if(anchor?.startsWith("te-domain-")){
      const id=anchor.slice("te-domain-".length),index=domains.findIndex(d=>d.id===id);
      if(index>=0){setDomain(index);setQuery("");setProof(false)}
    }
    if(anchor?.startsWith("te-tech-")){
      const i=Number(anchor.slice("te-tech-".length)),t=entries[i];
      if(t){setDomain(-1);setQuery("");setProof(false);setSelected(t)}
    }
  },[anchor]);
  useEffect(()=>{if(selected&&!dialog.current?.open)dialog.current?.showModal()},[selected]);
  const close=()=>{setSelected(null);opener.current?.focus({preventScroll:true})};
  const q=query.trim().toLowerCase();
  const visible=entries.filter(t=>(domain<0||t.domainIndex===domain)&&(!proof||related(t.name).length>0)&&[t.name,t.category,t.domain].join(" ").toLowerCase().includes(q));
  const p=projects[project];
  return <div className={"electric-home electric-expertise"+(paused?" e-paused":"")}>
  <main>
    <section className="te-hero" id="te-top"><div className="e-wrap">
      <div className="e-meta e-mono"><span><a href="#home">Home</a> / Technical Expertise</span><span>PAGE / 13</span></div>
      <div className="e-mono e-muted" style={{marginTop:28}}>Brajesh Kumar — Premium Technology Exhibition</div>
      <h1>Beyond the<span>technology.</span></h1>
      <div className="te-intro"><p>Languages, frameworks, intelligent systems, infrastructure and engineering tools. Explore the technology ecosystem behind my work and continuous learning.</p><a className="e-button" href="#te-catalog">Explore technology atlas ↘</a></div>
      <div className="te-atlas"><div className="te-atlas-bar e-mono"><span>◈ ENGINEERING TECHNOLOGY ATLAS</span><span>08 CONNECTED DOMAINS</span></div><div className="te-map" role="group" aria-label="Engineering technology domains">
      <svg viewBox="0 0 600 350" preserveAspectRatio="none" aria-hidden="true"><defs><pattern id="te-grid" width="25" height="25" patternUnits="userSpaceOnUse"><path d="M25 0H0V25" stroke="#344969" opacity=".4" fill="none"/></pattern></defs><rect width="600" height="350" fill="url(#te-grid)"/><g fill="none" stroke="#354f82"><ellipse cx="300" cy="175" rx="225" ry="126"/><ellipse cx="300" cy="175" rx="160" ry="85"/>{positions.map(([x,y],i)=><path key={i} d={"M300 175L"+(x*6)+" "+(y*3.5)} strokeWidth="3"/>)}</g><g fill="none" stroke="#90a6ff" strokeWidth="1.5" strokeDasharray="4 7" className="te-flow">{positions.map(([x,y],i)=><path key={i} d={"M300 175L"+(x*6)+" "+(y*3.5)}/>)}</g><ellipse cx="300" cy="175" rx="43" ry="43" fill="#3659ed" stroke="#b5c9ff"/><text x="300" y="171" textAnchor="middle" fill="#fff" fontSize="25" fontWeight="800">31.</text><text x="300" y="190" textAnchor="middle" fill="#dce6ff" fontSize="9" fontFamily="monospace">TECH CORE</text></svg>
      {domains.map((d,i)=><button className="te-node" key={d.id} aria-label={"Explore "+d.title} aria-pressed={domain===i} style={{left:positions[i][0]+"%",top:positions[i][1]+"%"}} onClick={()=>choose(i,true)}><strong aria-hidden="true">{symbols[i]}</strong><small>{names[i]}</small><small>{domainCount(d.id)}</small></button>)}</div><div className="te-atlas-bar e-mono"><span>SELECT A DOMAIN TO EXPLORE</span><span>TECHNOLOGY INVENTORY / NO SKILL RATINGS</span></div></div>
    </div></section>
    <div className="te-metrics"><div className="e-wrap te-metric-grid">{[["Technology logos",entries.length],["Engineering domains",domains.length],["Technology subcategories",domains.reduce((s,d)=>s+d.groups.length,0)]].map(([label,n])=><div key={label}><strong>{n}</strong><small>{label}</small></div>)}</div></div>
    <Section id="te-catalog" index="01" title="The technology exhibition"><h2>Tools for<br/><em>every possibility.</em></h2><p>Search the complete technology inventory, select an engineering domain or inspect individual technologies and their documented project connections.</p>
      <div className="te-toolbar"><label className="te-search"><span aria-hidden="true">⌕</span><input ref={searchRef} aria-label="Search technologies" placeholder="Search Python, React, Docker…" value={query} onChange={e=>setQuery(e.target.value)}/></label><button className="e-tool" aria-label="Toggle list layout" aria-pressed={list} onClick={()=>setList(v=>!v)}>{list?"☰":"▦"}</button></div>
      <div className="e-tabs" role="group" aria-label="Technology domain filters">{["All domains",...names].map((n,i)=><button key={n} aria-pressed={domain===i-1} onClick={()=>choose(i-1)}>{n}</button>)}</div>
      <div className="e-tabs" role="group" aria-label="Project evidence filters"><button aria-pressed={!proof} onClick={()=>setProof(false)}>Full ecosystem</button><button aria-pressed={proof} onClick={()=>setProof(true)}>Documented in projects</button><button onClick={()=>{setDomain(-1);setQuery("");setProof(false);searchRef.current?.focus()}}>Clear filters</button></div>
      <div className="te-resultbar" aria-live="polite"><span>{visible.length} of {entries.length} technologies</span><span>● DOCUMENTED PROJECT CONNECTION</span></div>
      <div className={list?"te-list":""}>{domains.map(d=>{const group=visible.filter(t=>t.domainId===d.id);if(!group.length)return null;return <article key={d.id} className="te-domain"><Art path={d.banner} title={d.title} paused={paused} banner/>{d.groups.map(g=>{const tools=group.filter(t=>t.category===g.title);if(!tools.length)return null;return <div key={g.title}><h3 className="te-subcat">{g.title} · {tools.length}</h3><div className="te-logo-grid">{tools.map(t=><button key={t.name} className="te-technology" aria-label={t.name+(related(t.name).length?" — documented in projects":"")} onClick={e=>{opener.current=e.currentTarget;setSelected(t)}}>{related(t.name).length>0&&<span className="te-proof-dot" aria-hidden="true"/>}<Logo name={t.name} logo={t.logo}/><small>{t.name}</small></button>)}</div></div>})}</article>})}{!visible.length&&<p>No matching technologies. Change the search or filters.</p>}</div>
    </Section>
    <Section id="te-evidence" index="02" title="Technology in practice" tone="e-paper"><h2>Not just tools.<br/><em>Real systems.</em></h2><p>Inspect technologies associated with actual flagship projects. This is project evidence, not an artificial experience score.</p><div className="te-proof-layout"><div className="te-proof-tabs" role="group" aria-label="Project technology stacks">{projects.map((v,i)=><button key={v.id} aria-pressed={i===project} onClick={()=>setProject(i)}>{v.title}<span>↗</span></button>)}</div><div className="te-proof-panel" aria-live="polite"><span className="e-mono e-muted">Project stack / {num(project)}</span><h3>{p.title}</h3><p>Technologies listed in the original flagship project catalog.</p><div className="e-tags">{p.technologies.map(n=><span key={n}>{n}</span>)}</div><a className="e-textlink" href={base+"flagship-projects/"+p.id+"/"}>Explore full case study ↗</a></div></div></Section>
    <Section id="te-stack" index="03" title="Connected engineering stack"><h2>Every layer.<br/>One <em>ecosystem.</em></h2><p>The original six-domain engineering-stack visualization remains available as an architectural overview.</p><Art path={"profile-system/generated/technical-expertise/engineering-stack/"+(theme==="aurora"?"light":"dark")+"/visual.svg"} title="Engineering Stack" paused={paused}/><div className="e-actions" style={{marginTop:20}}><a className="e-button e-outline" href="#analytics">Actual language usage ↗</a></div></Section>
    <Section id="te-atlas" index="04" title="AI Atlas" tone="e-blue"><h2>Intelligence.<br/>In exploration.</h2><p>Discover my AI Atlas profile and the original live badge from the README.</p><Art path="assets/technical-expertise/premium/ai-atlas.svg" title="AI Atlas" paused={paused}/><a className="te-badge" href="https://getaiatlas.com/u/brajesh31-dev" target="_blank" rel="noreferrer">{!badgeFailed&&<img src="https://getaiatlas.com/api/badge/brajesh31-dev" loading="lazy" alt="Official AI Atlas badge" onError={()=>setBadgeFailed(true)}/>}<span>Open official AI Atlas profile ↗</span></a><div className="e-actions" style={{marginTop:20}}><a className="e-button e-outline" href="#e-research">Explore AI Research Observatory ↗</a></div></Section>
    <Section id="te-directory" index="05" title="Technology domain index" tone="e-paper"><h2>Find your<br/><em>next frontier.</em></h2><div className="te-index">{domains.map((d,i)=><button key={d.id} id={"te-domain-"+d.id} onClick={()=>choose(i,true)}><span className="e-mono e-muted">{num(i)}</span><strong>{d.title}</strong><small>{domainCount(d.id)} tools</small><span className="e-arrow">↗</span></button>)}</div></Section>
    <Section id="te-transparency" index="06" title="Technology transparency"><h2>Knowledge grows.<br/><em>Evidence matters.</em></h2><p>The 247-logo exhibition contains the 69 original technologies plus 178 additional selections for learning and exploration. A logo does not imply professional certification, mastery or production experience.</p><p>Project evidence comes from the flagship project catalog. Language usage and repository statistics belong to Developer Intelligence and are not skill proficiency ratings.</p><div className="e-actions"><a className="e-button e-outline" href={repo+"/blob/main/profile-system/documentation/sections/technical-expertise/README.md"} target="_blank" rel="noreferrer">Read source documentation ↗</a></div></Section>
    <Section id="te-next" index="07" title="Continue exploring"><h2>Beyond<br/><em>the stack.</em></h2><div className="te-related">{[["#e-engineering","Engineering in Practice","Engineering"],["#projects","Flagship Project Atlas","Projects"],["#e-open-source","Open-Source Ecosystem","Open source"]].map(([href,title,category])=><a key={title} href={href}><span className="e-mono e-muted">{category}</span><strong>{title}</strong><span className="e-arrow">↗</span></a>)}</div></Section>
  </main>
  <footer className="e-footer"><div className="e-wrap e-footer-inner"><div className="e-section-label e-mono"><span>Brajesh Kumar / Engineering Technology Atlas</span><span>Always building.</span></div><h2>Learn widely.<br/><span>Build deeply.</span></h2><p className="e-muted">Tools change. Curiosity remains.</p><a className="e-button" href="#e-connect">Let's connect ↗</a><div className="e-footer-grid"><div><strong>Connect</strong><a href="https://brajesh31.com" target="_blank" rel="noreferrer">Portfolio ↗</a><a href={profile} target="_blank" rel="noreferrer">GitHub ↗</a><a href="https://www.linkedin.com/in/brajesh31/" target="_blank" rel="noreferrer">LinkedIn ↗</a></div><div><strong>Expertise</strong>{[["te-catalog","Technology inventory"],["te-evidence","Project evidence"],["te-atlas","AI Atlas"],["te-transparency","Data and evidence"]].map(([id,label])=><a key={id} href={"#"+id}>{label}</a>)}</div><div><strong>Universe</strong>{mainPages.map(page=><a key={page.id} href={"#"+page.id}>{page.label}</a>)}</div><div><strong>Elsewhere</strong><a href="https://medium.com/@brajesh31" target="_blank" rel="noreferrer">Medium ↗</a><a href="https://x.com/lord_Brajesh" target="_blank" rel="noreferrer">X ↗</a><a href="https://getaiatlas.com/u/brajesh31-dev" target="_blank" rel="noreferrer">AI Atlas ↗</a><a href="https://www.instagram.com/_brajesh31/" target="_blank" rel="noreferrer">Instagram ↗</a></div></div><div className="e-signature" aria-hidden="true">brajesh<b>.</b>31</div><div className="e-footer-bottom"><span>© Brajesh Kumar</span><span>Electric Signature / Technical Expertise</span><a href={base+"sitemap.xml"}>Sitemap</a><a href="#te-top">Back to top ↑</a></div></div></footer>
  <dialog className="te-dialog" ref={dialog} aria-label="Technology details" onClose={close} onClick={e=>{if(e.target===e.currentTarget)dialog.current?.close()}}><div className="te-dialog-head"><span className="e-mono e-muted">Technology / Details</span><button className="e-tool" aria-label="Close details" autoFocus onClick={()=>dialog.current?.close()}>×</button></div>{selected&&<div className="te-dialog-body"><Logo name={selected.name} logo={selected.logo}/><span className="e-mono e-muted">{selected.domain}</span><h3>{selected.name}</h3><p>{selected.category}</p><h4>Project evidence</h4>{related(selected.name).length?related(selected.name).map(p=><a className="te-evidence-link" key={p.id} href={base+"flagship-projects/"+p.id+"/"}>{p.title} ↗</a>):<p>No matching flagship project is recorded in this catalog. Part of the broader technology inventory.</p>}<p className="e-source">Inventory inclusion is not a proficiency rating.</p></div>}</dialog>
  </div>;
}

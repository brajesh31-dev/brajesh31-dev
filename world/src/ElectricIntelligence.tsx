import wakaConfig from "../../profile-system/config/integrations/wakatime.json";
import { useEffect, useMemo, useState, type ReactNode } from "react";
import { mainPages, intelligenceSections } from "./navigation";
import headerSnapshot from "../../profile-system/data/analytics/status/header-snapshot.json";
import "./electric.css";
import "./electric-intelligence.css";

type Repository = {name:string;url:string;description:string|null;language:string|null;stars:number;forks:number;updatedAt:string};
type PublicData = {generatedAt:string;profile:{publicRepos:number;followers:number;following:number};repositories:Repository[];languages:Record<string,number>};
type Source<T> = {status:string;lastSuccessfulAt:string|null;data:T|null};
type DownloadData = {from:string;to:string;packages:string[];daily:number[];totals:Record<string,number>};
type Snapshot = {sources:{
  github?:Source<{repositories:number;followers:number;stars:number}>;
  graphql?:Source<{total:number;activeDays:number;from:string;to:string}>;
  pullRequests?:Source<{total:number;from:string;to:string}>;
  registry?:Source<{packages:{name:string;evidence:string}[]}>;
  downloads?:Source<DownloadData>;
  wakatime?:Source<unknown>;githubTime?:Source<unknown>;views?:Source<unknown>;
}};
const sources=(headerSnapshot as unknown as Snapshot).sources;
const base=import.meta.env.BASE_URL;
const profile="https://github.com/brajesh31-dev";
const readme=profile+"/brajesh31-dev";
const prefix="../../profile-system/generated/";
const waka=wakaConfig.profileUrl;
const artwork=import.meta.glob([
  "../../profile-system/generated/github-insights/*/dark/visual.svg",
  "../../profile-system/generated/language-analytics/*/dark/visual.svg",
  "../../profile-system/generated/coding-activity/*/dark/visual.svg",
  "../../profile-system/generated/header/dashboards/*/dark/dashboard.svg",
],{eager:true,query:"?url",import:"default"}) as Record<string,string>;
const staticCache=new Map<string,Promise<string>>();
function still(url:string){
  const existing=staticCache.get(url);if(existing)return existing;
  const task=fetch(url).then(r=>{if(!r.ok)throw new Error("Artwork unavailable");return r.text();}).then(raw=>{
    const doc=new DOMParser().parseFromString(raw,"image/svg+xml");
    if(doc.documentElement.localName!=="svg")throw new Error("Invalid SVG");
    doc.querySelectorAll("animate,animateTransform,animateMotion,set").forEach(node=>node.remove());
    const style=doc.createElementNS("http://www.w3.org/2000/svg","style");
    style.textContent="*{animation:none!important;transition:none!important}.moving{display:none!important}.still{display:inline!important}";
    doc.documentElement.append(style);
    return "data:image/svg+xml;charset=utf-8,"+encodeURIComponent(new XMLSerializer().serializeToString(doc));
  }).catch(error=>{staticCache.delete(url);throw error;});
  staticCache.set(url,task);return task;
}
type Visual={title:string;path:string};
const visual=(group:string,id:string,title:string):Visual=>({title,path:group+"/"+id+"/dark/visual.svg"});
const g=(id:string,title:string)=>visual("github-insights",id,title);
const l=(id:string,title:string)=>visual("language-analytics",id,title);
const c=(id:string,title:string)=>visual("coding-activity",id,title);
const dashboard=(id:string,title:string):Visual=>({title,path:"header/dashboards/"+id+"/dark/dashboard.svg"});
const languageVisuals=[l("language-territory","Language Territory"),l("language-spectrum","Language Spectrum"),l("language-timeline","Language Timeline"),l("repository-distribution","Repository Distribution"),l("activity-radar","Activity Radar"),l("latest-projects-matrix","Latest Projects Matrix")];
const activityVisuals=[g("overview","GitHub Overview"),g("rhythm","Contribution Rhythm"),g("pulse","Activity Pulse"),g("breakdown","Contribution Breakdown"),g("chronicle","Chronicle"),g("growth","Growth"),g("summary","Summary"),g("activity-field-guide","Activity Field Guide"),g("fingerprint","Developer Fingerprint")];
const healthVisuals=[g("engineering-health","Repository Engineering Health"),g("freshness","Activity Monitor"),g("workflows","Workflow Insights"),g("open-source","Open Source")];
const impactVisuals=[dashboard("engineering-impact","Engineering Impact"),dashboard("impact-in-production","Impact in Production"),dashboard("project-performance","Project Performance"),g("impact","Developer Impact"),g("milestones","Milestones"),g("release-timeline","Release Timeline"),g("packages","Packages")];
const colors=["#4265ff","#8ca1ff","#5878cd","#4a95aa","#9aaad4","#576c9e","#98bad1","#8791b6","#687ca5","#c3d1ed","#a9badf"];
const fmt=(n:number|null|undefined)=>typeof n==="number"&&Number.isFinite(n)?n.toLocaleString("en-US"):"—";
const utc=(value:string|null|undefined)=>value?value.slice(0,10)+(value.length>10?" "+value.slice(11,16)+" UTC":""):"Unavailable";
const sourceStatus=(s:Source<unknown>|undefined)=>s?.status?.replaceAll("_"," ")||"unavailable";
const safeRepo=(r:Repository)=>typeof r.url==="string"&&r.url.startsWith(profile+"/");
function isPublicData(value:unknown):value is PublicData {
  if(!value||typeof value!=="object")return false;
  const d=value as PublicData;
  return typeof d.generatedAt==="string"&&!!d.profile&&Number.isFinite(d.profile.publicRepos)&&Array.isArray(d.repositories)&&d.repositories.every(r=>typeof r.name==="string"&&safeRepo(r))&&!!d.languages&&typeof d.languages==="object"&&Object.values(d.languages).every(n=>typeof n==="number"&&Number.isFinite(n)&&n>=0);
}
function Section({id,index,label,tag,tone="",children}:{id:string;index:number;label:string;tag:string;tone?:string;children:ReactNode}){
 return <section id={"ei-"+id} className={"e-section "+tone}><div className="e-wrap"><div className="e-section-label e-mono"><span><b>{String(index).padStart(2,"0")}</b>{label}</span><span>{tag}</span></div>{children}</div></section>;
}
function Art({item,paused}:{item:Visual;paused:boolean}){
 const url=artwork[prefix+item.path];
 const [frozen,setFrozen]=useState<{url:string;src:string}>();
 const [failed,setFailed]=useState<string>();
 useEffect(()=>{if(!paused||!url)return;let active=true;still(url).then(src=>{if(active)setFrozen({url,src});}).catch(()=>{if(active)setFailed(url);});return()=>{active=false;};},[url,paused]);
 const src=paused?(frozen?.url===url?frozen?.src:undefined):url;
 return <figure className="ei-art" data-visual={item.path}>{src&&failed!==src&&failed!==url?<img src={src} alt={item.title+" — original README artwork"} data-static={paused} loading="lazy" decoding="async" onError={()=>setFailed(src)}/>:<div className="ei-art-fallback"><strong>{item.title}</strong><p>{paused&&url&&failed!==url?"Preparing static artwork…":"Original artwork unavailable."}</p><a href={readme+"/blob/main/profile-system/generated/"+item.path} target="_blank" rel="noreferrer">View original SVG ↗</a></div>}</figure>;
}
function Gallery({items,paused,note}:{items:Visual[];paused:boolean;note:string}){
 const [active,setActive]=useState(0);const item=items[active];
 return <div className="ei-gallery"><div className="e-tabs" role="group" aria-label="Choose analytics artwork">{items.map((v,i)=><button key={v.path} aria-pressed={active===i} onClick={()=>setActive(i)}>{v.title}</button>)}</div><Art key={item.path} item={item} paused={paused}/><div className="ei-gallery-caption"><div><strong>{item.title}</strong><small>{note}</small></div><a className="e-textlink" href={readme+"/blob/main/profile-system/generated/"+item.path} target="_blank" rel="noreferrer">Original SVG ↗</a></div></div>;
}
function Pair({items,paused,notes=[]}:{items:Visual[];paused:boolean;notes?:string[]}){
 return <div className="ei-pair">{items.map((v,i)=><div key={v.path}><Art item={v} paused={paused}/><h3>{v.title}</h3>{notes[i]&&<p className="ei-small">{notes[i]}</p>}</div>)}</div>;
}
function Downloads(){
 const [range,setRange]=useState(30);
 const [selectedDay,setSelectedDay]=useState<number|null>(null);
 const d=sources.downloads?.data;
 const packages=sources.registry?.data?.packages??[];
 const daily=d?.daily?.slice(-range)??[];
 const max=Math.max(1,...daily);
 const from=d?.to&&daily.length?new Date(new Date(d.to+"T00:00:00Z").getTime()-(daily.length-1)*86400000).toISOString().slice(0,10):"Unavailable";
 const dateAt=(i:number)=>from==="Unavailable"?"Unknown date":new Date(new Date(from+"T00:00:00Z").getTime()+i*86400000).toISOString().slice(0,10);
 const total=d?.totals?.[String(range)];
 const plotted=daily.reduce((a,b)=>a+b,0);
 return <div className="ei-download"><div className="ei-download-main"><span className="e-mono">NPM / Package telemetry</span><h3>{packages.length===1?packages[0].name:packages.length?packages.length+" published packages":"Package data unavailable"}</h3>
 <div className="ei-range" role="group" aria-label="Download reporting period">{[7,30,90].map(n=><button key={n} aria-pressed={n===range} onClick={()=>{setRange(n);setSelectedDay(null);}}>{n}D</button>)}</div>
 <strong className="ei-download-total" data-range={range}>{fmt(total)}</strong><span className="ei-small">Downloads · {range}-day window</span>
 <div className="ei-small" style={{marginTop:12}}>Source: {sourceStatus(sources.downloads)} · through {d?.to??"unavailable"}</div>
 <div className="ei-package-links">{packages.map(p=><a key={p.name} href={"https://www.npmjs.com/package/"+encodeURIComponent(p.name)} target="_blank" rel="noreferrer">{p.name} ↗</a>)}</div></div>
 <div className="ei-download-chart"><span className="e-mono">Daily downloads · registry snapshot</span>{daily.length?<><div className="ei-bars" aria-label="Daily download chart">{daily.map((n,i)=><button key={i} aria-label={dateAt(i)+": "+n+" downloads"} title={dateAt(i)+": "+n+" downloads"} aria-pressed={selectedDay===i} onClick={()=>setSelectedDay(i)} onFocus={()=>setSelectedDay(i)}><span style={{height:n/max*100+"%"}}/></button>)}</div><div className="ei-axis"><span>{from}</span><span>{d?.to}</span></div><p className="ei-small" aria-live="polite">{selectedDay!==null?dateAt(selectedDay)+": "+fmt(daily[selectedDay])+" downloads":"Select a bar to inspect the day."}</p>{typeof total==="number"&&plotted!==total&&<p className="ei-small">Daily series sums to {fmt(plotted)}; reported window total is {fmt(total)}. Both are preserved as supplied.</p>}</>:<p>No daily download dataset available.</p>}</div></div>;
}
export function ElectricIntelligence({paused,anchor}:{paused:boolean;anchor?:string}){
 const [data,setData]=useState<PublicData|null>(null);
 const [error,setError]=useState(false);
 const [request,setRequest]=useState(0);
 const [language,setLanguage]=useState("");
 const [query,setQuery]=useState("");
 useEffect(()=>{const controller=new AbortController();setError(false);fetch(base+"data/github-profile.json",{signal:controller.signal,cache:"no-cache"}).then(r=>{if(!r.ok)throw new Error("Public data unavailable");return r.json();}).then(d=>{if(!isPublicData(d))throw new Error("Invalid public data");setData(d);}).catch(()=>{if(!controller.signal.aborted)setError(true);});return()=>controller.abort();},[request]);
 useEffect(()=>{if(data&&anchor)requestAnimationFrame(()=>document.getElementById(anchor)?.scrollIntoView({block:"start",behavior:"auto"}));},[data,anchor]);
 const languages=useMemo(()=>Object.entries(data?.languages??{}).sort((a,b)=>b[1]-a[1]),[data]);
 const total=languages.reduce((sum,[,n])=>sum+n,0);
 const palette=(name:string)=>colors[Math.max(0,languages.findIndex(([n])=>n===name))%colors.length];
 const pct=(n:number)=>total>0?(100*n/total).toFixed(2)+"%":"—";
 let pos=0;
 const gradient=total>0?"conic-gradient("+languages.map(([name,n])=>{const start=pos;pos+=n/total*100;return palette(name)+" "+start+"% "+pos+"%";}).join(",")+")":"var(--electric-line)";
 const active=languages.find(([n])=>n===language);
 const options=Array.from(new Set([...languages.map(([n])=>n),...(data?.repositories??[]).map(r=>r.language).filter((n):n is string=>!!n)]));
 const repos=(data?.repositories??[]).filter(r=>(!language||r.language===language)&&(r.name+" "+(r.language??"")+" "+(r.description??"")).toLowerCase().includes(query.trim().toLowerCase()));
 const graph=sources.graphql?.data;
 const days=graph?.from&&graph?.to?Math.round((Date.parse(graph.to)-Date.parse(graph.from))/86400000)+1:undefined;
 const coverage=days&&typeof graph?.activeDays==="number"?Math.min(100,graph.activeDays/days*100):0;
 const statusRows:[string,string,string,string][]=[
 ["GitHub public data",sourceStatus(sources.github),"Repositories, followers and owned repository stars",utc(sources.github?.lastSuccessfulAt)],
 ["GitHub GraphQL",sourceStatus(sources.graphql),"Contribution calendar and active days",utc(sources.graphql?.lastSuccessfulAt)],
 ["GitHub language API",data?"snapshot":error?"unavailable":"loading","Detected source bytes across public repositories",utc(data?.generatedAt)],
 ["npm registry",sourceStatus(sources.registry),"Verified package inventory",utc(sources.registry?.lastSuccessfulAt)],
 ["npm downloads",sourceStatus(sources.downloads),"7, 30 and 90-day download windows",utc(sources.downloads?.lastSuccessfulAt)],
 ["WakaTime",sourceStatus(sources.wakatime),"Measured coding time; see the canonical source profile",utc(sources.wakatime?.lastSuccessfulAt)],
 ["GitHub coding time",sourceStatus(sources.githubTime),"No duration inferred from commit timestamps",utc(sources.githubTime?.lastSuccessfulAt)],
 ["Profile views",sourceStatus(sources.views),"External badge; no verified numeric snapshot",utc(sources.views?.lastSuccessfulAt)],
 ];
 const dataState=error?"Public repository data could not be loaded.":data?"":"Loading public repository data…";
 return <div className={"electric-home electric-intelligence"+(paused?" e-paused":"")}>
 <main>
 <section className="e-hero ei-hero" id="ei-top"><div className="e-wrap"><div className="e-meta e-mono"><span><a href="#home">Home</a> / Developer Intelligence</span><span className="ei-accent">Data Observatory / 05</span></div>
 <div className="e-mono e-muted ei-kicker">Brajesh Kumar / Engineering telemetry</div><h1>Every signal.<br/><span>A bigger picture.</span></h1>
 <div className="ei-hero-intro"><p>An interactive view of the code I build, the repositories I maintain and the activity behind my developer ecosystem. Actual data. Meaningful context.</p><a className="e-button" href="#ei-languages">Explore the data ↓</a></div>
 <div className="ei-snapshot e-mono"><span><i className="e-dot"/> Repository snapshot</span><span>{utc(sources.graphql?.lastSuccessfulAt)}</span></div>
 <div className="ei-hero-data"><div className="ei-bigmetric"><span className="e-mono ei-accent">GitHub / Contribution activity</span><strong>{fmt(graph?.total)}</strong><small>Recorded contributions · {graph?.from??"—"} to {graph?.to??"—"}</small>
 <div className="ei-coverage"><span className="e-mono e-muted">Contribution calendar coverage</span><div className="ei-coverage-bar" aria-hidden="true"><i style={{width:coverage+"%"}}/></div><div><span>{fmt(graph?.activeDays)} active days</span><span>{days&&typeof graph?.activeDays==="number"?fmt(Math.max(0,days-graph.activeDays)):"—"} other days</span></div></div></div>
 <div className="ei-smallmetrics">{[["Public repositories",sources.github?.data?.repositories,"01 / Repos"],["Detected languages",data?languages.length:undefined,"02 / Lang"],["30-day downloads",sources.downloads?.data?.totals?.["30"],"03 / npm"],["GitHub followers",sources.github?.data?.followers,"04 / People"]].map(([label,value,tag])=><div key={label}><span className="e-mono ei-accent">{tag}</span><strong>{fmt(value as number|undefined)}</strong><small>{label}</small></div>)}</div></div>
 <div className="ei-jumps">{intelligenceSections.filter(([id])=>!["ei-top","ei-next"].includes(id)).map(([id,title])=><a key={id} href={"#"+id}>{title} ↓</a>)}</div></div></section>
 <Section id="languages" index={1} label="Programming language analytics" tag="Source-code composition"><div className="e-intro"><h2>One engineer.<br/>Many <em>languages.</em></h2><p>Explore actual byte distribution across public repositories. Select a language to inspect its share and filter the repository explorer.</p></div>
 {!data?<div className="ei-panel ei-empty" role="status">{dataState}{error&&<button className="e-button e-outline" onClick={()=>setRequest(n=>n+1)}>Retry</button>}</div>:<div className="ei-lang-layout"><div className="ei-panel ei-donut-panel"><span className="e-mono e-muted">Language spectrum / {languages.length} detected</span><div className="ei-donut" style={{background:gradient}} aria-hidden="true"><div><strong>{(total/1000000).toFixed(2)} MB</strong><small>Detected bytes</small></div></div><div className="ei-selection"><span className="e-mono ei-accent">Selected language</span><strong>{active?.[0]??"All languages"}</strong><p>{active?pct(active[1])+" · "+fmt(active[1])+" detected bytes":fmt(total)+" detected bytes"}</p><a className="e-button e-outline" href="#ei-repos">Explore repositories ↗</a></div></div>
 <div className="ei-panel"><div className="ei-panel-title"><strong>Language distribution</strong><span className="e-mono e-muted">By source bytes</span></div><div className="ei-lang-rows" role="group" aria-label="Select a programming language">{languages.map(([name,n])=><button key={name} aria-pressed={language===name} onClick={()=>setLanguage(v=>v===name?"":name)}><div><strong><i className="ei-color" style={{background:palette(name)}}/>{name}</strong><span>{pct(n)}</span></div><span className="ei-bar"><i style={{width:total?n/total*100+"%":"0%",background:palette(name)}}/></span></button>)}</div></div></div>}
 <div className="ei-note">Language share measures repository contents, not individual proficiency. Repository counts below use the primary language, not every language contained in a repository. Dataset: {utc(data?.generatedAt)}.</div></Section>
 <Section id="repos" index={2} label="Repository intelligence" tag={data?fmt(data.repositories.length)+" public repositories":"Public dataset"} tone="e-paper"><h2>Inside the<br/><em>repository network.</em></h2><p>Search, filter and open actual repositories from the generated GitHub dataset.</p><div className="ei-filters"><input aria-label="Search repositories" placeholder="Search repositories…" value={query} onChange={e=>setQuery(e.target.value)}/><select aria-label="Filter by primary language" value={language} onChange={e=>setLanguage(e.target.value)}><option value="">All primary languages</option>{options.map(n=><option key={n} value={n}>{n}</option>)}</select><button className="e-button e-outline" onClick={()=>{setLanguage("");setQuery("");}}>Reset</button></div>
 <div className="ei-repo-list">{repos.map(r=><a className="ei-repo" key={r.name} href={r.url} target="_blank" rel="noreferrer"><div><strong>{r.name}</strong><small>Updated {utc(r.updatedAt)}</small></div><span><i className="ei-color" style={{background:palette(r.language??"")}}/>{r.language??"Unspecified"}</span><span>☆ {fmt(r.stars)}</span><b className="ei-accent">↗</b></a>)}{!repos.length&&<p className="ei-empty">{data?"No matching primary-language repositories.":dataState}</p>}</div>
 <div className="ei-gallery-caption"><span className="ei-small" aria-live="polite">{data?repos.length+" of "+data.repositories.length+" public repositories":"Repository inventory unavailable"}</span><a className="e-textlink" href={profile+"?tab=repositories"} target="_blank" rel="noreferrer">View on GitHub ↗</a></div></Section>
 <Section id="visuals" index={3} label="Language visual laboratory" tag="Original README artwork"><h2>Code has<br/>its own <em>geography.</em></h2><p>Explore the original programming language visualizations without leaving the intelligence page.</p><Gallery items={languageVisuals} paused={paused} note="Original visualization · repository-generated data"/></Section>
 <Section id="activity" index={4} label="GitHub activity observatory" tag="Contributions / account"><div className="e-intro"><h2>Beyond<br/>the <em>commit count.</em></h2><p>Read contribution rhythm, activity patterns, monthly comparisons and recorded engineering milestones.</p></div><Gallery items={activityVisuals} paused={paused} note="Original GitHub Statistics & Insights artwork"/><Pair items={[g("monthly","Monthly Activity Comparison"),g("contribution-dna","Contribution DNA")]} paused={paused} notes={["Recorded daily activity grouped by month.","Original contribution visualization."]}/><a className="e-button e-outline" href="#contributions">Explore Contribution Universe ↗</a></Section>
 <Section id="coding" index={5} label="Coding activity & productivity" tag="Time / rhythm" tone="e-paper"><h2>The rhythm<br/>of <em>building.</em></h2><p>Explore when recorded commits occur, how contribution activity changes and which measured coding-time sources are available.</p><Pair items={[c("commit-clock","Commit Clock"),c("commit-weather","Commit Weather")]} paused={paused} notes={["Commit timestamps · Indian Standard Time.","Weekly contribution intensity."]}/><Art item={g("productive-time","Productive Time")} paused={paused}/><div className="ei-pair"><div className="ei-panel ei-source-card"><span className="e-mono ei-accent">WakaTime / Source</span><h3>Measured coding time</h3><p>Source status: {sourceStatus(sources.wakatime)}. Use the canonical public profile for available measured statistics.</p><a className="e-textlink" href={waka} target="_blank" rel="noreferrer">Open WakaTime ↗</a></div><div className="ei-panel ei-source-card"><span className="e-mono ei-accent">GitHub Time / Source</span><h3>{sourceStatus(sources.githubTime)}</h3><p>Commit timestamps cannot establish hours spent coding. No duration is inferred.</p><a className="e-textlink" href={profile} target="_blank" rel="noreferrer">Open GitHub ↗</a></div></div><Gallery items={[c("wakatime-profile","WakaTime source profile")]} paused={paused} note="Original source-linked coding activity visual"/></Section>
 <Section id="health" index={6} label="Engineering health & operations" tag="Quality / delivery"><h2>Look beyond<br/>the <em>source code.</em></h2><p>Inspect observed engineering practices, repository freshness, open-source activity and workflow information.</p><Gallery items={healthVisuals} paused={paused} note="Observed files and configurations, not a security certification."/><Pair items={[g("freshness","Repository Activity Monitor"),g("workflows","Workflow Insights")]} paused={paused}/></Section>
 <Section id="packages" index={7} label="Package & release intelligence" tag="Public registry data" tone="e-blue"><h2>Built to ship.<br/>Made to share.</h2><p>Track documented packages, registry downloads and original release visualizations.</p><Downloads/><Art item={g("release-timeline","Release Timeline")} paused={paused}/><a className="e-button ei-white" href="#open-source">Open-source ecosystem ↗</a></Section>
 <Section id="impact" index={8} label="Developer impact" tag="Engineering / milestones"><h2>From activity<br/>to <em>impact.</em></h2><p>Original engineering impact, milestones and production-oriented project visuals connected to the projects behind them.</p><Gallery items={impactVisuals} paused={paused} note="Original README visual collection"/><a className="e-button e-outline" href="#projects">Explore Flagship Projects ↗</a></Section>
 <Section id="sources" index={9} label="Data & transparency" tag="Source registry" tone="e-paper"><h2>Real signals.<br/><em>Clear context.</em></h2><p>Every metric should be traceable to its source, reporting period and availability.</p><div className="ei-source-table">{statusRows.map(([name,status,description,at])=><div key={name} className="ei-source-row"><strong>{name}</strong><span className="e-mono ei-accent">{status}</span><span>{description}<small>{at}</small></span></div>)}</div><div className="ei-note">This page uses repository-generated snapshots, not a continuous live connection. Contribution totals, commit counts, language bytes, repository activity and coding-time measurements have different definitions. Zero values are distinct from unavailable data.</div><div className="e-actions" style={{marginTop:18}}><a className="e-button e-outline" href={readme+"/blob/main/profile-system/data/analytics/status/header-snapshot.json"} target="_blank" rel="noreferrer">View source snapshot ↗</a><a className="e-button e-outline" href={base+"data/github-profile.json"}>Public repository dataset ↗</a></div></Section>
 <Section id="next" index={10} label="Continue exploring" tag="Universe index"><h2>Go deeper<br/>into the <em>system.</em></h2><div className="ei-destinations">{[["Previous / 04","Flagship Projects","#projects"],["Next / 06","BrajeshOS","#control"],["Related","Contribution Universe","#contributions"]].map(([tag,title,href])=><a key={href} href={href}><span className="e-mono ei-accent">{tag}</span><strong>{title}</strong><span className="ei-accent">Explore ↗</span></a>)}</div></Section>
 </main>
 <footer className="e-footer"><div className="e-wrap e-footer-inner"><div className="e-section-label e-mono"><span>Brajesh Kumar / Developer Universe</span><span>Always building.</span></div><h2>Understand.<br/>Build. <span>Improve.</span></h2><p className="e-muted">Engineering intelligence, backed by transparent data.</p><div className="e-footer-grid"><div><strong>Navigate</strong>{mainPages.slice(0,5).map(p=><a key={p.id} href={"#"+p.id}>{p.title}</a>)}</div><div><strong>Explore</strong>{mainPages.slice(5).map(p=><a key={p.id} href={"#"+p.id}>{p.title}</a>)}</div><div><strong>Intelligence</strong>{intelligenceSections.slice(1,-1).map(([id,title])=><a key={id} href={"#"+id}>{title}</a>)}</div><div><strong>Connect</strong>{[["Portfolio","https://brajesh31.com"],["GitHub",profile],["WakaTime",waka],["AI Atlas","https://getaiatlas.com/u/brajesh31-dev"]].map(([title,href])=><a key={href} href={href} target="_blank" rel="noreferrer">{title} ↗</a>)}</div></div><div className="e-signature" aria-hidden="true">brajesh<b>.</b>31</div><div className="e-footer-bottom"><span>© Brajesh Kumar</span><span>Electric Signature / Intelligence</span><a href={base+"sitemap.xml"}>Sitemap</a><a href="#ei-top">Back to top ↑</a></div></div></footer>
 </div>;
}

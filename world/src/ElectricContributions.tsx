import {useEffect,useState,type ReactNode} from "react";
import {mainPages,type Theme} from "./navigation";
import snapshot from "../../profile-system/data/public/contribution-universe.json";
import "./electric.css";
import "./electric-contributions.css";
const base=import.meta.env.BASE_URL;
const profile="https://github.com/brajesh31-dev";
const repo=profile+"/brajesh31-dev";
const prefix="../../profile-system/generated/contribution-universe/";
const urls=import.meta.glob("../../profile-system/generated/contribution-universe/**/*.{svg,gif}",{eager:true,query:"?url",import:"default"}) as Record<string,string>;
type Exhibit={id:string;tab:string;title:string;desc:string;dark:string;light?:string};
const landscapes:Exhibit[]=[
{id:"map",tab:"3D map",title:"3D Contribution Map",desc:"Original animated isometric contribution map.",dark:"3d-map/profile-night-rainbow.svg",light:"3d-map/profile-season-animate.svg"},
{id:"city",tab:"City",title:"Contribution City",desc:"Original generated city environment. Large artwork loads on demand.",dark:"city/contribution-city.svg"},
{id:"skyline",tab:"Skyline",title:"Contribution Skyline",desc:"Contribution history represented as a skyline.",dark:"skyline/skyline.svg"},
{id:"mosaic",tab:"Mosaic",title:"Contribution Mosaic",desc:"One hexagonal tile for every recorded date.",dark:"mosaic/dark/visual.svg",light:"mosaic/light/visual.svg"}];
const nature:Exhibit[]=[
{id:"garden",tab:"Garden",title:"Contribution Garden",desc:"Current calendar year only; plants represent active dates or groups of dates.",dark:"garden/dark/visual.svg",light:"garden/light/visual.svg"},
{id:"fireflies",tab:"Fireflies",title:"Contribution Fireflies",desc:"Current calendar year only; lights represent active dates or groups of dates.",dark:"fireflies/dark/visual.svg",light:"fireflies/light/visual.svg"},
{id:"river",tab:"River",title:"Contribution River",desc:"Thirty daily observations represented as a flowing landscape.",dark:"river/dark/visual.svg",light:"river/light/visual.svg"},
{id:"lighthouse",tab:"Lighthouse",title:"Contribution Lighthouse",desc:"The highest recorded contribution day, represented through light.",dark:"lighthouse/dark/visual.svg",light:"lighthouse/light/visual.svg"},
{id:"koi",tab:"Koi Pond",title:"Contribution Koi Pond",desc:"Original animated contribution pond with its own daily refresh lifecycle.",dark:"koi/koi.gif"}];
const games:Exhibit[]=[
{id:"snake",tab:"Snake",title:"Contribution Snake",desc:"Original animated contribution grid.",dark:"snake/github-contribution-grid-snake-dark.svg",light:"snake/github-contribution-grid-snake.svg"},
{id:"pacman",tab:"Pacman",title:"Contribution Pacman",desc:"Original Pacman-inspired contribution animation.",dark:"pacman/pacman-contribution-graph-dark.svg",light:"pacman/pacman-contribution-graph.svg"},
{id:"space-shooter",tab:"Space Shooter",title:"Contribution Space Shooter",desc:"Original animated space arcade exhibit.",dark:"space-shooter/game.gif"},
{id:"breakout",tab:"Breakout",title:"GitHub Breakout",desc:"Original contribution-inspired Breakout visualization.",dark:"breakout/custom.svg"},
{id:"minesweeper",tab:"Minesweeper",title:"Contribution Minesweeper",desc:"Original animated Minesweeper contribution exhibit.",dark:"minesweeper/minesweeper-contribution-graph-dark.svg",light:"minesweeper/minesweeper-contribution-graph.svg"}];
const collections=[{id:"cu-landscapes",name:"Landscape",items:landscapes},{id:"cu-nature",name:"Living world",items:nature},{id:"cu-arcade",name:"Arcade",items:games}];
const all=collections.flatMap(c=>c.items.map(g=>({g,group:c.name,section:c.id})));
const fmt=(n:number)=>n.toLocaleString("en-US");
const pretty=(d:string)=>new Date(d+"T00:00:00Z").toLocaleDateString("en-GB",{day:"numeric",month:"long",year:"numeric",timeZone:"UTC"});
const daily=snapshot.daily.filter(d=>typeof d.count==="number"&&Number.isFinite(d.count)&&d.count>=0);
const available=daily.length>0&&snapshot.status!=="unavailable";
const active=daily.filter(d=>d.count>0);
const max=daily.reduce((m,d)=>Math.max(m,d.count),0);
const total=daily.reduce((s,d)=>s+d.count,0);
const year=snapshot.to?.slice(0,4)||"Unavailable";
const yearActive=active.filter(d=>d.date.startsWith(year+"-")).length;
const recent=daily.slice(-14);
const recentMax=Math.max(1,...recent.map(d=>d.count));
const offset=daily.length?new Date(daily[0].date+"T00:00:00Z").getUTCDay():0;
const weeks=Math.ceil((offset+daily.length)/7);
const months=daily.flatMap((d,i)=>i===0||d.date.slice(0,7)!==daily[i-1].date.slice(0,7)?[{label:new Date(d.date+"T00:00:00Z").toLocaleDateString("en-US",{month:"short",timeZone:"UTC"}),column:Math.floor((i+offset)/7)+1}]:[]);
const staticCache=new Map<string,Promise<string>>();
function still(url:string){
  const cached=staticCache.get(url);if(cached)return cached;
  const task=fetch(url).then(r=>{if(!r.ok)throw Error("Unavailable");return r.text()}).then(raw=>{
    const doc=new DOMParser().parseFromString(raw,"image/svg+xml");
    if(doc.documentElement.localName!=="svg")throw Error("Invalid SVG");
    doc.querySelectorAll("animate,animateTransform,animateMotion,set").forEach(n=>n.remove());
    const style=doc.createElementNS("http://www.w3.org/2000/svg","style");
    style.textContent="*{animation:none!important;transition:none!important}.moving{display:none!important}.still{display:inline!important}";
    doc.documentElement.append(style);
    return "data:image/svg+xml;charset=utf-8,"+encodeURIComponent(new XMLSerializer().serializeToString(doc));
  }).catch(e=>{staticCache.delete(url);throw e});
  staticCache.set(url,task);return task;
}
function IsometricFallback(){
  const values=daily.slice(-64);
  const padded=[...Array.from({length:Math.max(0,64-values.length)},()=>0),...values.map(v=>v.count)];
  return <svg viewBox="0 0 600 390" width="100%" role="img" aria-label="Data-driven isometric fallback showing the latest recorded dates on a square-root height scale">
    <rect width="600" height="390" fill="#101827"/>
    {padded.map((v,i)=>{const x=i%8,y=Math.floor(i/8),cx=300+(x-y)*30,cy=126+(x+y)*15.6,h=v?8+Math.sqrt(v/Math.max(1,max))*105:0;return <g key={i}>
      {h>0&&<><polygon points={cx-30+","+(cy+15.6-h)+" "+cx+","+(cy+31.2-h)+" "+cx+","+(cy+31.2)+" "+(cx-30)+","+(cy+15.6)} fill="#263f8a" stroke="#6882c5"/><polygon points={cx+","+(cy+31.2-h)+" "+(cx+30)+","+(cy+15.6-h)+" "+(cx+30)+","+(cy+15.6)+" "+cx+","+(cy+31.2)} fill="#1e3266" stroke="#6882c5"/></>}
      <polygon points={cx+","+(cy-h)+" "+(cx+30)+","+(cy+15.6-h)+" "+cx+","+(cy+31.2-h)+" "+(cx-30)+","+(cy+15.6-h)} fill={v?"#6487ed":"#18243c"} stroke={v?"#a2b9ff":"#354968"} strokeWidth=".8"/>
    </g>})}
    <text x="18" y="378" fill="#9db2e0" fontSize="10" fontFamily="monospace">LATEST {values.length} DATES / SQUARE-ROOT HEIGHT SCALE</text>
  </svg>;
}
function Art({exhibit,theme,paused,hero=false}:{exhibit:Exhibit;theme:Theme;paused:boolean;hero?:boolean}){
  const path=theme==="aurora"&&exhibit.light?exhibit.light:exhibit.dark;
  const url=urls[prefix+path];
  const [staticSrc,setStaticSrc]=useState<{url:string;src:string}|null>(null);
  const [failed,setFailed]=useState<string>();
  useEffect(()=>{let current=true;if(paused&&url&&path.endsWith(".svg"))still(url).then(src=>{if(current)setStaticSrc({url,src})}).catch(()=>{});return()=>{current=false}},[paused,url,path]);
  const src=paused?(staticSrc&&staticSrc.url===url?staticSrc.src:undefined):url;
  return <div className="cu-art">{src&&failed!==src?<img src={src} alt={exhibit.title+" — original contribution artwork"} data-static={paused} loading={hero?"eager":"lazy"} decoding="async" onError={()=>setFailed(src)}/>:hero&&exhibit.id==="map"&&available?<IsometricFallback/>:<div className="cu-fallback"><strong>{exhibit.title}</strong><div>{paused?"Motion paused.": "Original artwork unavailable."}</div><a href={repo+"/blob/main/profile-system/generated/contribution-universe/"+path} target="_blank" rel="noreferrer">View original ↗</a></div>}</div>;
}
function Section({id,index,title,tone="",children}:{id:string;index:string;title:string;tone?:string;children:ReactNode}){
  return <section id={id} className={"e-section "+tone}><div className="e-wrap"><div className="e-section-label e-mono"><span><b>{index}</b>{title}</span><span>Contribution Universe</span></div>{children}</div></section>;
}
function Gallery({items,selected,onSelect,theme,paused}:{items:Exhibit[];selected:number;onSelect:(i:number)=>void;theme:Theme;paused:boolean}){
  const g=items[selected];
  return <><div className="e-tabs" role="group" aria-label="Choose contribution exhibit">{items.map((a,i)=><button key={a.id} aria-pressed={i===selected} onClick={()=>onSelect(i)}>{a.tab}</button>)}</div><Art exhibit={g} theme={theme} paused={paused}/><div className="e-scene-caption"><div><strong>{g.title}</strong><small>{g.desc}</small></div><a className="e-textlink" href={repo+"/blob/main/profile-system/generated/contribution-universe/"+(theme==="aurora"&&g.light?g.light:g.dark)} target="_blank" rel="noreferrer">Original ↗</a></div></>;
}
export function ElectricContributions({theme,paused,anchor}:{theme:Theme;paused:boolean;anchor?:string}){
  const [hero,setHero]=useState(0);
  const [day,setDay]=useState(Math.max(0,daily.length-1));
  const [bar,setBar]=useState(Math.max(0,recent.length-1));
  const [land,setLand]=useState(0),[living,setLiving]=useState(0),[game,setGame]=useState(0);
  const selection=[land,living,game],setters=[setLand,setLiving,setGame];
  useEffect(()=>{if(!anchor?.startsWith("cu-exhibit-"))return;const id=anchor.slice("cu-exhibit-".length);const i=landscapes.findIndex(x=>x.id===id),j=nature.findIndex(x=>x.id===id),k=games.findIndex(x=>x.id===id);if(i>=0)setLand(i);if(j>=0)setLiving(j);if(k>=0)setGame(k)},[anchor]);
  const selectExhibit=(id:string)=>{const c=collections.findIndex(v=>v.items.some(g=>g.id===id));if(c<0)return;setters[c](collections[c].items.findIndex(g=>g.id===id));document.getElementById(collections[c].id)?.scrollIntoView({block:"start",behavior:paused?"auto":"smooth"})};
  const d=daily[day],b=recent[bar],featured=landscapes[hero];
  const metric=(n:number)=>available?fmt(n):"—";
  const sourceRows=[["Source",snapshot.source],["Reporting window",snapshot.from&&snapshot.to?pretty(snapshot.from)+" – "+pretty(snapshot.to):"Unavailable"],["Recorded contributions",metric(total)],["Active dates",metric(active.length)],["Last successful snapshot",snapshot.lastSuccessfulAt||"Unavailable"],["Dataset status",snapshot.status],["Garden and Fireflies",year+" only"],["Visual refresh","Shared six-hour workflow; Koi daily"]];
  return <div className={"electric-home electric-contributions"+(paused?" e-paused":"")}>
  <main>
  <section className="cu-hero" id="cu-top"><div className="e-wrap">
    <div className="e-meta e-mono"><span><a href="#home">Home</a> / Contributions</span><span>PAGE / 09</span></div>
    <div className="e-mono e-muted" style={{marginTop:28}}>Brajesh Kumar — Contribution Universe</div>
    <h1>Every commit.<span>A new world.</span></h1>
    <div className="cu-intro"><p>Code becomes landscapes. Activity becomes architecture. Explore a universe shaped by recorded GitHub contributions, creative visualizations and animated engineering environments.</p><a className="e-button" href="#cu-calendar">Explore contributions ↘</a></div>
    <div className="cu-observatory"><div className="cu-obs-head e-mono"><span>◈ CONTRIBUTION OBSERVATORY</span><span>{available?"RECORDED DATA / "+year:"DATA UNAVAILABLE"}</span></div><Art exhibit={featured} theme={theme} paused={paused} hero/><div className="cu-obs-bottom"><div><strong>{featured.title}</strong><small>{featured.desc}</small></div><span className="e-mono">0{hero+1} / 03</span></div></div>
    <div className="e-tabs" role="group" aria-label="Observatory scenes">{landscapes.slice(0,3).map((g,i)=><button key={g.id} aria-pressed={hero===i} onClick={()=>setHero(i)}>{g.tab}</button>)}</div><div className="e-source">Original artwork. Snapshot: {snapshot.to?pretty(snapshot.to):"unavailable"}.</div>
  </div></section>
  <div className="cu-metrics"><div className="e-wrap cu-metric-grid">{[["Recorded contributions",total],["Active dates",active.length],["Highest daily count",max]].map(([label,n])=><div key={label}><strong>{metric(Number(n))}</strong><small>{label}</small></div>)}</div></div>
  <Section id="cu-calendar" index="01" title="Activity observatory"><h2>One year.<br/>Every <em>signal.</em></h2><p>Explore the recorded daily activity calendar. Select any square to inspect its exact date and contribution count.</p>
  {available&&d?<div className="cu-calendar-panel"><div className="cu-calendar-top"><strong>GitHub contribution calendar</strong><span className="e-mono e-muted">{daily.length} recorded dates</span></div><div className="cu-calendar-scroll"><div className="cu-months" style={{gridTemplateColumns:"repeat("+weeks+",minmax(0,1fr))"}}>{months.map(m=><span key={m.column+"-"+m.label} style={{gridColumn:m.column}}>{m.label}</span>)}</div><div className="cu-calendar-grid" style={{gridTemplateColumns:"repeat("+weeks+",minmax(0,1fr))"}} role="group" aria-label="Daily contribution calendar">{daily.map((v,i)=><button key={v.date} className={"cu-cell "+(v.count===0?"":v.count<10?"c1":v.count<200?"c2":v.count<1000?"c3":"c4")} style={{gridColumn:Math.floor((i+offset)/7)+1,gridRow:(i+offset)%7+1}} title={pretty(v.date)+": "+fmt(v.count)} aria-label={pretty(v.date)+": "+fmt(v.count)+" contributions"} aria-pressed={i===day} onClick={()=>setDay(i)}/>)}</div></div><div className="cu-legend"><span>Fewer</span>{["#303744","#304c99","#4265ff","#7794ff","#b5c8ff"].map(c=><i key={c} style={{background:c}}/>)}<span>More</span></div><div className="cu-day-detail" aria-live="polite"><div><span className="e-mono e-muted">{pretty(d.date)}</span><strong>{fmt(d.count)} contribution{d.count===1?"":"s"}</strong><span className="e-source">{d.count?"Recorded active date":"Zero contributions recorded"}</span></div><div className="cu-arrows"><button className="e-tool" aria-label="Previous date" disabled={day===0} onClick={()=>setDay(i=>i-1)}>←</button><button className="e-tool" aria-label="Next date" disabled={day===daily.length-1} onClick={()=>setDay(i=>i+1)}>→</button></div></div></div>:<p>Contribution calendar unavailable.</p>}
  <div className="e-source">Contributions are GitHub-recorded activity, not necessarily individual commits. {snapshot.from} – {snapshot.to}.</div></Section>
  <Section id="cu-pulse" index="02" title="Contribution pulse" tone="e-paper"><h2>See the<br/><em>momentum.</em></h2><p>A closer look at the latest fourteen recorded dates. Select a bar to inspect the exact count.</p>{available&&b?<div className="cu-chartbox"><div className="cu-calendar-top"><strong>Daily contribution activity</strong><span className="e-mono e-muted">{recent[0].date} – {b&&recent[recent.length-1].date}</span></div><div className="cu-chart">{recent.map((v,i)=><div className="cu-bar-col" key={v.date}><button className="cu-bar" style={{height:(v.count/recentMax*90)+"%"}} title={pretty(v.date)+": "+fmt(v.count)} aria-label={pretty(v.date)+": "+fmt(v.count)+" contributions"} aria-pressed={bar===i} onClick={()=>setBar(i)}/><small>{v.date.slice(8)}</small></div>)}</div><div className="e-source" aria-live="polite">{pretty(b.date)} · {fmt(b.count)} recorded contributions</div></div>:<p>Recent activity unavailable.</p>}<div style={{marginTop:20}}><a className="e-button e-outline" href="#analytics">Full Developer Intelligence ↗</a></div></Section>
  {collections.map((c,i)=><Section key={c.id} id={c.id} index={"0"+(i+3)} title={["Contribution landscapes","Living contribution worlds","Contribution arcade"][i]} tone={i===1?"e-paper":i===2?"e-blue":""}><h2>{["Activity becomes","Watch the","Code meets"][i]}<br/><em>{["architecture.","universe grow.","play."][i]}</em></h2><p>{["Walk through digital environments built from contribution activity.","Each environment interprets recorded activity through a different visual metaphor.","Explore five original animated exhibits inspired by contribution activity."][i]}</p><Gallery items={c.items} selected={selection[i]} onSelect={setters[i]} theme={theme} paused={paused}/>{i===1&&<div className="cu-year-note"><div><strong>Current calendar year only</strong><small>Garden and Fireflies exclude previous years.</small></div><span className="e-mono">{year} / {metric(yearActive)} ACTIVE DATES</span></div>}{i===2&&<><div className="e-source">Generated animated exhibits, not newly implemented playable games.</div><a className="e-button e-outline" style={{marginTop:20}} href="#rpg">Enter Developer RPG Zone ↗</a><a className="e-button" style={{marginTop:20}} href="#developer-arcade">Play in Developer Arcade ↗</a></>}</Section>)}
  <Section id="cu-directory" index="06" title="Visual exhibition index"><h2>A universe<br/>worth <em>exploring.</em></h2><p>Open any of the {all.length} original exhibits directly from the collection.</p><div className="cu-directory">{all.map(({g,group},i)=><div key={g.id} className="cu-directory-row" id={"cu-exhibit-"+g.id}><span className="e-mono e-muted">{String(i+1).padStart(2,"0")}</span><button onClick={()=>selectExhibit(g.id)}>{g.title}</button><small>{group}</small><a aria-label={"View original "+g.title} className="e-arrow" href={repo+"/blob/main/profile-system/generated/contribution-universe/"+g.dark} target="_blank" rel="noreferrer">↗</a></div>)}</div></Section>
  <Section id="cu-data" index="07" title="Data and transparency" tone="e-paper"><h2>Creative visuals.<br/><em>Recorded data.</em></h2><p>The artwork may be imaginative, but the underlying counts remain grounded in the repository's recorded GitHub calendar.</p><dl className="cu-data">{sourceRows.map(([label,value])=><div key={label}><dt>{label}</dt><dd>{value}</dd></div>)}</dl><div className="e-actions"><a className="e-button" href={repo+"/blob/main/profile-system/data/public/contribution-universe.json"} target="_blank" rel="noreferrer">View source dataset ↗</a><a className="e-button e-outline" href={repo+"/blob/main/profile-system/documentation/seo/contribution-universe.md"} target="_blank" rel="noreferrer">Read methodology ↗</a></div></Section>
  <Section id="cu-next" index="08" title="Continue exploring"><h2>Beyond the<br/><em>contributions.</em></h2><div className="cu-related">{[["analytics","Developer Intelligence","05"],["museum","Achievement Museum","08"],["knowledge","Knowledge & Engineering Journal","10"]].map(([id,title,n])=><a key={id} href={"#"+id}><span className="e-mono e-muted">Page / {n}</span><strong>{title}</strong><span className="e-arrow">↗</span></a>)}</div></Section>
  </main>
  <footer className="e-footer"><div className="e-wrap e-footer-inner"><div className="e-section-label e-mono"><span>Brajesh Kumar / Contribution Universe</span><span>Always building.</span></div><h2>Leave something<br/><span>worth building on.</span></h2><p className="e-muted">Learn continuously. Build thoughtfully. Share openly.</p><a className="e-button" href="#e-connect">Let's connect ↗</a><div className="e-footer-grid"><div><strong>Connect</strong><a href="https://brajesh31.com" target="_blank" rel="noreferrer">Portfolio ↗</a><a href={profile} target="_blank" rel="noreferrer">GitHub ↗</a><a href="https://www.linkedin.com/in/brajesh-kumar-9b58651a8" target="_blank" rel="noreferrer">LinkedIn ↗</a></div><div><strong>Contributions</strong>{[["cu-calendar","Activity calendar"],["cu-landscapes","Landscapes"],["cu-nature","Living worlds"],["cu-arcade","Arcade"],["cu-data","Data sources"]].map(([id,label])=><a key={id} href={"#"+id}>{label}</a>)}</div><div><strong>Universe</strong>{mainPages.filter(p=>p.id!=="contributions").map(p=><a key={p.id} href={"#"+p.id}>{p.label}</a>)}</div><div><strong>Elsewhere</strong><a href="https://medium.com/@brajesh31" target="_blank" rel="noreferrer">Medium ↗</a><a href="https://x.com/lord_Brajesh" target="_blank" rel="noreferrer">X ↗</a><a href="https://getaiatlas.com/u/brajesh31-dev" target="_blank" rel="noreferrer">AI Atlas ↗</a><a href="https://www.instagram.com/_brajesh31/" target="_blank" rel="noreferrer">Instagram ↗</a></div></div><div className="e-signature" aria-hidden="true">brajesh<b>.</b>31</div><div className="e-footer-bottom"><span>© Brajesh Kumar</span><span>Electric Signature / Contribution Universe</span><a href={base+"sitemap.xml"}>Sitemap</a><a href="#cu-top">Back to top ↑</a></div></div></footer>
  </div>;
}

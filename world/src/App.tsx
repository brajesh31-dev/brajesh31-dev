import { useCallback, useEffect, useState } from "react";
import { technologies } from "./data";
import { ElectricHome } from "./ElectricHome";
import { ElectricWorld } from "./ElectricWorld";
import { ElectricJourney } from "./ElectricJourney";
import { ElectricProjects } from "./ElectricProjects";
import { ElectricIntelligence } from "./ElectricIntelligence";
import { ElectricControl } from "./ElectricControl";
import { ElectricRpg } from "./ElectricRpg";
import { ElectricMuseum } from "./ElectricMuseum";
import { ElectricContributions } from "./ElectricContributions";
import { SiteHeader } from "./SiteHeader";
import { mainPages, resolveHash, type View, type Theme } from "./navigation";

const views: [View, string][] = mainPages.map(p => [p.id,p.title]);

function App() {
  const [hash,setHash]=useState(()=>window.location.hash);
  const {view,anchor}=resolveHash(hash);
  const [theme,setTheme]=useState<Theme>("nebula");
  const [appearance,setAppearance]=useState<"manual"|"system">("manual");
  const [paused,setPaused]=useState(()=>matchMedia("(prefers-reduced-motion: reduce)").matches);
  const navigate=useCallback((next:string)=>{
    const h=next.startsWith("#")?next:"#"+next;
    if(window.location.hash===h){
      const target=resolveHash(h).anchor;
      if(target)document.getElementById(target)?.scrollIntoView({block:"start",behavior:"auto"});
      else window.scrollTo({top:0,behavior:"auto"});
    }else window.location.hash=h;
  },[]);
  const go=useCallback((next:View)=>navigate("#"+next),[navigate]);
  const manualTheme=useCallback((next:Theme)=>{setAppearance("manual");setTheme(next);},[]);
  useEffect(()=>{
    const changed=()=>setHash(window.location.hash);
    window.addEventListener("hashchange",changed);
    return()=>window.removeEventListener("hashchange",changed);
  },[]);
  useEffect(()=>{
    const frame=requestAnimationFrame(()=>{
      if(anchor)document.getElementById(anchor)?.scrollIntoView({block:"start",behavior:"auto"});
      else window.scrollTo({top:0,behavior:"auto"});
    });
    return()=>cancelAnimationFrame(frame);
  },[hash,anchor]);
  useEffect(()=>{
    if(appearance!=="system")return;
    const media=matchMedia("(prefers-color-scheme: light)");
    const update=()=>setTheme(media.matches?"aurora":"nebula");
    update();media.addEventListener("change",update);
    return()=>media.removeEventListener("change",update);
  },[appearance]);
  useEffect(()=>{
    const media=matchMedia("(prefers-reduced-motion: reduce)");
    const update=(event:MediaQueryListEvent)=>{if(event.matches)setPaused(true);};
    media.addEventListener("change",update);
    return()=>media.removeEventListener("change",update);
  },[]);
  useEffect(()=>{
    const onKey=(event:KeyboardEvent)=>{
      if(event.ctrlKey||event.metaKey||event.altKey||event.defaultPrevented||document.querySelector("dialog[open]")||["INPUT","TEXTAREA","SELECT"].includes((event.target as HTMLElement).tagName)||(event.target as HTMLElement).isContentEditable)return;
      if(event.key==="?"&&event.shiftKey)go("control");
      if(event.key.toLowerCase()==="h")go("home");
    };
    window.addEventListener("keydown",onKey);
    return()=>window.removeEventListener("keydown",onKey);
  },[go]);
  return <div className={`app ${theme} electric-shell`}>
    <SiteHeader view={view} theme={theme} paused={paused} toggleTheme={()=>manualTheme(theme==="nebula"?"aurora":"nebula")} toggleMotion={()=>setPaused(value=>!value)} navigate={navigate}/>
    {view==="home" ? <ElectricHome go={go} theme={theme} setTheme={manualTheme} paused={paused} setPaused={setPaused} appearance={appearance} setAppearance={setAppearance}/> :
      view==="world" ? <ElectricWorld go={go} paused={paused}/> :
      view==="journey" ? <ElectricJourney paused={paused} anchor={anchor}/> :
      view==="projects" ? <ElectricProjects go={go} paused={paused}/> :
      view==="analytics" ? <ElectricIntelligence paused={paused} anchor={anchor}/> :
      view==="control" ? <ElectricControl paused={paused} anchor={anchor}/> :
      view==="rpg" ? <ElectricRpg paused={paused}/> :
      view==="museum" ? <ElectricMuseum paused={paused} anchor={anchor}/> :
      view==="contributions" ? <ElectricContributions theme={theme} paused={paused} anchor={anchor}/> :
      <div className={"legacy-body"+(paused?" e-paused":"")}>
        <main>
          {view === "knowledge" && <Knowledge />}
        </main>
        <footer><span>© Brajesh Kumar · built for curious builders</span><a href="#home">Home ↗</a><button className="outline-button" onClick={()=>window.scrollTo({top:0,behavior:paused?"auto":"smooth"})}>Back to top ↑</button></footer>
      </div>}
  </div>;
}

function Shell({ eyebrow, title, intro, children }: { eyebrow: string; title: string; intro: string; children: React.ReactNode }) {
  return <section className="page-shell"><div className="eyebrow">{eyebrow}</div><h1>{title}</h1><p className="lead">{intro}</p>{children}</section>;
}

function Knowledge() {
  const posts = [["MCP Is Dead.", "https://brajesh31.medium.com/mcp-is-dead-e2fd0f3ee38e"], ["Why Your API Shouldn’t Send Emails", "https://brajesh31.medium.com/why-your-api-shouldnt-send-emails-1f9f99de16a9"], ["Why Uber Doesn’t Use Cron Jobs", "https://brajesh31.medium.com/why-uber-doesnt-use-cron-jobs-8df43b100de4"]];
  return <Shell eyebrow="09 · KNOWLEDGE & COMMUNITY" title="Knowledge library" intro="Recent writing, collaboration paths, and the places where ideas become shared systems. The README Medium automation remains the source of latest posts.">
    <div className="knowledge-grid"><div><div className="eyebrow">LATEST ARTICLES</div><a className="article-row" href={`${import.meta.env.BASE_URL}flagship-projects/`}><span>↗</span><strong>Flagship project index</strong><b>↗</b></a>{posts.map(([title, url]) => <a className="article-row" href={url} target="_blank" rel="noreferrer" key={title}><span>01</span><strong>{title}</strong><b>↗</b></a>)}</div><div className="collab-card"><div className="eyebrow">COLLABORATION HUB</div><h2>Let’s build useful software.</h2><p>Open to thoughtful collaboration across AI products, full-stack applications, developer tools, infrastructure, automation, and open source.</p><div className="chips"><a href="https://brajesh31.com" target="_blank" rel="noreferrer">Portfolio ↗</a><a href="https://www.linkedin.com/in/brajesh-kumar-9b58651a8" target="_blank" rel="noreferrer">LinkedIn ↗</a><a href="https://www.youtube.com/@lifebetweencommit" target="_blank" rel="noreferrer">YouTube ↗</a><a href="https://x.com/lord_Brajesh" target="_blank" rel="noreferrer">X ↗</a></div></div></div>
  </Shell>;
}

export { App };

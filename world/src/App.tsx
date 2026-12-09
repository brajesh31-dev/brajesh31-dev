import { useCallback, useEffect, useState } from "react";
import { ElectricHome } from "./ElectricHome";
import { ElectricWorld } from "./ElectricWorld";
import { ElectricJourney } from "./ElectricJourney";
import { ElectricProjects } from "./ElectricProjects";
import { ElectricIntelligence } from "./ElectricIntelligence";
import { ElectricControl } from "./ElectricControl";
import { ElectricRpg } from "./ElectricRpg";
import { ElectricMuseum } from "./ElectricMuseum";
import { ElectricContributions } from "./ElectricContributions";
import { ElectricKnowledge } from "./ElectricKnowledge";
import { ElectricAbout } from "./ElectricAbout";
import { ElectricEngineering } from "./ElectricEngineering";
import { ElectricExpertise } from "./ElectricExpertise";
import { ElectricOpenSource } from "./ElectricOpenSource";
import { ElectricResearch } from "./ElectricResearch";
import { ElectricRepositoryUniverse } from "./ElectricRepositoryUniverse";
import { ElectricHackathons } from "./ElectricHackathons";
import { ElectricPublications } from "./ElectricPublications";
import { ElectricArcade } from "./ElectricArcade";
import { ElectricLounge } from "./ElectricLounge";
import { ElectricContact } from "./ElectricContact";
import { ElectricExploring } from "./ElectricExploring";
import { ElectricChangelog } from "./ElectricChangelog";
import { ElectricAccessibility } from "./ElectricAccessibility";
import { ElectricLicense } from "./ElectricLicense";
import { ElectricNotFound } from "./ElectricNotFound";
import { SiteHeader } from "./SiteHeader";
import { resolveHash, type View, type Theme } from "./navigation";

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
      view==="about" ? <ElectricAbout theme={theme} paused={paused} anchor={anchor}/> :
      view==="expertise" ? <ElectricExpertise theme={theme} paused={paused} anchor={anchor}/> :
      view==="engineering-practice" ? <ElectricEngineering paused={paused} theme={theme}/> :
      view==="open-source" ? <ElectricOpenSource theme={theme} paused={paused} anchor={anchor}/> :
      view==="research-observatory" ? <ElectricResearch paused={paused} anchor={anchor}/> :
      view==="repository-universe" ? <ElectricRepositoryUniverse theme={theme} paused={paused} anchor={anchor}/> :
      view==="hackathon-hall-of-fame" ? <ElectricHackathons paused={paused} anchor={anchor}/> :
      view==="publication-library" ? <ElectricPublications key={anchor?.startsWith("pl-volume-")?anchor:"publication-library"} paused={paused} anchor={anchor}/> :
      view==="developer-arcade" ? <ElectricArcade theme={theme} paused={paused} anchor={anchor}/> :
      view==="developer-lounge" ? <ElectricLounge paused={paused}/> :
      view==="contact-collaboration" ? <ElectricContact paused={paused}/> :
      view==="currently-exploring" ? <ElectricExploring paused={paused} anchor={anchor}/> :
      view==="website-changelog" ? <ElectricChangelog paused={paused} anchor={anchor}/> :
      view==="accessibility" ? <ElectricAccessibility paused={paused} theme={theme} toggleTheme={()=>manualTheme(theme==="nebula"?"aurora":"nebula")} toggleMotion={()=>setPaused(value=>!value)}/> :
      view==="license-attribution" ? <ElectricLicense paused={paused}/> :
      view==="not-found" ? <ElectricNotFound paused={paused} hash={hash}/> :
      <ElectricKnowledge key={anchor?.startsWith("kj-volume-")?anchor:"knowledge"} paused={paused} anchor={anchor}/> }
  </div>;
}


export { App };

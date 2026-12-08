import {useEffect,useMemo,useRef,useState,type ReactNode} from "react";
import {projects,technologies} from "./data";
import {mainPages} from "./navigation";
import "./electric.css";
import "./electric-control.css";

const base=import.meta.env.BASE_URL;
const profile="https://github.com/brajesh31-dev";
const portfolio="https://brajesh31.com";
const prefix="../../assets/developer-playground/";
const urls=import.meta.glob("../../assets/developer-playground/*.svg",{eager:true,query:"?url",import:"default"}) as Record<string,string>;
const raws=import.meta.glob("../../assets/developer-playground/*.svg",{eager:true,query:"?raw",import:"default"}) as Record<string,string>;
const stills=new Map<string,string>();
function staticArt(key:string){
  if(stills.has(key))return stills.get(key);
  if(!raws[key])return undefined;
  const doc=new DOMParser().parseFromString(raws[key],"image/svg+xml");
  doc.querySelectorAll("animate,animateTransform,animateMotion,set").forEach(n=>n.remove());
  const style=doc.createElementNS("http://www.w3.org/2000/svg","style");
  style.textContent="*{animation:none!important;transition:none!important}.moving{display:none!important}.still{display:inline!important}";
  doc.documentElement.append(style);
  const src="data:image/svg+xml;charset=utf-8,"+encodeURIComponent(new XMLSerializer().serializeToString(doc));
  stills.set(key,src);return src;
}
function Art({file,title,paused}:{file:string;title:string;paused:boolean}){
  const key=prefix+file;
  const src=useMemo(()=>paused?staticArt(key):urls[key],[key,paused]);
  const [failed,setFailed]=useState<string>();
  return <div className="bos-art">{src&&failed!==src?<img src={src} alt={title+" — original README artwork"} data-static={paused} loading="lazy" decoding="async" onError={()=>setFailed(src)}/>:<div className="bos-art-missing">{title}<br/>Original artwork unavailable.<a href={profile+"/brajesh31-dev/blob/main/assets/developer-playground/"+file} target="_blank" rel="noreferrer">View original ↗</a></div>}</div>;
}
export const commands=[
  ["help","Command list"],["about","Developer identity"],["projects","Flagship systems"],["skills","Engineering expertise"],["languages","Programming languages"],["journey","Developer Odyssey"],["achievements","Credentials and awards"],["github","GitHub profile"],["contact","Professional links"],["ls","List directories"],["pwd","Workspace path"],["whoami","Profile username"],["clear","Clear terminal"],
] as const;
const folders=[
  ["software","Applications & APIs","Full-stack products, interfaces and services.","#projects","Explore flagship projects"],
  ["ai-systems","Models & agents","Artificial intelligence, machine learning and intelligent systems.","#e-research","Explore AI research"],
  ["research","Experiments & papers","Research references, architectures and documented experiments.","#e-publications","Open publication library"],
  ["infrastructure","Cloud & DevOps","Delivery workflows, automation and infrastructure.","#e-engineering","Engineering in practice"],
  ["open-source","Libraries & tools","Public repositories, packages and contribution resources.","#e-open-source","Explore open source"],
  ["creative-lab","Design & motion","Creative interfaces, animated worlds and developer experiences.","#world","Enter Developer World"],
] as const;
const apps=[["terminal",">_","Terminal"],["explorer","▤","Explorer"],["code","</>","workspace.py"],["architecture","◇","Architecture"],["delivery","⑂","Delivery"],["info","ⓘ","System"]] as const;
type AppId=typeof apps[number][0];
const gallery=[
  ["Command center","Engineering Command Center","Personal engineering workstation and architecture.","command-center.svg"],
  ["Boot sequence","BrajeshOS Boot Sequence","Illustrative startup of the profile workspace.","boot-sequence.svg"],
  ["File explorer","Engineering File Explorer","Six conceptual engineering directories.","file-explorer.svg"],
] as const;
type PublicData={generatedAt:string;profile:{publicRepos:number;followers:number;following:number};repositories:{name:string;url:string;language:string|null;updatedAt:string}[];languages:Record<string,number>};
type Entry={command:string;answer:string;link?:[string,string]};
const links:Record<string,[string,string]>={projects:["View all flagship projects","#projects"],skills:["Technical expertise","#e-skills"],languages:["Language analytics","#analytics"],journey:["Explore the Odyssey","#journey"],achievements:["Visit the achievement museum","#museum"],github:["Open GitHub",profile],contact:["Open portfolio",portfolio]};
const codeLines=[
  ["# Engineering philosophy","comment"],["",""],["class Developer:","key"],['    name = "Brajesh Kumar"',""] ,['    username = "brajesh31-dev"',""] ,["    focus = [",""],['        "software engineering",',""] ,['        "artificial intelligence",',""] ,['        "open source"',""] ,["    ]",""],["",""],["    def build(self):","key"],['        return "Learn. Build. Share."',""] ,["",""],["# Illustrative profile code.","comment"],
] as const;
function Section({id,index,title,tone="",children}:{id:string;index:string;title:string;tone?:string;children:ReactNode}){
  return <section id={id} className={"e-section "+tone}><div className="e-wrap"><div className="e-section-label e-mono"><span><b>{index}</b>{title}</span><span>BrajeshOS / Profile edition</span></div>{children}</div></section>;
}
function Destination({href,children,className}:{href:string;children:ReactNode;className?:string}){
  return <a className={className} href={href} {...(href.startsWith("https://")?{target:"_blank",rel:"noreferrer"}:{})}>{children}</a>;
}
export function ElectricControl({paused,anchor}:{paused:boolean;anchor?:string}){
  const [app,setApp]=useState<AppId>("terminal");
  const [folder,setFolder]=useState(0);
  const [galleryIndex,setGalleryIndex]=useState(0);
  const [input,setInput]=useState("");
  const [history,setHistory]=useState<string[]>([]);
  const [cursor,setCursor]=useState(0);
  const [draft,setDraft]=useState("");
  const [entries,setEntries]=useState<Entry[]>([]);
  const [welcome,setWelcome]=useState(true);
  const [data,setData]=useState<PublicData|null>(null);
  const [error,setError]=useState(false);
  const inputRef=useRef<HTMLInputElement>(null);
  const outputRef=useRef<HTMLDivElement>(null);
  const focusNext=useRef(false);
  useEffect(()=>{
    const controller=new AbortController();
    fetch(base+"data/github-profile.json",{signal:controller.signal}).then(r=>{if(!r.ok)throw Error("Public data unavailable");return r.json()}).then((d:PublicData)=>{if(!d?.profile||!Array.isArray(d.repositories))throw Error("Invalid snapshot");setData(d)}).catch(()=>{if(!controller.signal.aborted)setError(true)});
    return()=>controller.abort();
  },[]);
  useEffect(()=>{if(outputRef.current)outputRef.current.scrollTop=outputRef.current.scrollHeight;if(app==="terminal"&&focusNext.current){inputRef.current?.focus({preventScroll:true});focusNext.current=false}},[entries,app,welcome]);
  useEffect(()=>{if(anchor==="bos-workspace")setApp("terminal")},[anchor]);
  const jump=(id:string)=>document.getElementById(id)?.scrollIntoView({block:"start",behavior:paused?"auto":"smooth"});
  const openTerminal=()=>{focusNext.current=true;setApp("terminal");jump("bos-workspace");if(app==="terminal"){inputRef.current?.focus({preventScroll:true});focusNext.current=false}};
  const openFolder=(i:number)=>{setFolder(i);setApp("explorer")};
  const run=(value:string,scroll=false)=>{
    const cmd=value.trim().toLowerCase();if(!cmd)return;
    const command=value.trim().slice(0,200);
    const next=[...history,command].slice(-100);
    setHistory(next);setCursor(next.length);setDraft("");setInput("");setApp("terminal");
    focusNext.current=true;
    if(scroll)jump("bos-workspace");
    if(cmd==="clear"){setEntries([]);setWelcome(false);if(app==="terminal"){inputRef.current?.focus({preventScroll:true});focusNext.current=false}return}
    const responses:Record<string,string>={
      help:"Available commands:\n"+commands.map(c=>c[0]).join(" · "),
      about:"Brajesh Kumar — software engineer, AI/ML builder and open-source contributor.",
      projects:projects.length+" curated flagship systems. Explore the engineering atlas.",
      skills:technologies.map(t=>t[0]).join(" · "),
      languages:data?Object.entries(data.languages??{}).sort((a,b)=>b[1]-a[1]).map(([name])=>name).join(" · "):"Python · TypeScript · JavaScript · PHP · SQL (profile examples)",
      journey:"Learning → building → AI/ML → open source → community → innovation.",
      achievements:"AWS · GitHub Copilot · GSSoC · Holopin · technical achievements.",
      github:profile,contact:"Portfolio: "+portfolio+"\nMedium: https://medium.com/@brajesh31",
      ls:folders.map(f=>f[0]+"/").join("\n"),pwd:"/developer-workspace",whoami:"brajesh31-dev",
    };
    setEntries(old=>[...old,{command,answer:Object.hasOwn(responses,cmd)?responses[cmd]:"Unknown command. Type help for the available local commands.",link:Object.hasOwn(links,cmd)?links[cmd]:undefined}].slice(-100));
  };
  const f=folders[folder];
  const g=gallery[galleryIndex];
  const metric=(value:number|undefined)=>typeof value==="number"?value.toLocaleString("en-US"):"—";
  const system=[["Operating environment","Browser-based profile"],["Identity","brajesh31-dev"],["Developer","Brajesh Kumar"],["Command execution","Local, predefined commands"],["Data access","Public profile information"],["Workspace files","Illustrative, read-only"],["Private infrastructure","Not connected"]];
  return <div className={"electric-home electric-control"+(paused?" e-paused":"")}>
    <main>
      <section className="bos-hero" id="bos-top"><div className="e-wrap">
        <div className="e-meta e-mono"><span><a href="#home">Home</a> / BrajeshOS</span><span>PAGE / 06</span></div>
        <div className="e-mono e-muted" style={{marginTop:28}}>Personal engineering workstation</div>
        <h1>Enter the<span>system.</span></h1>
        <div className="bos-intro"><p>Welcome to BrajeshOS. Explore my engineering workspace, navigate projects, discover technologies and interact with a developer-first command environment.</p><button className="e-button" onClick={openTerminal}>Launch workspace ↘</button></div>
        <div className="bos-window" id="bos-workspace">
          <div className="bos-windowbar"><span className="bos-dots" aria-hidden="true">●●●</span><span>BrajeshOS / Developer Workspace</span><span className="bos-profile">● PROFILE MODE</span></div>
          <div className="bos-desktop">
            <div className="bos-dock" role="group" aria-label="Workspace applications">{apps.map(([id,icon,label])=><button key={id} aria-label={"Open "+label} title={label} aria-pressed={app===id} onClick={()=>setApp(id)}>{icon}</button>)}</div>
            <aside className="bos-sidebar"><div className="bos-sidebar-title">EXPLORER</div><div style={{padding:6,color:"#dce7ff"}}>⌄ developer-workspace/</div>{folders.map((item,i)=><button className="bos-folder" key={item[0]} aria-pressed={app==="explorer"&&i===folder} onClick={()=>openFolder(i)}><span aria-hidden="true">▱</span>{item[0]}/</button>)}</aside>
            <div className="bos-main">
              <div className="bos-tabs" role="group" aria-label="Workspace tabs">{apps.slice(0,4).map(([id,,label])=><button key={id} aria-pressed={app===id} onClick={()=>setApp(id)}>{label}</button>)}</div>
              {app==="terminal"?<div className="bos-pane bos-terminal-pane"><div className="bos-output" role="log" aria-live="polite" ref={outputRef}>{welcome&&<div><strong style={{color:"#90a6ff"}}>BRAJESH OS / 031</strong>{"\nPersonal engineering environment\n\n[ OK ] Developer identity\n[ OK ] Workspace navigation\n[ OK ] Local command interpreter\n\nWelcome, Brajesh Kumar.\nType help to explore available commands."}</div>}{entries.map((e,i)=><div key={i}><div className="bos-command">bk@universe:~$ {e.command}</div><div>{e.answer}</div>{e.link&&<Destination href={e.link[1]}>{e.link[0]} ↗</Destination>}</div>)}</div>
                <form className="bos-form" onSubmit={e=>{e.preventDefault();run(input)}}><span>bk@universe:~$</span><input ref={inputRef} value={input} aria-label="Developer terminal command" placeholder="Type help..." autoComplete="off" spellCheck={false} maxLength={200} onChange={e=>setInput(e.target.value)} onKeyDown={e=>{if(e.key==="ArrowUp"){e.preventDefault();if(cursor===history.length)setDraft(input);const pos=Math.max(0,cursor-1);setCursor(pos);setInput(history[pos]??"")}else if(e.key==="ArrowDown"){e.preventDefault();const pos=Math.min(history.length,cursor+1);setCursor(pos);setInput(pos===history.length?draft:history[pos]??"")}}}/><button type="submit">Run ↵</button></form>
              </div>:<div className="bos-pane">
                {app==="explorer"&&<><div className="bos-pane-label">DEVELOPER-WORKSPACE / {f[0].toUpperCase()}</div><h3>{f[1]}</h3><p>{f[2]}</p><div className="bos-work-card"><strong>Public destination</strong><Destination href={f[3]}>{f[4]} ↗</Destination></div><div className="bos-work-card"><strong>Workspace directories</strong><div className="bos-inline-folders">{folders.map((item,i)=><button className="bos-folder" key={item[0]} aria-pressed={folder===i} onClick={()=>openFolder(i)}>{item[0]}/</button>)}</div></div></>}
                {app==="code"&&<><div className="bos-pane-label">WORKSPACE.PY / READ-ONLY EXAMPLE</div><h3>workspace.py</h3><pre className="bos-code">{codeLines.map(([line,kind],i)=><span key={i} style={{display:"block",color:kind==="comment"?"#91a5cc":kind==="key"?"#90a6ff":undefined}}>{String(i+1).padStart(2,"0")}  {line||" "}</span>)}</pre></>}
                {app==="architecture"&&<><div className="bos-pane-label">ENGINEERING CORE / ARCHITECTURE</div><h3>Connected systems.</h3><svg viewBox="0 0 340 200" width="100%" style={{maxHeight:245}} role="img" aria-label="Conceptual engineering domains connected to developer"><g stroke="#7899ef" fill="#17253f"><path d="M170 100L58 40M170 100L282 40M170 100L58 160M170 100L282 160" fill="none"/><rect x="5" y="16" width="106" height="48"/><rect x="229" y="16" width="106" height="48"/><rect x="5" y="136" width="106" height="48"/><rect x="229" y="136" width="106" height="48"/><circle cx="170" cy="100" r="36" fill="#3659ed"/></g><g fill="#e2eaff" fontSize="11" fontFamily="monospace" textAnchor="middle"><text x="170" y="104">DEV</text><text x="58" y="44">SOFTWARE</text><text x="282" y="44">AI SYSTEMS</text><text x="58" y="164">CLOUD</text><text x="282" y="164">OPEN SOURCE</text></g></svg><p>Conceptual map of engineering domains, not live infrastructure.</p></>}
                {app==="delivery"&&<><div className="bos-pane-label">DELIVERY / ENGINEERING WORKFLOW</div><h3>From code to release.</h3>{["Design & architecture","Implementation","Testing & review","Build & deployment","Maintenance & iteration"].map((name,i)=><div className="bos-work-card" key={name}><span style={{color:"#90a6ff"}}>{String(i+1).padStart(2,"0")} / </span>{name}</div>)}<p>Illustrative workflow, not live CI status.</p></>}
                {app==="info"&&<><div className="bos-pane-label">SYSTEM / PROFILE INFORMATION</div><h3>BrajeshOS</h3><pre className="bos-code">{"IDENTITY     brajesh31-dev\nOWNER        Brajesh Kumar\nENVIRONMENT  Browser\nMODE         Public profile\nFILES        Read-only\nSHELL        Local commands\nREMOTE EXEC  Disabled"}</pre><div className="bos-work-card"><strong>Workspace purpose</strong><p>Discover public engineering work without accessing personal infrastructure.</p></div></>}
              </div>}
            </div>
          </div>
          <div className="bos-status"><span>◈ brajesh31-dev | Public profile</span><span>{apps.find(a=>a[0]===app)?.[2]} / Local session</span><span>UTF-8 ✓</span></div>
        </div>
        <div className="bos-quick"><span className="e-mono e-muted">Quick commands</span>{["help","about","projects","ls","whoami","clear"].map(c=><button key={c} onClick={()=>run(c,true)}>{c}</button>)}</div>
        <div className="bos-safety">Interactive browser workspace. Commands navigate public profile information; they do not execute real shell programs.</div>
      </div></section>
      <Section id="bos-architecture" index="01" title="Engineering command center" tone="e-paper"><h2>Everything in<br/><em>one workspace.</em></h2><p>A visual representation of my engineering environment, from source code and architecture to automation and delivery.</p><div className="e-tabs" role="group" aria-label="Choose workspace artwork">{gallery.map((item,i)=><button key={item[0]} aria-pressed={i===galleryIndex} onClick={()=>setGalleryIndex(i)}>{item[0]}</button>)}</div><Art file={g[3]} title={g[1]} paused={paused}/><div className="e-scene-caption"><div><strong>{g[1]}</strong><small>{g[2]}</small></div><div><button className="e-tool" aria-label="Previous artwork" onClick={()=>setGalleryIndex(i=>(i+gallery.length-1)%gallery.length)}>←</button><button className="e-tool" aria-label="Next artwork" onClick={()=>setGalleryIndex(i=>(i+1)%gallery.length)}>→</button></div></div></Section>
      <Section id="bos-public" index="02" title="Public engineering signals"><h2>Connected to<br/><em>the code.</em></h2><div className="bos-signals">{[["Public repositories",data?.profile.publicRepos],["Followers",data?.profile.followers],["Following",data?.profile.following]].map(([label,value])=><div key={String(label)}><small>{label}</small><strong>{metric(typeof value==="number"?value:undefined)}</strong></div>)}</div><p className="e-source">{data?"Repository dataset generated "+new Date(data.generatedAt).toLocaleString("en-GB",{timeZone:"Asia/Kolkata"})+" IST. Snapshot values, not live system telemetry.":error?"Public repository data unavailable.":"Loading public repository snapshot…"}</p><div className="e-lines">{data?.repositories.slice(0,6).map((r,i)=><a className="e-row" key={r.name} href={r.url} target="_blank" rel="noreferrer"><span className="e-mono e-muted">{String(i+1).padStart(2,"0")}</span><div><strong>{r.name}</strong><small>{r.language??"Language not specified"} · Public repository</small></div><span className="e-arrow">↗</span></a>)}</div><div style={{marginTop:20}}><a className="e-button e-outline" href="#analytics">Full Developer Intelligence ↗</a></div></Section>
      <Section id="bos-commands" index="03" title="Command reference"><h2>Your keyboard.<br/><em>Your gateway.</em></h2><p>Select a command to run it in the workspace above, or enter commands directly in the terminal.</p><div className="bos-reference">{commands.map(([c,desc])=><button key={c} onClick={()=>run(c,true)}><code>$ {c}</code><small>{desc} ↗</small></button>)}</div></Section>
      <Section id="bos-files" index="04" title="Engineering file system" tone="e-paper"><div className="e-split"><div><h2>Organized<br/>by <em>curiosity.</em></h2><p>Software, AI systems, research, infrastructure, open source and creative engineering. Explore each directory as a curated collection of public work.</p><button className="e-button" onClick={()=>{setApp("explorer");jump("bos-workspace")}}>Open file explorer ↗</button></div><Art file="file-explorer.svg" title="Engineering File Explorer" paused={paused}/></div></Section>
      <Section id="bos-system" index="05" title="System information"><h2>Know the<br/><em>environment.</em></h2><dl className="bos-system">{system.map(([name,value])=><div key={name}><dt>{name}</dt><dd>{value}</dd></div>)}</dl></Section>
      <Section id="bos-play" index="06" title="The developer playground" tone="e-blue"><h2>Build seriously.<br/>Explore freely.</h2><p>The creative side of engineering: character workshops, contribution games, interactive worlds and the developer sanctuary.</p><div className="bos-playgrid">{[["rpg-workshop.svg","RPG Developer","#rpg"],["tetris-arcade.svg","Developer Arcade","#contributions"],["developer-sanctuary.svg","Developer Sanctuary","#e-playground"],["midnight-studio.svg","Midnight Coding Studio","#e-lounge"]].map(([file,title,href])=><article key={file}><Art file={file} title={title} paused={paused}/><h3>{title}</h3><a className="e-button e-outline" href={href}>Explore ↗</a></article>)}</div></Section>
      <Section id="bos-nextpage" index="07" title="Workspace applications"><h2>Open your<br/><em>next environment.</em></h2><div className="bos-applications">{[["projects","Project Atlas","Projects"],["analytics","Developer Intelligence","Analytics"],["rpg","RPG Workshop","Character"],["contributions","Contribution Universe","Games"],["world","Developer World","Environments"],["knowledge","Engineering Journal","Knowledge"]].map(([id,title,cat])=><a href={"#"+id} key={id}><span className="e-mono e-muted">{cat}</span><strong>{title}</strong><span className="e-arrow">↗</span></a>)}</div></Section>
    </main>
    <footer className="e-footer"><div className="e-wrap e-footer-inner"><div className="e-section-label e-mono"><span>Brajesh Kumar / Personal engineering environment</span><span>Always building.</span></div><h2>Keep the<br/><span>ideas running.</span></h2><p className="e-muted">Explore. Engineer. Automate. Share.</p><a href="#e-connect" className="e-button">Let's connect ↗</a><div className="e-footer-grid"><div><strong>Connect</strong><Destination href={portfolio}>Portfolio ↗</Destination><Destination href={profile}>GitHub ↗</Destination><Destination href="https://www.linkedin.com/in/brajesh-kumar-9b58651a8">LinkedIn ↗</Destination></div><div><strong>Workspace</strong>{[["bos-workspace","Terminal"],["bos-files","File explorer"],["bos-commands","Command reference"],["bos-system","System information"]].map(([id,label])=><a key={id} href={"#"+id}>{label}</a>)}</div><div><strong>Universe</strong>{mainPages.filter(p=>p.id!=="control").map(p=><a key={p.id} href={"#"+p.id}>{p.label}</a>)}</div><div><strong>Elsewhere</strong><Destination href="https://medium.com/@brajesh31">Medium ↗</Destination><Destination href="https://x.com/lord_Brajesh">X ↗</Destination><Destination href="https://getaiatlas.com/u/brajesh31-dev">AI Atlas ↗</Destination><Destination href="https://www.instagram.com/_brajesh31/">Instagram ↗</Destination></div></div><div className="e-signature" aria-hidden="true">brajesh<b>.</b>31</div><div className="e-footer-bottom"><span>© Brajesh Kumar</span><span>Electric Signature / BrajeshOS</span><a href={base+"sitemap.xml"}>Sitemap</a><a href="#bos-top">Back to top ↑</a></div></div></footer>
  </div>;
}

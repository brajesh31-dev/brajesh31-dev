import {useEffect,useMemo,useState,type ReactNode} from "react";
import studio from "../../assets/developer-playground/midnight-studio.svg?url";
import studioRaw from "../../assets/developer-playground/midnight-studio.svg?raw";
import sanctuary from "../../assets/developer-playground/developer-sanctuary.svg?url";
import sanctuaryRaw from "../../assets/developer-playground/developer-sanctuary.svg?raw";
import quoteHeader from "../../assets/developer-playground/quote-lounge-header.svg?url";
import quoteHeaderRaw from "../../assets/developer-playground/quote-lounge-header.svg?raw";
import quoteFooter from "../../assets/developer-playground/quote-lounge-footer.svg?url";
import quoteFooterRaw from "../../assets/developer-playground/quote-lounge-footer.svg?raw";
import {developerNotes,loungeLinks} from "./lounge-data";
import "./electric.css";
import "./electric-lounge.css";

const assetRoot="https://github.com/brajesh31-dev/brajesh31-dev/blob/main/assets/developer-playground/";
const scenes=[
 {title:"Midnight Coding Studio",file:"midnight-studio.svg",url:studio,raw:studioRaw,description:"A quiet place for late-night ideas, code and creativity."},
 {title:"Developer Sanctuary",file:"developer-sanctuary.svg",url:sanctuary,raw:sanctuaryRaw,description:"Step away from the editor and make room for the next idea."}
] as const;
const noteArt=[
 {title:"Original quote lounge header",file:"quote-lounge-header.svg",url:quoteHeader,raw:quoteHeaderRaw},
 {title:"Original quote lounge footer",file:"quote-lounge-footer.svg",url:quoteFooter,raw:quoteFooterRaw}
] as const;
type Artwork={title:string;file:string;url:string;raw:string};
const stills=new Map<string,string>();
function stillArt(art:Artwork){
 const cached=stills.get(art.file);if(cached)return cached;
 const doc=new DOMParser().parseFromString(art.raw,"image/svg+xml");
 if(doc.documentElement.localName!=="svg")return undefined;
 doc.querySelectorAll("animate,animateTransform,animateMotion,set").forEach(el=>el.remove());
 const style=doc.createElementNS("http://www.w3.org/2000/svg","style");
 style.textContent="*{animation:none!important;transition:none!important}.moving{display:none!important}.still{display:inline!important}";
 doc.documentElement.append(style);
 const src="data:image/svg+xml;charset=utf-8,"+encodeURIComponent(new XMLSerializer().serializeToString(doc));
 stills.set(art.file,src);return src;
}
function Art({art,paused,label}:{art:Artwork;paused:boolean;label?:string}){
 const src=useMemo(()=>paused?stillArt(art):art.url,[art,paused]);
 const [failed,setFailed]=useState<string>();
 return <div className="dl-art">{src&&failed!==src?<img src={src} alt={art.title+" — original profile artwork"} decoding="async" loading="lazy" onError={()=>setFailed(src)}/>:<div className="dl-art-fallback"><strong>{art.title}</strong><p>Artwork unavailable.</p><a href={assetRoot+art.file} target="_blank" rel="noreferrer">View original ↗</a></div>}{label&&<span className="dl-art-label e-mono">{label}</span>}</div>
}
function Section({id,index,title,tag,children}:{id:string;index:string;title:string;tag:string;children:ReactNode}){
 return <section className="e-section" id={id}><div className="e-wrap"><div className="e-section-label e-mono"><span><b>{index}</b>{title}</span><span>{tag}</span></div>{children}</div></section>
}
const modes=[{name:"Focus",minutes:25},{name:"Short break",minutes:5},{name:"Long break",minutes:15}] as const;
const timeLabel=(seconds:number)=>String(Math.floor(seconds/60)).padStart(2,"0")+":"+String(seconds%60).padStart(2,"0");
function FocusDesk(){
 const [mode,setMode]=useState(0),[remaining,setRemaining]=useState(1500),[deadline,setDeadline]=useState<number|null>(null);
 const duration=modes[mode].minutes*60;
 useEffect(()=>{
  if(deadline===null)return;
  const tick=()=>{const seconds=Math.max(0,Math.ceil((deadline-Date.now())/1000));setRemaining(seconds);if(seconds===0)setDeadline(null)};
  tick();const interval=window.setInterval(tick,250);return()=>window.clearInterval(interval);
 },[deadline]);
 const reset=(next=mode)=>{setDeadline(null);setMode(next);setRemaining(modes[next].minutes*60)};
 const toggle=()=>{if(deadline!==null){setRemaining(Math.max(0,Math.ceil((deadline-Date.now())/1000)));setDeadline(null)}else{const seconds=remaining||duration;setRemaining(seconds);setDeadline(Date.now()+seconds*1000)}};
 const status=deadline!==null?"Session in progress":remaining===0?"Session complete":remaining===duration?"Ready to focus":"Session paused";
 return <div className="dl-panel dl-focus" id="dl-focus"><span className="e-mono dl-accent">Focus / workspace</span><h3>Quiet productivity.</h3><div className="dl-tabs" role="group" aria-label="Session duration">{modes.map((m,i)=><button key={m.name} aria-pressed={mode===i} onClick={()=>reset(i)}>{m.name} · {m.minutes}m</button>)}</div><div className="dl-clock" role="timer" aria-label="Time remaining">{timeLabel(remaining)}</div><div className="dl-status e-mono" role="status">{status}</div><div className="dl-progress" role="progressbar" aria-label="Session time remaining" aria-valuemin={0} aria-valuemax={duration} aria-valuenow={remaining}><span style={{width:remaining/duration*100+"%"}}/></div><div className="e-actions"><button className="e-button" onClick={toggle}>{deadline!==null?"Pause":remaining===0?"Start again":remaining===duration?"Start session":"Resume"}</button><button className="e-button e-outline" onClick={()=>reset()}>Reset ↻</button></div><p style={{textAlign:"center",margin:"20px 0 0",fontSize:13}}>One idea. One task. One moment at a time. The timer runs locally while this page is open.</p></div>
}
export function ElectricLounge({paused}:{paused:boolean}){
 const [scene,setScene]=useState(0),[note,setNote]=useState(0),[copied,setCopied]=useState("");
 const selected=scenes[scene];
 const move=(delta:number)=>{setNote(i=>(i+delta+developerNotes.length)%developerNotes.length);setCopied("")};
 const copy=async()=>{try{await navigator.clipboard.writeText(developerNotes[note]);setCopied("Copied ✓")}catch{setCopied("Select the note to copy it.")}};
 return <div className={"electric-home dl-page"+(paused?" e-paused":"")}><main>
 <section className="e-hero dl-hero" id="dl-top"><div className="e-wrap"><div className="e-meta e-mono"><span>Universe / Experiences / Developer Lounge</span><span>Page 20 / 40</span></div><div className="dl-hero-grid"><div><span className="e-mono dl-accent"><span className="e-dot"/>The developer sanctuary</span><h1>Between<br/>the <em>commits.</em></h1><p>A quiet corner of my engineering universe. A place for curiosity, late-night ideas, creative experiments and the moments between building something meaningful.</p><div className="e-actions"><a className="e-button" href="#dl-studio">Enter the studio ↓</a><a className="e-button e-outline" href="#dl-notes">Developer notes ↗</a></div></div><Art art={scenes[0]} paused={paused} label="Code / Coffee / Creativity"/></div></div></section>
 <div className="dl-strip"><div className="e-wrap e-mono"><span className="dl-accent">The other side of engineering</span><span>Curiosity · Creativity · Focus</span><span>Studio open</span></div></div>
 <Section id="dl-studio" index="01" title="Immersive environments" tag="Lounge / Studio"><h2>Your corner of <em>the universe.</em></h2><p>Choose an environment, settle in and make space for the next idea.</p><div className="dl-studio"><div><div className="dl-tabs" role="group" aria-label="Choose original artwork">{scenes.map((s,i)=><button key={s.file} aria-pressed={scene===i} onClick={()=>setScene(i)}>{s.title}</button>)}</div><Art art={selected} paused={paused} label={"Environment 0"+(scene+1)}/><div className="dl-caption"><div><strong>{selected.title}</strong><p style={{margin:0,fontSize:13}}>{selected.description}</p></div><a className="e-textlink" href={assetRoot+selected.file} target="_blank" rel="noreferrer">Original artwork ↗</a></div></div><FocusDesk/></div></Section>
 <Section id="dl-notes" index="02" title="Developer notes" tag="Always learning"><h2>Thoughts worth <em>keeping.</em></h2><div className="dl-note"><div><span className="e-mono">Between the commits / Engineering notes</span><div className="dl-quote-mark" aria-hidden="true">“</div><blockquote aria-live="polite">{developerNotes[note]}</blockquote></div><div className="dl-caption"><span className="e-mono">Note {String(note+1).padStart(2,"0")} / {String(developerNotes.length).padStart(2,"0")}</span><div className="e-actions"><button className="e-button e-outline" onClick={()=>move(-1)} aria-label="Previous developer note">←</button><button className="e-button e-outline" onClick={copy}>Copy</button><button className="e-button e-outline" onClick={()=>move(1)}>Next note →</button></div></div><span role="status">{copied}</span></div><div className="dl-artwork-pair">{noteArt.map(art=><Art key={art.file} art={art} paused={paused}/>)}</div></Section>
 <Section id="dl-explore" index="03" title="Outside the editor" tag="Explore / Learn / Create"><h2>More than <em>lines of code.</em></h2><div className="dl-grid">{[{num:"01 / Life Between Commits",symbol:"▷",title:"Life between commits.",desc:"Explore the personal and creative side of the developer journey.",href:loungeLinks.youtube,link:"Explore YouTube",external:true},{num:"02 / Writing & ideas",symbol:"✎",title:"Ideas in the open.",desc:"Engineering articles, technical observations and lessons from building software.",href:loungeLinks.medium,link:"Explore Medium",external:true},{num:"03 / Creative play",symbol:"✳",title:"Learn by playing.",desc:"Interactive engineering environments, experiments and developer-themed games.",href:"#developer-arcade",link:"Enter Developer Arcade",external:false}].map(item=><article className="dl-card" key={item.num}><span className="e-mono dl-accent">{item.num}</span><div className="dl-symbol" aria-hidden="true">{item.symbol}</div><h3>{item.title}</h3><p>{item.desc}</p><a className="e-textlink" href={item.href} target={item.external?"_blank":undefined} rel={item.external?"noreferrer":undefined}>{item.link} ↗</a></article>)}</div></Section>
 <Section id="dl-mindset" index="04" title="The developer mindset" tag="Engineering / Reflection"><h2>Stay curious.<br/><em>Keep building.</em></h2><div className="dl-grid">{[["01 / Curiosity","Ask better questions.","Explore how things work, not just how to use them."],["02 / Craft","Build with intention.","Balance useful functionality with thoughtful engineering."],["03 / Growth","Keep learning.","Treat every project as an opportunity to discover something new."]].map(([tag,title,desc])=><article className="dl-panel" key={tag}><span className="e-mono dl-accent">{tag}</span><h3>{title}</h3><p style={{marginBottom:0}}>{desc}</p></article>)}</div></Section>
 <Section id="dl-next" index="05" title="Connected experiences" tag="Continue exploring"><h2>Continue your <em>journey.</em></h2><div className="dl-next">{[["Workspace / 06","BrajeshOS","Return to the command center.","#control"],["Knowledge / 10","Engineering Journal","Explore ideas and research.","#knowledge"],["Odyssey / 03","Developer Journey","Discover the bigger picture.","#journey"]].map(([tag,title,desc,href])=><a key={href} href={href}><span className="e-mono e-muted">{tag}</span><strong>{title} ↗</strong><span className="e-muted">{desc}</span></a>)}</div></Section>
 </main><footer className="dl-footer" id="dl-footer"><div className="e-wrap"><div className="dl-footer-grid"><div><span className="e-mono dl-accent">Developer Universe / 031</span><h2>Build things<br/>that <em>matter.</em></h2><p className="e-muted">Brajesh Kumar — software engineering, intelligence and creative technology.</p></div><nav aria-label="Explore the universe"><strong>Explore the universe</strong><a href="#world">Developer World</a><a href="#projects">Flagship Projects</a><a href="#knowledge">Engineering Journal</a><a href="#e-gateway">Visitor Gateway</a></nav><nav aria-label="Connect"><strong>Connect</strong><a href={loungeLinks.github} target="_blank" rel="noreferrer">GitHub ↗</a><a href={loungeLinks.portfolio} target="_blank" rel="noreferrer">Portfolio ↗</a><a href={loungeLinks.medium} target="_blank" rel="noreferrer">Medium ↗</a><a href={loungeLinks.portfolio+"/#contact"} target="_blank" rel="noreferrer">Contact ↗</a></nav></div><div className="dl-footline e-mono e-muted"><span>© {new Date().getFullYear()} Brajesh Kumar</span><span>Code. Coffee. Creativity.</span><a href="#dl-top">↑ Top</a></div></div></footer></div>
}

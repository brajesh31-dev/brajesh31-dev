import { useMemo, useState, type ReactNode } from "react";
import { journey } from "./data";
import { mainPages } from "./navigation";
import "./electric.css";
import "./electric-journey.css";

const urls = import.meta.glob("../../assets/developer-odyssey/*.svg", { eager: true, query: "?url", import: "default" }) as Record<string,string>;
const sources = import.meta.glob("../../assets/developer-odyssey/*.svg", { eager: true, query: "?raw", import: "default" }) as Record<string,string>;
const prefix = "../../assets/developer-odyssey/";
const artTitles = {
  "engineering-expedition": "The Engineering Expedition",
  "seven-worlds": "Seven Worlds of Engineering",
  "coding-mountain": "Coding Mountain — The Ascent Never Ends",
  "engineering-evolution": "The Engineering Evolution",
  "road-ahead": "The Road Ahead — Never Stop Building",
} as const;
type ArtId = keyof typeof artTitles;
function freezeSvg(raw: string) {
  const doc = new DOMParser().parseFromString(raw,"image/svg+xml");
  doc.querySelectorAll("animate,animateTransform,animateMotion,set").forEach(node=>node.remove());
  const style=doc.createElementNS("http://www.w3.org/2000/svg","style");
  style.textContent="*{animation:none!important;transition:none!important}.moving{display:none!important}.still{display:inline!important}";
  doc.documentElement.append(style);
  return "data:image/svg+xml;charset=utf-8,"+encodeURIComponent(new XMLSerializer().serializeToString(doc));
}
function Art({id,paused,lazy=true}:{id:ArtId;paused:boolean;lazy?:boolean}){
  const path=prefix+id+".svg";
  const src=useMemo(()=>paused?freezeSvg(sources[path]):urls[path],[paused,path]);
  return <figure className={"ej-art ej-art-"+id}><img src={src} alt={artTitles[id]+" — original README artwork"} data-art={id} data-static={paused} loading={lazy?"lazy":"eager"} decoding="async"/></figure>;
}
const worlds = [
  ["Foundations","The Beginning","Languages, logic and problem solving.",journey[0][2],"#e-skills"],
  ["Software Engineering","The Builder","Applications, APIs and architecture.",journey[2][2],"#projects"],
  ["Intelligent Systems","The Intelligence Era","AI, machine learning and language models.",journey[3][2],"#e-research"],
  ["Platform Engineering","The Systems Engineer","Cloud, DevOps and infrastructure.",["Docker","CI/CD","Deployment"],"#e-engineering"],
  ["Research & Innovation","The Researcher","Models, experiments and emerging architectures.",journey[8][2],"#e-research"],
  ["Open Source","The Contributor","Libraries, shared tools and collaboration.",journey[5][2],"#e-open-source"],
  ["Community & Growth","The Community Builder","Hackathons, communities and knowledge sharing.",["Writing","Hackathons","XR"],"#museum"],
] as const;
const checkpoints = [
  ["Base Camp / Foundations","Logic and problem solving.","Foundations"],
  ["Engineering Ridge","Software architecture.","Engineering"],
  ["Intelligence Crossing","Models, algorithms and AI.","Intelligence"],
  ["Research Pass","Experiment, evaluate and refine.","Research"],
  ["The Summit / Ship","Deploy, contribute and share.","Ship"],
];
const lifecycle=[["Ideate","Concept & design"],["Develop","Code & applications"],["Engineer","Systems & automation"],["Validate","Testing & reliability"],["Deploy","Delivery & iteration"]];
const future=[["Explore","Research & innovation","Investigate new architectures and emerging ideas."],["Improve","Engineering craft","Refine the way systems are designed, evaluated and delivered."],["Innovate","Open-source building","Explore opportunities to build and collaborate."]];
const num=(i:number)=>String(i+1).padStart(2,"0");
function Section({id,index,label,tag,tone="",children}:{id:string;index:number;label:string;tag:string;tone?:string;children:ReactNode}){
  return <section id={id} className={"e-section "+tone}><div className="e-wrap"><div className="e-section-label e-mono"><span><b>{num(index)}</b>{label}</span><span>{tag}</span></div>{children}</div></section>;
}
function Tags({items}:{items:readonly string[]}){return <div className="e-tags">{items.map(t=><span key={t}>{t}</span>)}</div>;}
function Destinations({items}:{items:string[][]}){return <div className="ej-destinations">{items.map(([tag,title,description,href])=><a key={title} href={href}><span className="e-mono ej-accent">{tag}</span><strong>{title}</strong><small>{description}</small><span className="ej-accent">Explore ↗</span></a>)}</div>;}
export function ElectricJourney({paused,anchor}:{paused:boolean;anchor?:string}){
  const [world,setWorld]=useState(0);
  const [expanded,setExpanded]=useState<number|null>(()=>{const m=anchor?.match(/^ej-chapter-(\d+)$/);return m?Number(m[1]):0;});
  const [showWorlds,setShowWorlds]=useState(false);
  const [checkpoint,setCheckpoint]=useState(0);
  const active=worlds[world];
  // The chapter anchor from global search also reveals the corresponding chapter.
  const linkedChapter=anchor?.match(/^ej-chapter-(\d+)$/);
  const [previousAnchor,setPreviousAnchor]=useState(anchor);
  if(previousAnchor!==anchor){setPreviousAnchor(anchor);if(linkedChapter)setExpanded(Number(linkedChapter[1]));}
  const openChapter=linkedChapter&&previousAnchor!==anchor?Number(linkedChapter[1]):expanded;
  return <div className={"electric-home electric-journey"+(paused?" e-paused":"")}>
    <main>
      <section id="ej-top" className="e-hero ej-hero"><div className="e-wrap">
        <div className="e-meta e-mono"><span><a href="#home">Home</a> / Developer Journey</span><span className="ej-accent">The Odyssey / 03</span></div>
        <div className="e-mono e-muted ej-kicker">Brajesh Kumar — The Engineering Expedition</div>
        <h1>The ascent<br/><span>never ends.</span></h1>
        <div className="ej-hero-intro"><p>From learning the foundations of programming to building intelligent systems, exploring research and contributing to the developer community. One continuous journey of discovery.</p><a className="e-button" href="#ej-worlds">Begin the expedition ↓</a></div>
        <div className="ej-expedition"><Art id="engineering-expedition" paused={paused} lazy={false}/><aside className="ej-expedition-panel"><div className="e-mono ej-accent">Expedition / 01</div><h3>Seven regions.<br/>One journey.</h3><p>Navigate the disciplines that shape my engineering approach.</p><div className="ej-route-list">{worlds.map((w,i)=><a key={w[0]} href="#ej-worlds" onClick={()=>setWorld(i)}><span className="e-mono ej-accent">{num(i)}</span>{w[0]} <span>↗</span></a>)}</div><small className="e-mono e-muted">A thematic journey · not a dated career history</small></aside></div>
        <div className="ej-facts">{[[worlds.length,"Engineering worlds"],[journey.length,"Journey chapters"],[Object.keys(artTitles).length,"Original visual experiences"]].map(([n,label])=><div key={label}><strong>{String(n).padStart(2,"0")}</strong><span>{label}</span></div>)}</div>
      </div></section>
      <div className="e-band" aria-hidden="true"><div className="e-ticker">{[0,1].map(i=><span key={i}>LEARN &nbsp; ✳ &nbsp; BUILD &nbsp; ✳ &nbsp; EXPERIMENT &nbsp; ✳ &nbsp; SHIP &nbsp; ✳ &nbsp; SHARE &nbsp; ✳ &nbsp;</span>)}</div></div>
      <Section id="ej-worlds" index={0} label="Seven worlds of engineering" tag="Interactive chapters">
        <div className="e-intro"><h2>Many disciplines.<br/>One <em>direction.</em></h2><p>Choose a world to explore its focus, technologies and related areas of work.</p></div>
        <div className="ej-world-select"><div className="ej-world-menu" role="group" aria-label="Engineering worlds">{worlds.map((w,i)=><button key={w[0]} aria-pressed={i===world} onClick={()=>setWorld(i)}><span className="e-mono e-muted">{num(i)}</span><span><strong>{w[0]}</strong><small>{w[1]}</small></span><span className="ej-accent">↗</span></button>)}</div><div className="ej-world-detail" aria-live="polite"><div><div className="ej-world-no" aria-hidden="true">{num(world)}.</div><div className="e-mono ej-accent">{active[1]}</div><h3>{active[0]}</h3><p>{active[2]}</p><Tags items={active[3]}/></div><a className="e-textlink" href={active[4]}>Explore related work ↗</a></div></div>
        <button className="ej-reveal" aria-expanded={showWorlds} aria-controls="ej-seven-art" onClick={()=>setShowWorlds(v=>!v)}>View the original Seven Worlds artwork <span>{showWorlds?"−":"+"}</span></button>
        {showWorlds&&<div id="ej-seven-art"><Art id="seven-worlds" paused={paused}/></div>}
      </Section>
      <Section id="ej-timeline" index={1} label="The engineering journey" tag="Ten chapters" tone="e-paper">
        <h2>Every step<br/>builds the <em>next.</em></h2><p>Explore the existing journey chapters, from learning foundations to future exploration. Select a chapter to reveal its details.</p>
        <div className="ej-timeline">{journey.map(([title,description,tools],i)=><article key={title} id={"ej-chapter-"+i}><button aria-expanded={openChapter===i} aria-controls={"ej-chapter-detail-"+i} onClick={()=>setExpanded(v=>v===i?null:i)}><span className="e-mono e-muted">CH / {num(i)}</span><strong>{title}</strong><span className="ej-accent">{openChapter===i?"−":"+"}</span></button><div id={"ej-chapter-detail-"+i} className="ej-chapter-detail" hidden={openChapter!==i}><p>{description}</p><Tags items={tools}/></div></article>)}</div>
        <div className="e-mono e-muted" style={{marginTop:20}}>Thematic development path · no invented dates or proficiency scores</div>
      </Section>
      <Section id="ej-mountain" index={2} label="The coding mountain" tag="Growth / continuous">
        <h2>Higher with<br/>every <em>challenge.</em></h2><p>Progress is the continuous process of learning, engineering, experimenting and delivering.</p>
        <div className="ej-mountain"><Art id="coding-mountain" paused={paused}/><div className="ej-checkpoints" role="group" aria-label="Mountain checkpoints">{checkpoints.map((c,i)=><button key={c[0]} aria-pressed={checkpoint===i} onClick={()=>setCheckpoint(i)}><small className="e-mono ej-accent">{num(i)}</small><strong>{c[2]}</strong></button>)}</div><div className="ej-checkpoint-detail" aria-live="polite"><strong>{checkpoints[checkpoint][0]}</strong><p>{checkpoints[checkpoint][1]}</p></div></div>
        <div className="ej-caption"><strong>The Coding Mountain</strong><span className="e-mono e-muted">Original animated README artwork</span></div>
      </Section>
      <Section id="ej-evolution" index={3} label="The engineering evolution" tag="Idea → reality" tone="e-blue">
        <h2>Ideas don't<br/>ship themselves.</h2><p>Explore the software delivery lifecycle, from concept and design through validation, deployment and iteration.</p><Art id="engineering-evolution" paused={paused}/>
        <div className="ej-process">{lifecycle.map(([title,description],i)=><article key={title}><span className="e-mono">Step / {num(i)}</span><strong>{title}</strong><small>{description}</small></article>)}</div><a className="e-button ej-white" href="#engineering-practice">Engineering in practice ↗</a>
        <div className="e-mono" style={{marginTop:14}}>Illustrative delivery lifecycle · not live test results</div>
      </Section>
      <Section id="ej-evidence" index={4} label="From journey to practice" tag="Explore the work">
        <h2>Not just learning.<br/><em>Building.</em></h2><p>Connect the journey to the actual project exhibition, original achievements and open-source activity.</p><Destinations items={[["01 / Build","Flagship Projects","Products, applications and intelligent systems.","#projects"],["02 / Achieve","Achievement Museum","Original badges, credentials and milestones.","#museum"],["03 / Share","Contribution Universe","Explore the visual record of open-source activity.","#contributions"]]}/>
      </Section>
      <Section id="ej-future" index={5} label="The road ahead" tag="To be continued">
        <h2>Never stop<br/><em>building.</em></h2><p>The next frontier is open-ended: new experiments, open questions and opportunities to improve.</p><Art id="road-ahead" paused={paused}/>
        <div className="ej-future">{future.map(([tag,title,description],i)=><article key={title}><span className="e-mono ej-accent">{num(i)} / {tag}</span><strong>{title}</strong><p>{description}</p></article>)}</div><a className="e-button" href="#e-now">See what I'm exploring ↗</a>
      </Section>
      <Section id="ej-next" index={6} label="Continue exploring" tag="Universe index" tone="e-paper">
        <h2>The journey<br/>continues <em>here.</em></h2><Destinations items={[["Previous / 02","Developer World","Engineering environments","#world"],["Next / 04","Flagship Projects","Ideas made real","#projects"],["Discover","Research Observatory","Intelligent systems","#e-research"]]}/>
      </Section>
    </main>
    <footer className="e-footer"><div className="e-wrap e-footer-inner"><div className="e-section-label e-mono"><span>Brajesh Kumar / Developer Universe</span><span>Always building.</span></div><h2>The best work<br/>is still <span>ahead.</span></h2><p className="e-muted">Engineering, curiosity and continuous discovery.</p><a className="e-button" href="#e-connect">Let's connect ↗</a>
      <div className="e-footer-grid"><div><strong>Navigate</strong>{mainPages.slice(0,5).map(p=><a key={p.id} href={"#"+p.id}>{p.title}</a>)}</div><div><strong>Explore</strong>{mainPages.slice(5).map(p=><a key={p.id} href={"#"+p.id}>{p.title}</a>)}</div><div><strong>Journey</strong><a href="#ej-worlds">Seven Worlds</a><a href="#ej-timeline">Journey chapters</a><a href="#ej-mountain">Coding Mountain</a><a href="#ej-evolution">Engineering Evolution</a><a href="#ej-future">Road Ahead</a></div><div><strong>Connect</strong>{[["Portfolio","https://brajesh31.com"],["GitHub","https://github.com/brajesh31-dev"],["Medium","https://medium.com/@brajesh31"],["AI Atlas","https://getaiatlas.com/u/brajesh31-dev"]].map(([name,url])=><a key={name} href={url} target="_blank" rel="noreferrer">{name} ↗</a>)}</div></div>
      <div className="e-signature" aria-hidden="true">brajesh<b>.</b>31</div><div className="e-footer-bottom"><span>© Brajesh Kumar</span><span>Electric Signature / Journey</span><a href={import.meta.env.BASE_URL+"sitemap.xml"}>Sitemap</a><a href="#ej-top">Back to top ↑</a></div></div></footer>
  </div>;
}

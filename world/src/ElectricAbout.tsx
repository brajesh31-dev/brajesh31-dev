import wakaConfig from "../../profile-system/config/integrations/wakatime.json";
import {useEffect,useState,type ReactNode} from "react";
import {mainPages,type Theme} from "./navigation";
import "./electric.css";
import "./electric-about.css";

const base=import.meta.env.BASE_URL;
const profile="https://github.com/brajesh31-dev";
const repo=profile+"/brajesh31-dev";
const portfolio="https://brajesh31.com";
const linkedin="https://www.linkedin.com/in/brajesh31/";
const portraitAssets=import.meta.glob("./assets/identity/20260718_163641.jpg",{eager:true,query:"?url",import:"default"}) as Record<string,string>;
const portrait=portraitAssets["./assets/identity/20260718_163641.jpg"];
const paths=import.meta.glob(["../../profile-system/generated/about/engineering-mindset/*/mindset.svg","../../assets/developer-odyssey/engineering-expedition.svg"],{eager:true,query:"?url",import:"default"}) as Record<string,string>;
const staticCache=new Map<string,Promise<string>>();
function still(url:string){
  const found=staticCache.get(url);if(found)return found;
  const task=fetch(url).then(r=>{if(!r.ok)throw Error("Artwork unavailable");return r.text()}).then(raw=>{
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
function Art({path,title,paused}:{path:string;title:string;paused:boolean}){
  const url=paths["../../"+path];
  const [staticSrc,setStaticSrc]=useState<{url:string;src:string}|null>(null);
  const [failed,setFailed]=useState<string>();
  useEffect(()=>{let current=true;if(paused&&url)still(url).then(src=>{if(current)setStaticSrc({url,src})}).catch(()=>{});return()=>{current=false}},[paused,url]);
  const src=paused?(staticSrc&&staticSrc.url===url?staticSrc.src:undefined):url;
  return <div className="ab-art">{src&&failed!==src?<img src={src} alt={title+" — original README artwork"} data-static={paused} loading="lazy" decoding="async" onError={()=>setFailed(src)}/>:<div className="ab-fallback"><strong>{title}</strong><div>{paused?"Motion paused.":"Original artwork unavailable."}</div><a href={repo+"/blob/main/"+path} target="_blank" rel="noreferrer">View original ↗</a></div>}</div>;
}
const principles=[
  ["Explore","Curiosity before assumptions.","Question, investigate and discover new possibilities.",["QUESTION","DISCOVER","UNDERSTAND"]],
  ["Engineer","Purpose before complexity.","Design reliable systems that solve meaningful problems.",["DESIGN","DEVELOP","REFINE"]],
  ["Create","Imagination beyond boundaries.","Experiment with ideas and challenge conventional approaches.",["IMAGINE","EXPERIMENT","INNOVATE"]],
  ["Evolve","Progress over perfection.","Learn continuously, adapt and become a better engineer.",["LEARN","ADAPT","IMPROVE"]],
] as const;
const social=[
  ["Portfolio","↗",portfolio],["GitHub","GH",profile],["LinkedIn","in",linkedin],
  ["YouTube","▶","https://www.youtube.com/@lifebetweencommit"],["X","𝕏","https://x.com/lord_Brajesh"],
  ["Medium","M","https://medium.com/@brajesh31"],["AI Atlas","A","https://getaiatlas.com/u/brajesh31-dev"],
  ["Instagram","◎","https://www.instagram.com/_brajesh31/"],["WakaTime","W",wakaConfig.profileUrl],
] as const;
const focus=[
  ["Software","</>","Full-Stack Engineering","Applications, services, APIs and meaningful user experiences.","#projects","Explore my projects"],
  ["Intelligence","✳","Artificial Intelligence","Machine learning, intelligent agents, models and research-driven systems.","#e-research","Explore AI research"],
  ["Systems","⌘","Developer Experience","Tools, reusable libraries and automation that simplify engineering.","#control","Enter BrajeshOS"],
  ["Community","⑂","Open Source","Public engineering, collaborative development and shared knowledge.",profile+"?tab=repositories","Explore repositories"],
] as const;
const num=(i:number)=>String(i+1).padStart(2,"0");
function Section({id,index,title,tone="",children}:{id:string;index:string;title:string;tone?:string;children:ReactNode}){
  return <section id={id} className={"e-section "+tone}><div className="e-wrap"><div className="e-section-label e-mono"><span><b>{index}</b>{title}</span><span>The person behind the code</span></div>{children}</div></section>;
}
function Destination({href,children,className}:{href:string;children:ReactNode;className?:string}){
  return <a className={className} href={href} {...(href.startsWith("https://")?{target:"_blank",rel:"noreferrer"}:{})}>{children}</a>;
}
export function ElectricAbout({theme,paused,anchor}:{theme:Theme;paused:boolean;anchor?:string}){
  const [selected,setSelected]=useState(0);
  const [portraitFailed,setPortraitFailed]=useState(false);
  useEffect(()=>{if(anchor?.startsWith("ab-principle-")){const i=Number(anchor.slice("ab-principle-".length));if(Number.isInteger(i)&&i>=0&&i<principles.length)setSelected(i)}},[anchor]);
  const p=principles[selected];
  return <div className={"electric-home electric-about"+(paused?" e-paused":"")}>
    <main>
      <section id="ab-top" className="ab-hero"><div className="e-wrap">
        <div className="e-meta e-mono"><span><a href="#home">Home</a> / About Me</span><span>PAGE / 11</span></div>
        <div className="ab-hero-grid"><div className="ab-copy"><span className="e-mono e-muted">The person behind the code</span><h1>Hey, I'm<span>Brajesh.</span></h1><p>I build software at the intersection of artificial intelligence, full-stack engineering and developer experience.</p><p>Driven by curiosity. Grounded in engineering. Always exploring what comes next.</p><div className="e-actions"><a className="e-button" href="#ab-story">Get to know me ↓</a><Destination className="e-button e-outline" href={portfolio}>Portfolio ↗</Destination></div></div>
        <figure className="ab-portrait">{portrait&&!portraitFailed?<img src={portrait} alt="Original personal portrait supplied by Brajesh Kumar" decoding="async" fetchPriority="high" onError={()=>setPortraitFailed(true)}/>:<div className="ab-fallback">Original personal photograph unavailable.</div>}<span className="ab-portrait-label e-mono">Identity / 031</span><figcaption><strong>Brajesh Kumar</strong><small className="e-mono">Software · AI · Open Source</small></figcaption></figure></div>
        <div className="ab-hero-foot e-meta e-mono"><span>Building with purpose.</span><span>India / brajesh31-dev</span></div>
      </div></section>
      <div className="e-band" aria-hidden="true"><div className="e-ticker">{[0,1].map(i=><span key={i}>EXPLORE CONTINUOUSLY ✳ CREATE FEARLESSLY ✳ EVOLVE ENDLESSLY ✳ &nbsp;</span>)}</div></div>
      <Section id="ab-story" index="01" title="My introduction" tone="e-paper"><h2>Curiosity<br/>meets <em>craft.</em></h2><div className="ab-story"><div className="ab-statement">Technology is more than what I build. It's how I explore, learn and solve problems.</div><div><p>I turn ideas into reliable products, intelligent systems and digital experiences people actually use.</p><p>I create open-source libraries, developer tools and automation systems that simplify complex engineering workflows.</p><p>Driven by curiosity, research and innovation, I continuously explore how emerging technologies can solve real-world problems.</p></div></div><dl className="ab-facts">{[["Full name","Brajesh Kumar"],["Developer identity","brajesh31-dev"],["Primary interests","Software Engineering & AI"],["Professional focus","Developer experience & open source"]].map(([label,value])=><div key={label}><dt>{label}</dt><dd>{value}</dd></div>)}<div><dt>Personal website</dt><dd><Destination href={portfolio}>brajesh31.com ↗</Destination></dd></div></dl></Section>
      <Section id="ab-focus" index="02" title="What I do"><h2>Many interests.<br/>One <em>mindset.</em></h2><p>My work brings together software engineering, intelligent systems and the experience of building technology.</p><div className="ab-focus-grid">{focus.map(([category,symbol,title,desc,href,label],i)=><article key={title} className="ab-focus"><span className="e-mono e-muted">{num(i)} / {category}</span><div className="ab-focus-icon" aria-hidden="true">{symbol}</div><h3>{title}</h3><p>{desc}</p><Destination href={href} className="e-textlink">{label} ↗</Destination></article>)}</div></Section>
      <Section id="ab-mindset" index="03" title="Engineering mindset" tone="e-paper"><h2>Think beyond.<br/>Build with <em>purpose.</em></h2><p>The four original principles that define my approach to learning and engineering.</p><div className="ab-mindset"><div className="ab-mind-tabs" role="group" aria-label="Engineering mindset principles">{principles.map(([name],i)=><button id={"ab-principle-"+i} key={name} aria-pressed={selected===i} onClick={()=>setSelected(i)}><span>{name}</span><small className="e-mono">{num(i)} ↗</small></button>)}</div><div className="ab-mind-panel" aria-live="polite"><span className="e-mono" style={{color:"#a6bcff"}}>{num(selected)} / {p[0]}</span><div><h3>{p[1]}</h3><p>{p[2]}</p></div><div className="ab-mind-path">{p[3].map((step,i)=><span key={step}>{i>0?"→ ":""}{step}</span>)}</div></div></div><Art path={"profile-system/generated/about/engineering-mindset/"+(theme==="aurora"?"light":"dark")+"/mindset.svg"} title="Engineering Mindset" paused={paused}/><div className="e-source">Explore continuously. Create fearlessly. Evolve endlessly.</div></Section>
      <Section id="ab-education" index="04" title="Education and learning"><h2>Always a<br/><em>student.</em></h2><p>Combining computer science fundamentals with practical software development and research.</p><div className="ab-education"><span className="ab-edu-icon" aria-hidden="true">▤</span><div><span className="e-mono" style={{color:"var(--electric-accent)"}}>Bachelor of Technology</span><h3>Computer Science &amp; Engineering</h3><p>GL Bajaj Group of Institutions, Mathura</p><p>Academic learning, software engineering and applied research.</p></div></div><div className="ab-research"><span className="e-mono e-muted">Academic project / 4032</span><h3>Autonomous Self-Healing Network Security Framework</h3><p>A collaborative final-year research project exploring machine learning-based threat detection, automated triage and simulated network mitigation.</p><a className="e-button e-outline" href={base+"flagship-projects/self-healing-ids/"}>Explore project case study ↗</a></div></Section>
      <Section id="ab-beliefs" index="05" title="My engineering philosophy" tone="e-blue"><h2>Good engineering.<br/><em>Meaningful impact.</em></h2><p>Principles that guide the way I approach problems, technologies and opportunities.</p><div className="ab-beliefs">{principles.slice(1).map((belief,i)=><div className="ab-belief" key={belief[0]}><span className="e-mono">{num(i)}</span><div><strong>{belief[1]}</strong><p>{belief[2]}</p></div></div>)}</div><div className="e-actions"><Destination className="e-button" href={repo+"/blob/main/profile-system/documentation/seo/engineering-philosophy.md"}>Read engineering philosophy ↗</Destination></div></Section>
      <Section id="ab-journey" index="06" title="Beyond the biography"><h2>The story<br/>is still <em>unfolding.</em></h2><p>From learning programming fundamentals to building applications, exploring intelligent systems and contributing to developer communities.</p><Art path="assets/developer-odyssey/engineering-expedition.svg" title="The Engineering Expedition" paused={paused}/><div className="e-actions"><a className="e-button" href="#journey">Discover my full journey ↗</a><a className="e-button e-outline" href="#museum">View achievements ↗</a></div></Section>
      <Section id="ab-presence" index="07" title="Digital presence" tone="e-paper"><h2>One identity.<br/><em>Many spaces.</em></h2><p>Find my work, writing, public engineering activity and creative experiments across the web.</p><div className="ab-social">{social.map(([label,mark,url])=><Destination key={label} href={url}><span className="e-mono" style={{color:"var(--electric-accent)"}}>{mark} / ↗</span><strong>{label}</strong></Destination>)}</div></Section>
      <Section id="ab-next" index="08" title="Get to know my work"><h2>Beyond<br/><em>the introduction.</em></h2><div className="ab-related">{[["#engineering-practice","Engineering in Practice","Engineering"],["#expertise","Technical Expertise","Technologies"],["#e-now","Currently Exploring","What's next"]].map(([href,title,category])=><a key={title} href={href}><span className="e-mono e-muted">{category}</span><strong>{title}</strong><span className="e-arrow">↗</span></a>)}</div></Section>
      <Section id="ab-connect" index="09" title="Let's build together" tone="e-blue"><h2>Great things<br/>begin with<br/><em>a conversation.</em></h2><p>Interested in software, artificial intelligence, research, open source or building something useful together?</p><div className="e-actions"><Destination className="e-button" href={linkedin}>Connect on LinkedIn ↗</Destination><Destination className="e-button e-outline" href={portfolio}>Visit my portfolio ↗</Destination></div></Section>
    </main>
    <footer className="e-footer"><div className="e-wrap e-footer-inner"><div className="e-section-label e-mono"><span>Brajesh Kumar / Engineering without limits</span><span>Always building.</span></div><h2>Stay curious.<br/><span>Keep creating.</span></h2><p className="e-muted">Software, intelligent systems and meaningful digital experiences.</p><a href="#ab-connect" className="e-button">Let's connect ↗</a><div className="e-footer-grid"><div><strong>Connect</strong><Destination href={portfolio}>Portfolio ↗</Destination><Destination href={profile}>GitHub ↗</Destination><Destination href={linkedin}>LinkedIn ↗</Destination></div><div><strong>About</strong>{[["ab-story","Introduction"],["ab-mindset","Mindset"],["ab-education","Education"],["ab-connect","Connect"]].map(([id,label])=><a key={id} href={"#"+id}>{label}</a>)}</div><div><strong>Universe</strong>{mainPages.map(page=><a key={page.id} href={"#"+page.id}>{page.label}</a>)}</div><div><strong>Elsewhere</strong>{social.filter(([name])=>["Medium","X","AI Atlas","Instagram"].includes(name)).map(([name,,url])=><Destination href={url} key={name}>{name} ↗</Destination>)}</div></div><div className="e-signature" aria-hidden="true">brajesh<b>.</b>31</div><div className="e-footer-bottom"><span>© Brajesh Kumar</span><span>Electric Signature / About Me</span><a href={base+"sitemap.xml"}>Sitemap</a><a href="#ab-top">Back to top ↑</a></div></div></footer>
  </div>;
}

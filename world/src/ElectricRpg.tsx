import {useMemo,useState,type ReactNode} from "react";
import {projects} from "./data";
import {mainPages} from "./navigation";
import "./electric.css";
import "./electric-rpg.css";

const base=import.meta.env.BASE_URL;
const profile="https://github.com/brajesh31-dev";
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
  return <div className="rg-art">{src&&failed!==src?<img src={src} alt={title+" — original README artwork"} data-static={paused} loading="lazy" decoding="async" onError={()=>setFailed(src)}/>:<div className="rg-art-fallback">{title}<br/>Original artwork unavailable.<a href={profile+"/brajesh31-dev/blob/main/assets/developer-playground/"+file} target="_blank" rel="noreferrer">View original ↗</a></div>}</div>;
}
const domains=[
  {name:"Software Engineering",short:"Engineering",symbol:"⌘",x:50,y:14,desc:"Design, build and maintain useful software systems.",tools:["Python","TypeScript","Git"],ids:["agrotech-ai","bharatxr-ambassador-portal"],layer:"Core"},
  {name:"Frontend",short:"Frontend",symbol:"◫",x:17,y:39,desc:"Interfaces, responsive web applications and interactive experiences.",tools:["React","TypeScript","Vite"],ids:["arexa-website","ar-core-studio"],layer:"Application layer"},
  {name:"Backend",short:"Backend",symbol:"⇄",x:50,y:39,desc:"Services, data flows, authentication and application APIs.",tools:["Flask","MySQL","MongoDB"],ids:["influencer-sponsor-platform"],layer:"Application layer"},
  {name:"AI / ML",short:"AI / ML",symbol:"✦",x:83,y:39,desc:"Models, intelligent agents and practical machine learning systems.",tools:["PyTorch","Python","LangGraph"],ids:["glaucoma-detection","speech-emotion-detection"],layer:"Intelligence"},
  {name:"Cloud",short:"Cloud",symbol:"☁",x:17,y:68,desc:"Infrastructure and deployment-oriented engineering.",tools:["Docker","Containers"],ids:["agrotech-ai"],layer:"Infrastructure"},
  {name:"DevOps",short:"DevOps",symbol:"⚙",x:50,y:68,desc:"Delivery, observability and software operations.",tools:["GitHub Actions","OpenTelemetry","Docker"],ids:["multi-agent-observability"],layer:"Delivery"},
  {name:"Automation",short:"Automation",symbol:"⚡",x:83,y:68,desc:"Workflow automation and automated engineering responses.",tools:["Python","XGBoost","LangGraph"],ids:["self-healing-ids"],layer:"Automation"},
  {name:"Open Source",short:"Open Source",symbol:"♧",x:50,y:88,desc:"Public collaboration, community programs and shared learning.",tools:["Git","GitHub","Documentation"],ids:[],layer:"Community"},
];
const inventory=[
  ["Terminal",">_","Developer tools","The command interface for exploring public engineering work and workspace directories.","#control","Open BrajeshOS"],
  ["AI systems","✦","Intelligent systems","Models, machine learning, intelligent agents and research architectures.","#e-research","Explore research"],
  ["APIs & containers","▣","Software infrastructure","Application interfaces, services, containerization and delivery.","#projects","Explore projects"],
  ["Open source","⑂","Collaboration","Public repositories, shared tools and community contributions.","#e-open-source","Explore open source"],
  ["Coffee","☕","Decorative item","A symbolic reminder to take breaks during long engineering sessions.","#developer-lounge","Visit lounge"],
  ["Open-source map","⌘","Exploration","Navigate the repository ecosystem and discover connected public projects.",base+"project-universe/","Explore repository universe"],
] as const;
const quests=[
  ["Build full-stack products","Applications, services and user-facing products.","Documented","#projects"],
  ["Explore intelligent systems","AI/ML projects in vision, speech and agent observability.","Documented","#projects"],
  ["Develop defensive engineering prototypes","Self-healing intrusion detection research prototype.","Documented",base+"flagship-projects/self-healing-ids/"],
  ["Contribute to developer communities","Open-source work and documented community initiatives.","Documented","#museum"],
  ["Share technical knowledge","Engineering articles and technical writing.","Documented","#knowledge"],
  ["Continue learning and building","Ongoing exploration across engineering disciplines.","Ongoing","#journey"],
  ["Investigate efficient intelligent systems","Future experiments and open research questions.","Future lab","#e-research"],
  ["Explore emerging engineering ideas","Potential new systems and creative developer experiences.","Future lab","#ej-future"],
] as const;
const filters=["All quests","Documented","Ongoing","Future lab"] as const;
type Filter=typeof filters[number];
const num=(i:number)=>String(i+1).padStart(2,"0");
function Section({id,index,title,tone="",children}:{id:string;index:string;title:string;tone?:string;children:ReactNode}){
  return <section className={"e-section "+tone} id={id}><div className="e-wrap"><div className="e-section-label e-mono"><span><b>{index}</b>{title}</span><span>Character workshop / 031</span></div>{children}</div></section>;
}
function Avatar(){
  return <svg viewBox="0 0 300 340" role="img" aria-label="Decorative pixel-art developer avatar concept">
    <defs><pattern id="rg-avatar-grid" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0H0V20" stroke="#91aaff" opacity=".09" fill="none"/></pattern></defs>
    <rect width="300" height="340" fill="url(#rg-avatar-grid)"/>
    <g fill="none" stroke="#6989d0" opacity=".45"><ellipse cx="150" cy="273" rx="102" ry="31"/><ellipse cx="150" cy="273" rx="75" ry="22"/><path d="M32 273H268M150 240V305"/></g>
    <g className="rg-float" shapeRendering="crispEdges">
      <path d="M115 68H175V78H195V103H205V153H195V167H181V181H200V194H216V235H199V252H180V279H151V254H143V279H112V250H94V235H83V194H103V181H119V166H104V153H94V103H104V78H115Z" fill="#080e1a"/>
      <path d="M115 79H175V90H191V107H199V125H177V114H122V130H101V108H115Z" fill="#28364e"/>
      <path d="M120 119H177V132H191V153H177V169H123V156H109V135H120Z" fill="#d1ad97"/>
      <path d="M111 133H146V151H113ZM154 133H190V151H154Z" fill="#162441" stroke="#8aa4e9" strokeWidth="3"/><path d="M146 139H154" stroke="#8aa4e9" strokeWidth="3"/>
      <path d="M139 159H164V163H139Z" fill="#8a625d"/>
      <path d="M131 171H169V184H182V188H201V204H211V228H194V242H179V252H121V242H106V228H89V204H102V188H120V184H131Z" fill="#3659ad"/>
      <path d="M130 184L150 201 172 184H183V196L151 221 117 196V184Z" fill="#91aaff"/>
      <path d="M125 224H177V252H125Z" fill="#172847"/>
      <path d="M116 252H143V270H116ZM156 252H181V270H156Z" fill="#304b80"/>
      <path d="M109 270H143V280H109ZM156 270H188V280H156Z" fill="#0b1324"/>
      <rect x="89" y="221" width="17" height="20" fill="#d1ad97"/><rect x="195" y="221" width="17" height="20" fill="#d1ad97"/>
      <rect x="132" y="211" width="36" height="23" fill="#101827" stroke="#9bb4ff"/><text x="150" y="226" textAnchor="middle" fontFamily="monospace" fontSize="10" fill="#c7d7ff">&lt;/&gt;</text>
    </g>
    <g fontFamily="monospace" fontSize="11" fill="#b5c9f5"><text x="30" y="95">AI</text><text x="240" y="125">GIT</text><text x="25" y="210">API</text><text x="231" y="205">DEV</text></g>
    <text x="150" y="320" textAnchor="middle" fill="#9cb2e2" fontFamily="monospace" fontSize="9">FULL-STACK BUILDER</text>
  </svg>;
}
export function ElectricRpg({paused}:{paused:boolean}){
  const [domain,setDomain]=useState(0);
  const [item,setItem]=useState(0);
  const [filter,setFilter]=useState<Filter>("All quests");
  const d=domains[domain], equipment=inventory[item];
  const selectedProjects=projects.filter(p=>d.ids.includes(p.id));
  const visibleQuests=quests.filter(q=>filter==="All quests"||q[2]===filter);
  return <div className={"electric-home electric-rpg"+(paused?" e-paused":"")}>
    <main>
      <section className="rg-hero" id="rg-top"><div className="e-wrap">
        <div className="e-meta e-mono"><span><a href="#home">Home</a> / RPG Zone</span><span>PAGE / 07</span></div>
        <div className="e-mono e-muted" style={{marginTop:28}}>The character workshop — Brajesh Kumar</div>
        <h1>Every builder.<span>A new quest.</span></h1>
        <div className="rg-intro"><p>Explore the character behind the code. Discover engineering abilities, equipped tools, documented projects and the next frontier of development.</p><a className="e-button" href="#rg-skills">Explore skill tree ↘</a></div>
        <div className="rg-character">
          <div className="rg-charbar"><span>◈ CHARACTER WORKSHOP</span><span>PLAYER / BRAJESH31-DEV</span></div>
          <div className="rg-char-grid"><div className="rg-avatar"><span className="rg-avatar-label">CHARACTER / DECORATIVE CONCEPT</span><Avatar/></div><div className="rg-charinfo"><span className="e-mono">Class / Full-stack builder</span><h3>Brajesh<br/>Kumar.</h3><p>Software engineering, intelligent systems and open-source development.</p>{[["Identity","brajesh31-dev"],["Specialization","Software & AI"],["Inventory",inventory.length+" equipment items"],["Skill branches",domains.length+" engineering domains"]].map(([label,value])=><div className="rg-stat" key={label}><span>{label}</span><span>{value}</span></div>)}<a className="e-button" href="#rg-inventory">Inspect equipment ↗</a></div></div>
          <div className="rg-charfoot"><span>ONGOING QUEST: BUILD USEFUL THINGS.</span><span>NO INVENTED LEVELS OR XP</span></div>
        </div>
      </div></section>
      <div className="e-band" aria-hidden="true"><div className="e-ticker">{[0,1].map(i=><span key={i}>LEARN ✳ BUILD ✳ EXPERIMENT ✳ CONTRIBUTE ✳ EXPLORE ✳ &nbsp;</span>)}</div></div>
      <Section id="rg-skills" index="01" title="Engineering skill tree"><h2>Choose your<br/><em>specialization.</em></h2><p>Select an engineering domain to discover its associated tools and related flagship projects. The connections represent engineering relationships, not invented proficiency scores.</p>
        <div className="rg-tree-layout"><div className="rg-tree" role="group" aria-label="Engineering skill domains"><svg viewBox="0 0 340 390" preserveAspectRatio="none" aria-hidden="true"><defs><pattern id="rg-tree-grid" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0H0V20" stroke="#344969" opacity=".4" fill="none"/></pattern></defs><rect width="340" height="390" fill="url(#rg-tree-grid)"/><g fill="none" stroke="#354f82" strokeWidth="5"><path d="M170 55V102H58V152M170 102V152M170 102H282V152M58 152V265M170 152V265M282 152V265M58 265V315H170V343M282 265V315H170"/></g><g fill="none" stroke="#90a6ff" strokeWidth="1.6" strokeDasharray="4 7" className="rg-flow"><path d="M170 55V102H58V152M170 102V152M170 102H282V152M58 152V265M170 152V265M282 152V265M58 265V315H170V343M282 265V315H170"/></g></svg>
          {domains.map((node,i)=><button className="rg-node" key={node.name} style={{left:node.x+"%",top:node.y+"%"}} aria-label={node.name} aria-pressed={i===domain} onClick={()=>setDomain(i)}><strong aria-hidden="true">{node.symbol}</strong><small>{node.short}</small></button>)}<span className="rg-tree-note">CONCEPTUAL ENGINEERING RELATIONSHIPS</span></div>
          <div className="rg-detail" aria-live="polite"><div><span className="e-mono e-muted">Domain / {num(domain)} — {d.layer}</span><div className="rg-detail-symbol" aria-hidden="true">{d.symbol}</div><h3>{d.name}</h3><p>{d.desc}</p><h4>Associated tools</h4><div className="e-tags">{d.tools.map(t=><span key={t}>{t}</span>)}</div><h4>Related work</h4>{selectedProjects.length?selectedProjects.map(p=><a key={p.id} className="rg-project-link" href={base+"flagship-projects/"+p.id+"/"}>{p.title} ↗</a>):<a className="rg-project-link" href={profile+"?tab=repositories"} target="_blank" rel="noreferrer">Public repositories ↗</a>}</div><a className="e-button e-outline" href="#e-skills" style={{marginTop:18}}>Technical expertise ↗</a></div>
        </div>
      </Section>
      <Section id="rg-inventory" index="02" title="Equipped inventory" tone="e-paper"><h2>Tools of<br/><em>the trade.</em></h2><p>Six equipment items from the original character workshop, reimagined as an interactive inventory.</p><div className="rg-inventory" role="group" aria-label="Equipment inventory">{inventory.map((v,i)=><button key={v[0]} className="rg-item" aria-pressed={i===item} onClick={()=>setItem(i)}><span className="e-mono e-muted">{num(i)}</span><strong aria-hidden="true">{v[1]}</strong><span>{v[0]}</span></button>)}</div><div className="rg-item-detail" aria-live="polite"><div><span className="e-mono e-muted">Equipment / {equipment[2]}</span><h3>{equipment[0]}</h3><p>{equipment[3]}</p></div><a className="e-textlink" href={equipment[4]}>{equipment[5]} ↗</a></div></Section>
      <Section id="rg-quests" index="03" title="Engineering quest board"><h2>Challenges worth<br/><em>taking on.</em></h2><p>Documented engineering work, continuous learning and clearly marked future exploration. Each quest connects to actual profile content.</p><div className="e-tabs" role="group" aria-label="Quest status filters">{filters.map(f=><button key={f} aria-pressed={filter===f} onClick={()=>setFilter(f)}>{f}</button>)}</div><div className="e-source" aria-live="polite">{visibleQuests.length} quests shown</div><div className="e-lines">{visibleQuests.map(q=><a className="rg-quest" href={q[3]} key={q[0]}><span className="rg-quest-mark" aria-hidden="true">{q[2]==="Documented"?"✓":q[2]==="Ongoing"?"↻":"◇"}</span><div><strong>{q[0]}</strong><small>{q[1]}</small></div><span className="rg-quest-state">{q[2]} ↗</span></a>)}</div></Section>
      <Section id="rg-artwork" index="04" title="The original workshop" tone="e-paper"><h2>The character<br/><em>behind the code.</em></h2><p>The original animated character and six equipped inventory items, preserved directly from the Developer Playground.</p><Art file="rpg-workshop.svg" title="RPG Developer — Character Workshop" paused={paused}/><div className="e-scene-caption"><div><strong>The RPG Developer</strong><small>Original decorative avatar — no fictional experience levels.</small></div><span className="e-mono e-muted">01 / Original</span></div></Section>
      <Section id="rg-achievements" index="05" title="Achievement collection"><h2>Earned through<br/><em>experience.</em></h2><p>Real credentials, hackathon achievements, community participation and technical badges. Not virtual game rewards.</p><div className="e-lines">{[["Technical credentials","AWS, GitHub Copilot and technical achievement collection","#museum"],["Hackathon Hall of Fame","Documented competition awards and participation","#e-hackathons"],["Community & open source","GSSoC and original Holopin achievement wall","https://holopin.io/@brajesh31"]].map(([name,desc,href])=><a key={name} href={href} className="rg-quest" {...(href.startsWith("https://")?{target:"_blank",rel:"noreferrer"}:{})}><span className="rg-quest-mark" aria-hidden="true">✦</span><div><strong>{name}</strong><small>{desc}</small></div><span className="rg-quest-state">Explore ↗</span></a>)}</div><div style={{marginTop:20}}><a className="e-button e-outline" href="#museum">Enter Achievement Museum ↗</a></div></Section>
      <Section id="rg-arcade" index="06" title="Developer arcade" tone="e-blue"><h2>Work hard.<br/>Play creatively.</h2><p>Explore the playful side of engineering through contribution games and original animated arcade artwork.</p><div className="e-split"><Art file="tetris-arcade.svg" title="Developer Tetris Arcade" paused={paused}/><div><span className="e-mono">Arcade / Gateway</span><h3>Enter the arcade.</h3><p>Contribution Snake, Pacman, Breakout, Space Shooter and Minesweeper — generated activity visualizations.</p><a className="e-button" style={{background:"#fff",color:"#14244d",borderColor:"#fff"}} href="#developer-arcade">Enter Developer Arcade ↗</a><a className="e-button e-outline" href="#cu-arcade">Original contribution animations ↗</a></div></div></Section>
      <Section id="rg-sanctuary" index="07" title="Developer sanctuary"><h2>Even builders<br/><em>need a break.</em></h2><p>A quieter corner of the Developer Universe. Discover the original sanctuary, creative environments and developer lounge.</p><Art file="developer-sanctuary.svg" title="Developer Sanctuary" paused={paused}/><div style={{marginTop:20}}><a className="e-button e-outline" href="#developer-lounge">Visit Developer Lounge ↗</a></div></Section>
      <Section id="rg-next" index="08" title="Next destinations"><h2>The quest<br/><em>continues.</em></h2><div className="rg-related">{[["control","BrajeshOS Control Center","06"],["museum","Achievement Museum","08"],["contributions","Contribution Universe","09"]].map(([id,name,n])=><a key={id} href={"#"+id}><span className="e-mono e-muted">Page / {n}</span><strong>{name}</strong><span className="e-arrow">↗</span></a>)}</div></Section>
    </main>
    <footer className="e-footer"><div className="e-wrap e-footer-inner"><div className="e-section-label e-mono"><span>Brajesh Kumar / The RPG Developer</span><span>Always building.</span></div><h2>Keep learning.<br/><span>Keep exploring.</span></h2><p className="e-muted">Every challenge is another opportunity to build something meaningful.</p><a href="#e-connect" className="e-button">Let's connect ↗</a><div className="e-footer-grid"><div><strong>Connect</strong><a href="https://brajesh31.com" target="_blank" rel="noreferrer">Portfolio ↗</a><a href={profile} target="_blank" rel="noreferrer">GitHub ↗</a><a href="https://www.linkedin.com/in/brajesh-kumar-9b58651a8" target="_blank" rel="noreferrer">LinkedIn ↗</a></div><div><strong>Workshop</strong>{[["rg-skills","Skill tree"],["rg-inventory","Inventory"],["rg-quests","Quest board"],["rg-arcade","Arcade"]].map(([id,label])=><a key={id} href={"#"+id}>{label}</a>)}</div><div><strong>Universe</strong>{mainPages.filter(p=>p.id!=="rpg").map(p=><a key={p.id} href={"#"+p.id}>{p.label}</a>)}</div><div><strong>Elsewhere</strong><a href="https://medium.com/@brajesh31" target="_blank" rel="noreferrer">Medium ↗</a><a href="https://x.com/lord_Brajesh" target="_blank" rel="noreferrer">X ↗</a><a href="https://getaiatlas.com/u/brajesh31-dev" target="_blank" rel="noreferrer">AI Atlas ↗</a><a href="https://www.instagram.com/_brajesh31/" target="_blank" rel="noreferrer">Instagram ↗</a></div></div><div className="e-signature" aria-hidden="true">brajesh<b>.</b>31</div><div className="e-footer-bottom"><span>© Brajesh Kumar</span><span>Electric Signature / RPG Zone</span><a href={base+"sitemap.xml"}>Sitemap</a><a href="#rg-top">Back to top ↑</a></div></div></footer>
  </div>;
}

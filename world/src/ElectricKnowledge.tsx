import { useLayoutEffect, useMemo, useRef, useState, type ReactNode } from "react";
import { journalArticles, publications, researchModules, researchFrontiers, researchMetrics } from "./knowledge-data";
import { mainPages, knowledgeSections } from "./navigation";
import "./electric.css";
import "./electric-knowledge.css";

const base=import.meta.env.BASE_URL;
const repo="https://github.com/brajesh31-dev/brajesh31-dev";
const medium="https://medium.com/@brajesh31";
const urls=import.meta.glob(["../../assets/engineering-journal/*.svg","../../assets/research-observatory/*.svg","../../assets/publication-library/*.svg","../../profile-system/generated/engineering-journal/*.svg"],{eager:true,query:"?url",import:"default"}) as Record<string,string>;
const raw=import.meta.glob(["../../assets/engineering-journal/*.svg","../../assets/research-observatory/*.svg","../../assets/publication-library/*.svg","../../profile-system/generated/engineering-journal/*.svg"],{eager:true,query:"?raw",import:"default"}) as Record<string,string>;
const stillCache=new Map<string,string>();
function freeze(path:string){
 if(stillCache.has(path))return stillCache.get(path);
 const source=raw["../../"+path];if(!source)return undefined;
 const doc=new DOMParser().parseFromString(source,"image/svg+xml");
 if(doc.documentElement.localName!=="svg")return undefined;
 doc.querySelectorAll("animate,animateMotion,animateTransform,set").forEach(n=>n.remove());
 const style=doc.createElementNS("http://www.w3.org/2000/svg","style");
 style.textContent="*{animation:none!important;transition:none!important}.moving{display:none!important}.still{display:inline!important}";
 doc.documentElement.append(style);
 const result="data:image/svg+xml;charset=utf-8,"+encodeURIComponent(new XMLSerializer().serializeToString(doc));stillCache.set(path,result);return result;
}
function Art({path,title,paused}:{path:string;title:string;paused:boolean}){
 const src=useMemo(()=>paused?freeze(path):urls["../../"+path],[path,paused]);
 const [failed,setFailed]=useState<string>();
 return <figure className="kj-art" data-art={path}>{src&&failed!==src?<img src={src} alt={title} data-static={paused} loading="lazy" decoding="async" onError={()=>setFailed(src)}/>:<div className="kj-art-fallback"><strong>{title}</strong><p>Original artwork unavailable.</p><a href={repo+"/blob/main/"+path} target="_blank" rel="noreferrer">View original ↗</a></div>}</figure>;
}
const num=(n:number)=>String(n).padStart(2,"0");
const research=[
 ["Foundation Models","foundation","Transformer architectures and custom GPT."],
 ["Speech Intelligence","speech","Whisper, Conformer and RNN-T."],
 ["Efficient AI","efficiency","Optimization, alignment and speculative decoding."],
 ["Proposed Frontiers","frontier","Research extensions, not completed implementations."],
] as const;
const metric=(id:string)=>researchMetrics.find(m=>m.metricId===id)?.displayValue??"—";
const volumePath=(i:number)=>"assets/publication-library/volume-"+(i+1)+".svg";
const reading=[
 ["Flagship project case studies","Explore architectures and practical implementations.",base+"flagship-projects/"],
 ["Engineering in Practice","Design, security, delivery and engineering decisions.","#engineering-practice"],
 ["Technical Expertise","Languages, frameworks and tools.","#e-skills"],
 ["Open-source Ecosystem","Libraries, releases and public documentation.","#e-open-source"],
 ["Developer Intelligence","Repository analytics and transparent engineering signals.","#analytics"],
 ["BrajeshOS Command Center","Explore the developer workspace.","#control"],
];
function Section({id,n,label,tag,tone="",children}:{id:string;n:number;label:string;tag:string;tone?:string;children:ReactNode}){
 return <section id={"kj-"+id} className={"e-section "+tone}><div className="e-wrap"><div className="e-section-label e-mono"><span><b>{num(n)}</b>{label}</span><span>{tag}</span></div>{children}</div></section>;
}
function Destinations({items}:{items:string[][]}){return <div className="kj-destinations">{items.map(([tag,title,href,label])=><a key={title} href={href} {...(href.startsWith("https:")?{target:"_blank",rel:"noreferrer"}:{})}><span className="e-mono kj-accent">{tag}</span><strong>{title}</strong><span className="kj-accent">{label}</span></a>)}</div>;}
export function ElectricKnowledge({paused,anchor}:{paused:boolean;anchor?:string}){
 const [category,setCategory]=useState("All");
 const [query,setQuery]=useState("");
 const [bookQuery,setBookQuery]=useState("");
 const [tab,setTab]=useState(0);
 const [openModule,setOpenModule]=useState<number|null>(0);
 const [volume,setVolume]=useState<number|null>(()=>{const match=anchor?.match(/^kj-volume-([0-4])$/);return match?Number(match[1]):null});
 const dialog=useRef<HTMLDialogElement>(null);
 const origin=useRef<HTMLElement|null>(null);
 const featured=journalArticles[0];
 const selected=research[tab];
 const categories=["All",...new Set(journalArticles.map(a=>a.category))];
 const articles=journalArticles.filter(a=>(category==="All"||a.category===category)&&(a.title+" "+a.category).toLowerCase().includes(query.trim().toLowerCase()));
 const books=publications.map(([title,topic],i)=>({title,topic,i})).filter(b=>(b.title+" "+b.topic).toLowerCase().includes(bookQuery.trim().toLowerCase()));
 const inspect=(i:number)=>{origin.current=document.activeElement as HTMLElement;setVolume(i);};
 useLayoutEffect(()=>{if(volume!==null&&!dialog.current?.open)dialog.current?.showModal();},[volume]);
 useLayoutEffect(()=>{
  const chapter=anchor?.match(/^kj-module-([0-6])$/);if(chapter)setOpenModule(Number(chapter[1]));
  const book=anchor?.match(/^kj-volume-([0-4])$/);if(book){setBookQuery("");setVolume(Number(book[1]));}
 },[anchor]);
 return <div className={"electric-home electric-knowledge"+(paused?" e-paused":"")}><main>
 <section id="kj-top" className="e-hero kj-hero"><div className="e-wrap">
 <div className="e-meta e-mono"><span><a href="#home">Home</a> / Knowledge & Journal</span><span className="kj-accent">Knowledge Library / 10</span></div>
 <div className="e-mono e-muted kj-kicker">Brajesh Kumar — Writing, research & discovery</div><h1>Ideas worth<span>building on.</span></h1>
 <div className="kj-intro"><p>Exploring the systems behind software, the intelligence behind machines and the ideas that move engineering forward. A living archive of technical writing, research and discovery.</p><a className="e-button" href="#kj-journal">Enter the library ↓</a></div>
 <div className="kj-masthead"><strong>The Engineering Journal.</strong><span className="e-mono e-muted">Digital edition / 031</span></div>
 {featured?<div className="kj-featured"><div className="kj-cover"><span className="e-mono">Featured article / {featured.category}</span><div><div className="kj-cover-no">01.</div><div className="kj-cover-title">{featured.title}</div></div><div className="e-mono kj-cover-bottom"><span>The Engineering Journal</span><span>Read on Medium ↗</span></div></div><div className="kj-feature-copy"><div><span className="e-mono kj-accent">Editorial spotlight</span><h3>{featured.title}</h3><p>From the existing Engineering Journal — technical writing on {featured.category.toLowerCase()}.</p></div><a className="e-button" href={featured.url} target="_blank" rel="noreferrer">Read original article ↗</a></div></div>:<p>Featured article unavailable. <a href={medium}>Open Medium ↗</a></p>}
 <div className="kj-metrics">{[[journalArticles.length,"Featured technical articles"],[researchModules.length,"Supplied research entries"],[publications.length,"Publication references"],[researchFrontiers.length,"Proposed research directions"]].map(([n,label])=><div key={label}><strong>{num(Number(n))}</strong><small>{label}</small></div>)}</div>
 <div className="kj-jumps">{[["Journal","journal"],["Research lab","research"],["Publication library","publications"],["Future research","frontier"],["Knowledge index","index"]].map(([title,id])=><a key={id} href={"#kj-"+id}>{title} ↓</a>)}</div>
 </div></section>
 <Section id="journal" n={1} label="The Engineering Journal" tag="Writing / technical ideas" tone="e-paper"><div className="e-intro"><h2>Think deeper.<br/><em>Write better.</em></h2><p>Discover the original technical articles from my Medium profile, organized by engineering topic.</p></div><Art path="assets/engineering-journal/header.svg" title="The Engineering Journal" paused={paused}/>
 <div className="kj-search"><input aria-label="Search technical articles" placeholder="Search technical articles…" value={query} onChange={e=>setQuery(e.target.value)}/><button className="e-button e-outline" onClick={()=>{setCategory("All");setQuery("");}}>Reset</button></div>
 <div className="e-tabs" role="group" aria-label="Article categories">{categories.map(c=><button key={c} aria-pressed={c===category} onClick={()=>setCategory(c)}>{c}</button>)}</div><p className="kj-count" aria-live="polite">{articles.length} of {journalArticles.length} featured articles</p>
 <div className="kj-articles">{articles.map(a=><article key={a.url}><a href={a.url} target="_blank" rel="noreferrer"><Art path={a.art} title={a.title} paused={paused}/></a><div className="kj-article-copy"><span className="e-mono kj-accent">{a.category}</span><h3>{a.title}</h3><a className="e-textlink" href={a.url} target="_blank" rel="noreferrer">Read original article ↗</a></div></article>)}</div>{!articles.length&&<p>No matching articles.</p>}
 <a className="e-button e-outline kj-after" href={medium} target="_blank" rel="noreferrer">View complete Medium profile ↗</a></Section>
 <Section id="research" n={2} label="AI Research & Systems Observatory" tag="Models / architectures" tone="e-blue"><h2>Inside the<br/>intelligence.</h2><p>Explore original conceptual architectures and supplied research specifications across language models, speech intelligence and efficient AI.</p><Art path="assets/research-observatory/header.svg" title="AI Research and Systems Observatory" paused={paused}/><div className="e-tabs" role="group" aria-label="Research architecture gallery">{research.map(([title],i)=><button key={title} aria-pressed={tab===i} onClick={()=>setTab(i)}>{title}</button>)}</div><div className="kj-research-stage"><Art path={"assets/research-observatory/"+selected[1]+".svg"} title={selected[0]} paused={paused}/><div className="kj-caption"><div><strong>{selected[0]}</strong><small>{selected[2]}</small></div><a className="e-textlink" href={repo+"/blob/main/assets/research-observatory/"+selected[1]+".svg"} target="_blank" rel="noreferrer">Original SVG ↗</a></div></div>
 <div className="kj-metrics kj-research-metrics"><div><strong>{metric("sentence-pairs")}</strong><small>Sentence pairs · English → Hindi Transformer corpus</small></div><div><strong>{metric("gpt-parameters")}</strong><small>Parameters · Custom GPT and BPE tokenizer</small></div></div><div className="kj-note">Figures are from supplied research specifications. They are not independently verified model evaluations.</div><a className="e-button e-outline" href="#research-observatory">Explore the AI Research Observatory ↗</a></Section>
 <Section id="modules" n={3} label="Research module directory" tag={researchModules.length+" supplied entries"}><h2>Understand the<br/><em>architecture.</em></h2><p>Open each module to explore the corresponding technical focus from the original research showcase.</p><div className="kj-modules">{researchModules.map(([title,description,tags],i)=><article key={title} id={"kj-module-"+i}><button aria-expanded={openModule===i} aria-controls={"kj-module-body-"+i} onClick={()=>setOpenModule(v=>v===i?null:i)}><span className="e-mono kj-accent">{num(i+1)}</span><strong>{title}</strong><span className="kj-accent">{openModule===i?"−":"+"}</span></button><div className="kj-module-body" id={"kj-module-body-"+i} hidden={openModule!==i}><p>{description}</p><div className="e-tags">{tags.map(t=><span key={t}>{t}</span>)}</div></div></article>)}</div></Section>
 <Section id="publications" n={4} label="Research publication library" tag={publications.length+" supplied references"} tone="e-paper"><h2>Collected<br/><em>knowledge.</em></h2><p>A digital bookshelf for the existing IEEE and Elsevier publication references. Select a volume to inspect its original cover.</p><div className="e-actions"><a className="e-button" href="#publication-library">Explore full Publication Library ↗</a></div><Art path="assets/publication-library/header.svg" title="The Publication Library" paused={paused}/><div className="kj-search"><input aria-label="Search publication references" placeholder="Search publication references…" value={bookQuery} onChange={e=>setBookQuery(e.target.value)}/></div><div className="kj-books">{books.map(b=><div key={b.i} id={"kj-volume-"+b.i}><button className="kj-book" onClick={()=>inspect(b.i)} aria-label={"Inspect "+b.title}><Art path={volumePath(b.i)} title={b.title} paused={paused}/><div className="kj-book-copy"><span className="e-mono kj-accent">Vol / {num(b.i+1)}</span><strong>{b.title}</strong><small>{b.topic}</small><span className="kj-accent">Inspect volume ↗</span></div></button></div>)}{!bookQuery.trim()&&<a className="kj-book" href={repo+"/blob/main/assets/publication-library/archive.svg"} target="_blank" rel="noreferrer"><Art path="assets/publication-library/archive.svg" title="Research archive" paused={paused}/><div className="kj-book-copy"><span className="e-mono kj-accent">Archive / 06</span><strong>The Research Archive</strong><small>All five supplied references</small><span className="kj-accent">Open original ↗</span></div></a>}</div>{!books.length&&<p>No matching references.</p>}<div className="kj-note">These entries are supplied publication references. Authorship, publication status and bibliographic details have not been independently verified.</div></Section>
 <Section id="frontier" n={5} label="The research frontier" tag="Proposed directions"><div className="e-intro"><h2>What comes<br/><em>next?</em></h2><p>Five original research extensions to explore — clearly separated from documented implementation entries.</p></div><Art path="assets/research-observatory/frontier.svg" title="Proposed Research Frontiers" paused={paused}/><div className="kj-frontiers">{researchFrontiers.map(([title,description],i)=><article key={title}><span className="e-mono kj-accent">Frontier / {num(i+1)}</span><h3>{title}</h3><p>{description}</p><span className="kj-proposed e-mono">Proposed research</span></article>)}</div><div className="e-actions"><a className="e-button e-outline" href="#currently-exploring">Open Currently Exploring ↗</a></div></Section>
 <Section id="index" n={6} label="Engineering knowledge index" tag="Connected learning" tone="e-paper"><h2>From theory<br/>to <em>practice.</em></h2><p>Connect technical ideas to the real project exhibition, original developer resources and engineering workflow.</p><div className="kj-reading">{reading.map(([title,description,href],i)=><a key={title} href={href}><span className="e-mono kj-accent">{num(i+1)}</span><span><strong>{title}</strong><small>{description}</small></span><span className="kj-accent">↗</span></a>)}</div></Section>
 <Section id="sources" n={7} label="Research & writing transparency" tag="Original sources"><h2>Knowledge needs<br/><em>context.</em></h2><div className="kj-sources">{[["Technical articles","Existing linked Medium articles and generated article covers."],["Research specifications","Developer-supplied implementation entries, with conceptual illustrations."],["Publication references","Five supplied references; bibliographic verification outstanding."],["Future research","Five proposed directions, not claims of completed research."]].map(([title,description])=><div key={title}><strong>{title}</strong><span>{description}</span></div>)}</div><div className="e-actions"><a className="e-button e-outline" href={repo+"/blob/main/profile-system/data/public/research-signals.json"} target="_blank" rel="noreferrer">Original research data ↗</a><a className="e-button e-outline" href={repo} target="_blank" rel="noreferrer">View source README ↗</a></div></Section>
 <Section id="collaboration" n={8} label="Engineering together" tag="Collaboration / community" tone="e-blue"><h2>Good ideas<br/>travel further.</h2><p>Open to collaboration on AI research, software engineering, developer tools, open-source projects and thoughtful technical writing.</p><Destinations items={[["01 / Collaborate","Build something together.","#e-connect","Connect ↗"],["02 / Read","Follow the journal.",medium,"Medium ↗"],["03 / Contribute","Explore the source code.","https://github.com/brajesh31-dev","GitHub ↗"]]}/></Section>
 <Section id="next" n={9} label="Continue exploring" tag="Universe index"><h2>The end of a page.<br/>Not the <em>journey.</em></h2><Destinations items={[["Previous / 09","Contribution Universe","#contributions","← Explore"],["Return / 01","Developer Universe","#home","Back home ↗"],["Related","Flagship Projects","#projects","Explore ↗"]]}/></Section>
 </main><footer className="e-footer"><div className="e-wrap e-footer-inner"><div className="e-section-label e-mono"><span>Brajesh Kumar / Developer Universe</span><span>Always building.</span></div><h2>Stay curious.<br/>Keep <span>building.</span></h2><p className="e-muted">Learn in public. Build with purpose. Share what matters.</p><a className="e-button" href="#e-connect">Let's connect ↗</a><div className="e-footer-grid"><div><strong>Navigate</strong>{mainPages.slice(0,5).map(p=><a key={p.id} href={"#"+p.id}>{p.title}</a>)}</div><div><strong>Explore</strong>{mainPages.slice(5).map(p=><a key={p.id} href={"#"+p.id}>{p.title}</a>)}</div><div><strong>Knowledge</strong>{knowledgeSections.slice(1,-1).map(([id,title])=><a key={id} href={"#"+id}>{title}</a>)}</div><div><strong>Connect</strong>{[["Portfolio","https://brajesh31.com"],["GitHub","https://github.com/brajesh31-dev"],["Medium",medium],["AI Atlas","https://getaiatlas.com/u/brajesh31-dev"]].map(([title,url])=><a key={url} href={url} target="_blank" rel="noreferrer">{title} ↗</a>)}</div></div><div className="e-signature" aria-hidden="true">brajesh<b>.</b>31</div><div className="e-footer-bottom"><span>© Brajesh Kumar</span><span>Electric Signature / Knowledge</span><a href={base+"sitemap.xml"}>Sitemap</a><a href="#kj-top">Back to top ↑</a></div></div></footer>
 <dialog className="kj-dialog" ref={dialog} aria-labelledby="kj-volume-title" onClose={()=>{if(dialog.current?.open)return;setVolume(null);if(origin.current?.isConnected)origin.current.focus({preventScroll:true});}} onClick={e=>{if(e.target===dialog.current)dialog.current?.close();}}><div className="kj-dialog-head"><span className="e-mono e-muted">Library / Volume viewer</span><button className="e-tool" aria-label="Close volume" onClick={()=>dialog.current?.close()}>×</button></div>{volume!==null&&<div className="kj-dialog-content"><Art path={volumePath(volume)} title={publications[volume][0]} paused={paused}/><span className="e-mono kj-accent">Volume {num(volume+1)} / {publications[volume][1]}</span><h3 id="kj-volume-title">{publications[volume][0]}</h3><p>Original supplied publication reference. Authorship and bibliographic details have not been independently verified.</p><a className="e-button e-outline" href={repo+"/blob/main/"+volumePath(volume)} target="_blank" rel="noreferrer">View original cover ↗</a></div>}</dialog>
 </div>;
}

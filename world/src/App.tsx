import { useCallback, useEffect, useMemo, useState } from "react";
import { achievements, journey, projects, technologies, type Project } from "./data";
import { ElectricHome } from "./ElectricHome";
import { ElectricWorld } from "./ElectricWorld";
import { SiteHeader } from "./SiteHeader";
import { mainPages, resolveHash, type View, type Theme } from "./navigation";

type PublicRepository = { name: string; url: string; description: string | null; language: string | null; stars: number; forks: number; updatedAt: string };
type PublicData = { generatedAt: string; profile: { publicRepos: number; followers: number; following: number }; repositories: PublicRepository[]; languages: Record<string, number> };
const views: [View, string][] = mainPages.map(p => [p.id,p.title]);

const contributionLinks = [
  ["3D contribution map", "https://github.com/brajesh31-dev/brajesh31-dev/tree/main/profile-system/generated/contribution-universe/3d-map", "Generated visual"],
  ["Contribution City", "https://github.com/brajesh31-dev/brajesh31-dev/blob/main/profile-system/generated/contribution-universe/city/contribution-city.svg", "Generated visual"],
  ["Koi pond", "https://github.com/brajesh31-dev/brajesh31-dev/blob/main/profile-system/generated/contribution-universe/koi/koi.gif", "Animated contribution art"],
  ["Contribution Snake", "https://github.com/brajesh31-dev/brajesh31-dev/tree/main/profile-system/generated/contribution-universe/snake", "Animated contribution art"],
  ["Skyline", "https://github.com/brajesh31-dev/brajesh31-dev/tree/main/profile-system/generated/contribution-universe/skyline", "Generated visual"],
  ["Pacman", "https://github.com/brajesh31-dev/brajesh31-dev/tree/main/profile-system/generated/contribution-universe/pacman", "Contribution game"],
  ["Space Shooter", "https://github.com/brajesh31-dev/brajesh31-dev/blob/main/profile-system/generated/contribution-universe/space-shooter/game.gif", "Animated contribution game"],
  ["GitHub Breakout", "https://github.com/brajesh31-dev/brajesh31-dev/tree/main/profile-system/generated/contribution-universe/breakout", "Contribution game"],
  ["Minesweeper", "https://github.com/brajesh31-dev/brajesh31-dev/tree/main/profile-system/generated/contribution-universe/minesweeper", "Contribution game"],
];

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
      <div className={"legacy-body"+(paused?" e-paused":"")}>
        <main>
          {view === "journey" && <Journey />}
          {view === "projects" && <Projects />}
          {view === "analytics" && <Analytics />}
          {view === "control" && <Control go={go} />}
          {view === "rpg" && <Rpg go={go} />}
          {view === "museum" && <Museum />}
          {view === "contributions" && <Contributions />}
          {view === "knowledge" && <Knowledge />}
        </main>
        <footer><span>© Brajesh Kumar · built for curious builders</span><a href="#home">Home ↗</a><button className="outline-button" onClick={()=>window.scrollTo({top:0,behavior:paused?"auto":"smooth"})}>Back to top ↑</button></footer>
      </div>}
  </div>;
}

function Shell({ eyebrow, title, intro, children }: { eyebrow: string; title: string; intro: string; children: React.ReactNode }) {
  return <section className="page-shell"><div className="eyebrow">{eyebrow}</div><h1>{title}</h1><p className="lead">{intro}</p>{children}</section>;
}

function Journey() {
  const [open, setOpen] = useState(0);
  return <Shell eyebrow="02 · THE JOURNEY" title="My developer journey" intro="A thematic route through verified areas of work. Dates and proficiency scores are intentionally omitted where the profile does not document them.">
    <div className="journey-line">{journey.map(([title, text, tools], index) => <button className={`journey-step ${open === index ? "open" : ""}`} onClick={() => setOpen(index)} key={title}><span className="step-number">{String(index + 1).padStart(2, "0")}</span><div><h3>{title}</h3>{open === index && <><p>{text}</p><div className="chips">{tools.map((tool) => <span key={tool}>{tool}</span>)}</div></>}</div><b>{open === index ? "−" : "+"}</b></button>)}</div>
    <div className="mountain"><div className="mountain-title">CODING MOUNTAIN <small>checkpoints, not completion percentages</small></div><div className="mountain-shape"><i>FOUNDATIONS</i><i>BUILD</i><i>AI / ML</i><i>SYSTEMS</i><i>SHARE</i></div></div>
  </Shell>;
}

function Projects() {
  const [query, setQuery] = useState(""); const [category, setCategory] = useState("All"); const [selected, setSelected] = useState<Project | null>(null);
  const categories = ["All", ...new Set(projects.map((project) => project.category))];
  const filtered = useMemo(() => projects.filter((project) => (category === "All" || project.category === category) && `${project.title} ${project.description} ${project.technologies.join(" ")}`.toLowerCase().includes(query.toLowerCase())), [category, query]);
  return <Shell eyebrow="03 · PROJECT HARBOR" title="Project universe" intro="Search and filter Brajesh Kumar’s curated flagship projects.">
    <p><a href={`${import.meta.env.BASE_URL}project-universe/`}>Explore the animated repository universe ↗</a></p>
    <div className="toolbar"><input value={query} onChange={(event) => setQuery(event.target.value)} placeholder="Search projects or technologies…" aria-label="Search projects" /><select value={category} onChange={(event) => setCategory(event.target.value)} aria-label="Filter projects by category">{categories.map((value) => <option key={value}>{value}</option>)}</select><span className="muted">{filtered.length} results</span></div>
    <div className="project-grid">{filtered.map((project) => <article className="project-card" key={project.title}><div className="project-top"><span className="tag">{project.category}</span><a href={project.url} target="_blank" rel="noreferrer" aria-label={`Open ${project.title}`}>↗</a></div><h3><a href={`${import.meta.env.BASE_URL}flagship-projects/${project.id}/`}>{project.title}</a></h3><p>{project.description}</p><div className="chips">{project.technologies.slice(0, 5).map((tech) => <button key={tech} onClick={() => setQuery(tech)}>{tech}</button>)}</div><button className="text-button" onClick={() => setSelected(project)}>Inspect project →</button></article>)}</div>
    {selected && <div className="modal-backdrop" onClick={() => setSelected(null)}><div className="modal" onClick={(event) => event.stopPropagation()}><button className="close" onClick={() => setSelected(null)} aria-label="Close project details">×</button><span className="tag">{selected.category}</span><h2>{selected.title}</h2><p>{selected.description}</p><h4>Key signals</h4><div className="chips">{selected.highlights.map((item) => <span key={item}>{item}</span>)}</div><a className="primary-button inline" href={selected.url} target="_blank" rel="noreferrer">Open project link ↗</a></div></div>}
  </Shell>;
}

function Analytics() {
  const [technology, setTechnology] = useState<string | null>(null);
  const [data, setData] = useState<PublicData | null>(null);
  const [error, setError] = useState(false);
  useEffect(() => { fetch(`${import.meta.env.BASE_URL}data/github-profile.json`).then((response) => response.ok ? response.json() : Promise.reject()).then(setData).catch(() => setError(true)); }, []);
  const languageRows = data ? Object.entries(data.languages).sort((a, b) => b[1] - a[1]) : [];
  const totalBytes = languageRows.reduce((total, [, bytes]) => total + bytes, 0);
  const visible = data?.repositories.filter((repository) => !technology || repository.language === technology) ?? [];
  return <Shell eyebrow="04 · DATA OBSERVATORY" title="Programming language analytics" intro="Repository language distribution comes from the generated public GitHub dataset. It measures repository bytes, not personal proficiency or private activity.">
    {error && <div className="callout">Public data could not be loaded. The next scheduled refresh will retain the last valid dataset rather than replacing it with an empty file.</div>}
    {!data && !error && <div className="callout">Loading verified GitHub repository data…</div>}
    {data && <><div className="language-distribution">{languageRows.slice(0, 12).map(([name, bytes]) => <button key={name} className={technology === name ? "selected-chip" : ""} onClick={() => setTechnology(technology === name ? null : name)}><strong>{name}</strong><span>{((bytes / totalBytes) * 100).toFixed(1)}% of tracked bytes</span><i style={{ width: `${(bytes / totalBytes) * 100}%` }} /></button>)}</div>
    <div className="analytics-layout"><div className="constellation"><div className="constellation-core">BRAJESH<br /><small>technology constellation</small></div>{technologies.map(([name, category], index) => <button className={`tech-node tech-${index}`} onClick={() => setTechnology(technology === name ? null : name)} key={name} title={`${name} · ${category}`}>{name}</button>)}</div><div className="analytics-side"><div className="radar"><div className="radar-shape" /><span>FRONTEND</span><span>BACKEND</span><span>AI / ML</span><span>CLOUD</span><span>DEVOPS</span></div><h3>Activity radar</h3><p className="muted">A qualitative map of documented focus areas, not a score or proficiency rating.</p></div></div>
    <div className="mini-list"><div className="section-heading"><h2>{technology ? `${technology} repositories` : "Repository language explorer"}</h2><span className="muted">{visible.length} public repositories</span></div>{visible.slice(0, 30).map((repository) => <a className="mini-row" href={repository.url} target="_blank" rel="noreferrer" key={repository.name}><span>{repository.name}</span><span className="muted">{repository.language ?? "No primary language"}{repository.description ? ` · ${repository.description}` : ""}</span><b>↗</b></a>)}</div></>}
  </Shell>;
}

function Control({ go }: { go: (view: View) => void }) {
  const [input, setInput] = useState(""); const [history, setHistory] = useState(["Welcome, brajesh31-dev. Type help to see available commands."]);
  const [publicData, setPublicData] = useState<{ generatedAt: string; profile: { publicRepos: number; followers: number } } | null>(null);
  useEffect(() => {
    fetch(`${import.meta.env.BASE_URL}data/github-profile.json`).then((response) => response.ok ? response.json() : null).then((data) => setPublicData(data)).catch(() => setPublicData(null));
  }, []);
  const run = (command: string) => { const clean = command.trim().toLowerCase(); const answers: Record<string, string> = { help: "commands: about · projects · skills · languages · journey · achievements · github · contact · clear", about: "Brajesh Kumar — software engineer, AI/ML builder and open-source contributor.", projects: "10 flagship systems live in the Project Harbor.", skills: "full-stack · AI/ML · automation · cloud · DevOps · open source", languages: "Python · TypeScript · JavaScript · PHP · SQL", journey: "Learning → building → AI/ML → open source → community → innovation.", achievements: "AWS · GitHub Copilot · GSSoC · Holopin · custom technical badges.", github: "https://github.com/brajesh31-dev", contact: "Portfolio: https://brajesh31.com · Medium: https://medium.com/@brajesh31", clear: "" }; setHistory(clean === "clear" ? [] : [...history, `> ${command}`, answers[clean] ?? "Unknown command. Type help for a safe command list."]); setInput(""); };
  return <Shell eyebrow="05 · OPERATIONS" title="Developer control center" intro="A local, safe command surface for navigating the public profile. It never executes shell commands and does not expose private tokens.">
    <div className="control-grid"><div className="terminal"><div className="terminal-bar"><i /><i /><i /><span>brajesh@universe:~</span></div><div className="terminal-output">{history.map((line, index) => <div key={`${line}-${index}`}>{line}</div>)}</div><form onSubmit={(event) => { event.preventDefault(); run(input); }} className="terminal-form"><span>›</span><input value={input} onChange={(event) => setInput(event.target.value)} placeholder="type a command…" aria-label="Developer terminal command" /></form></div><div className="control-cards"><div className="live-signal"><div className="eyebrow">PUBLIC SIGNAL</div><h3>{publicData ? `${publicData.profile.publicRepos} repositories · ${publicData.profile.followers} followers` : "Public data unavailable"}</h3><p>{publicData ? `Generated ${new Date(publicData.generatedAt).toLocaleString()}. Private activity is not represented.` : "The app remains useful through its static profile data and README integrations."}</p></div><button className="feature-card" onClick={() => go("projects")}><div className="eyebrow">PROJECTS</div><h3>Project orbit</h3><p>Ten verified project destinations and technology relationships.</p></button><button className="feature-card" onClick={() => go("contributions")}><div className="eyebrow">ACTIVITY</div><h3>Contribution universe</h3><p>Generated maps, koi and contribution games in one coherent gallery.</p></button></div></div>
  </Shell>;
}

function Rpg({ go }: { go: (view: View) => void }) {
  const [selected, setSelected] = useState("Software Engineering");
  const nodes = ["Software Engineering", "Frontend", "Backend", "AI / ML", "Cloud", "DevOps", "Automation", "Open Source"];
  return <Shell eyebrow="06 · GAME SYSTEMS" title="RPG developer zone" intro="A playful interface for organizing real technologies and projects. It deliberately avoids fake levels, scores, rankings, or years of experience.">
    <div className="rpg-layout"><div className="character-stage"><div className="pixel-character">◉<br /><span>▣</span></div><div className="equipment">⌨ terminal　 ◇ APIs　 ◈ containers</div></div><div><div className="skill-tree">{nodes.map((node, index) => <button className={selected === node ? "skill selected" : "skill"} style={{ "--i": index } as React.CSSProperties} onClick={() => setSelected(node)} key={node}><span>{["⌘", "◫", "⇄", "✦", "☁", "⚙", "⚡", "♧"][index]}</span>{node}</button>)}</div><div className="detail-panel compact"><div><div className="eyebrow">SELECTED NODE</div><h3>{selected}</h3><p>{selected === "Open Source" ? "Public collaboration, community programs and shared learning." : `Tools and projects connected to ${selected.toLowerCase()} in the profile.`}</p></div></div></div></div><div className="quest-board"><div className="section-heading"><h2>Quest board</h2><span className="muted">verified activities and clearly marked future exploration</span></div><div className="quest-grid"><div><span className="tag done">COMPLETED / DOCUMENTED</span><p>Build full-stack products · explore AI/ML · contribute to communities · publish technical writing</p></div><div><span className="tag planned">FUTURE LAB</span><p>New experiments and emerging technologies remain plans until they are actually built.</p></div></div></div><button className="primary-button" onClick={() => go("contributions")}>Enter gaming collection ↗</button>
  </Shell>;
}

function Museum() {
  const [filter, setFilter] = useState("All"); const categories = ["All", ...achievements.map(([category]) => category)];
  return <Shell eyebrow="07 · CREDENTIALS" title="Achievement museum" intro="A categorized gallery that reuses the existing badges, certifications, GSSoC, Holopin and community visuals without inventing credential details.">
    <div className="toolbar"><select value={filter} onChange={(event) => setFilter(event.target.value)} aria-label="Filter achievement categories">{categories.map((category) => <option key={category}>{category}</option>)}</select><span className="muted">Open source images remain in the README gallery.</span></div><div className="museum-grid">{achievements.filter(([category]) => filter === "All" || category === filter).map(([category, description, url]) => <a className="museum-card" href={url} target="_blank" rel="noreferrer" key={category}><div className="museum-seal">✦</div><span className="tag">{category}</span><h3>{description}</h3><span>Open source destination ↗</span></a>)}</div><div className="callout">The full-size original badge wall, AWS credential images, Copilot badge, GSSoC images and Holopin wall remain preserved in the GitHub README.</div>
  </Shell>;
}

function Contributions() {
  return <Shell eyebrow="08 · CONTRIBUTION UNIVERSE" title="Contribution universe" intro="A single launchpad for the existing generated maps, activity art, koi pond and contribution games. The source workflows remain unchanged.">
    <div className="contribution-hero"><div className="galaxy">✦　·　◈　·　✧<br />　◌　✦　◌　·<br />✧　·　◈　✦</div><div><div className="eyebrow">GENERATED SIGNALS</div><h2>Every contribution leaves a mark.</h2><p>These are real generated assets and animations. Metaphorical environments are labelled as such; they do not turn visual decoration into fabricated metrics.</p></div></div><div className="contribution-grid">{contributionLinks.map(([name, url, type]) => <a className="contribution-card" href={url} target="_blank" rel="noreferrer" key={name}><span className="contribution-icon">◈</span><div><h3>{name}</h3><p>{type}</p></div><b>↗</b></a>)}</div>
  </Shell>;
}

function Knowledge() {
  const posts = [["MCP Is Dead.", "https://brajesh31.medium.com/mcp-is-dead-e2fd0f3ee38e"], ["Why Your API Shouldn’t Send Emails", "https://brajesh31.medium.com/why-your-api-shouldnt-send-emails-1f9f99de16a9"], ["Why Uber Doesn’t Use Cron Jobs", "https://brajesh31.medium.com/why-uber-doesnt-use-cron-jobs-8df43b100de4"]];
  return <Shell eyebrow="09 · KNOWLEDGE & COMMUNITY" title="Knowledge library" intro="Recent writing, collaboration paths, and the places where ideas become shared systems. The README Medium automation remains the source of latest posts.">
    <div className="knowledge-grid"><div><div className="eyebrow">LATEST ARTICLES</div><a className="article-row" href={`${import.meta.env.BASE_URL}flagship-projects/`}><span>↗</span><strong>Flagship project index</strong><b>↗</b></a>{posts.map(([title, url]) => <a className="article-row" href={url} target="_blank" rel="noreferrer" key={title}><span>01</span><strong>{title}</strong><b>↗</b></a>)}</div><div className="collab-card"><div className="eyebrow">COLLABORATION HUB</div><h2>Let’s build useful software.</h2><p>Open to thoughtful collaboration across AI products, full-stack applications, developer tools, infrastructure, automation, and open source.</p><div className="chips"><a href="https://brajesh31.com" target="_blank" rel="noreferrer">Portfolio ↗</a><a href="https://www.linkedin.com/in/brajesh-kumar-9b58651a8" target="_blank" rel="noreferrer">LinkedIn ↗</a><a href="https://www.youtube.com/@lifebetweencommit" target="_blank" rel="noreferrer">YouTube ↗</a><a href="https://x.com/lord_Brajesh" target="_blank" rel="noreferrer">X ↗</a></div></div></div>
  </Shell>;
}

export { App };

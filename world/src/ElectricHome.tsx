import { useEffect, useRef, useState, type ReactNode, type MouseEvent } from "react";
import { projects, technologies } from "./data";
import headerSnapshot from "../../profile-system/data/analytics/status/header-snapshot.json";
import "./electric.css";

type View = "home" | "world" | "journey" | "projects" | "analytics" | "control" | "rpg" | "museum" | "contributions" | "knowledge";
type Theme = "nebula" | "aurora";
type Scene = { title: string; path: string; description?: string; motion?: boolean };
type Row = { title: string; description: string; href: string };
const PROFILE = "https://github.com/brajesh31-dev";
const README = PROFILE + "/brajesh31-dev";
const PORTFOLIO = "https://brajesh31.com";
const BASE = import.meta.env.BASE_URL;
const G = "profile-system/generated/";
const C = G + "contribution-universe/";
const WAKATIME = "https://wakatime.com/@d55f1647-8848-4cc5-accd-7347e1a3d7b8";

// These are bundled locally by Vite; the README's canonical artwork is not copied
// into a second tracked asset tree or dependent on remote image requests.
const artwork = import.meta.glob([
  "../../assets/developer-world/*.svg",
  "../../assets/developer-odyssey/*.svg",
  "../../assets/developer-playground/*.svg",
  "../../assets/research-observatory/*.svg",
  "../../assets/publication-library/*.svg",
  "../../assets/hackathon-hall-of-fame/*.svg",
  "../../profile-system/generated/about/engineering-mindset/dark/mindset.svg",
  "../../profile-system/generated/about/developer-mixtape/dark/mixtape.svg",
  "../../profile-system/generated/engineering/how-*/dark/*.svg",
  "../../profile-system/generated/flagship-projects/projects/*/technical-view/dark/visual.svg",
  "../../profile-system/generated/project-universe/*/dark/visual.svg",
  "../../profile-system/generated/coding-activity/*/dark/visual.svg",
  "../../profile-system/generated/language-analytics/language-spectrum/dark/visual.svg",
  "../../profile-system/generated/contribution-universe/3d-map/profile-night-rainbow.svg",
  "../../profile-system/generated/contribution-universe/city/contribution-city.svg",
  "../../profile-system/generated/contribution-universe/skyline/skyline.svg",
  "../../profile-system/generated/contribution-universe/pacman/pacman-contribution-graph-dark.svg",
  "../../profile-system/generated/contribution-universe/snake/github-contribution-grid-snake-dark.svg",
  "../../profile-system/generated/contribution-universe/space-shooter/game.gif",
  "../../profile-system/generated/contribution-universe/breakout/custom.svg",
  "../../profile-system/generated/contribution-universe/minesweeper/minesweeper-contribution-graph-dark.svg",
  "../../profile-system/generated/contribution-universe/koi/koi.gif",
  "../../profile-system/generated/achievement-milestones/metrics/metrics-achievements.svg",
], { eager: true, query: "?url", import: "default" }) as Record<string, string>;
const portraitAssets = import.meta.glob("./assets/identity/*.jpg", { eager: true, query: "?url", import: "default" }) as Record<string, string>;
const portrait = portraitAssets["./assets/identity/20260718_163641.jpg"];

const social: [string, string, string][] = [
  ["Portfolio", "↗", PORTFOLIO], ["GitHub", "GH", PROFILE],
  ["LinkedIn", "in", "https://www.linkedin.com/in/brajesh31/"],
  ["YouTube", "▶", "https://www.youtube.com/@lifebetweencommit"],
  ["X", "𝕏", "https://x.com/lord_Brajesh"], ["Medium", "M", "https://medium.com/@brajesh31"],
  ["AI Atlas", "A", "https://getaiatlas.com/u/brajesh31-dev"],
  ["Instagram", "◎", "https://www.instagram.com/_brajesh31/"], ["WakaTime", "W", WAKATIME],
];
const directory: [string, string, string][] = [
  ["home", "Home", "Brajesh Kumar personal portrait"], ["social", "Social presence", "Portfolio GitHub LinkedIn YouTube X Medium AI Atlas Instagram WakaTime"],
  ["impact", "Engineering impact", "Repositories contributions packages awards metrics"], ["about", "About me", "Engineering philosophy"],
  ["engineering", "Engineering in practice", "Design ship secure innovate decisions architecture workflow"],
  ["projects", "Flagship projects", "Engineering exhibition project atlas"], ["open-source", "Open-source ecosystem", "npm UI libraries packages releases documentation"],
  ["universe", "My project universe", "Repository galaxy solar system mixtape constellation metro map launch"],
  ["skills", "Technical expertise", technologies.map(t => t[0]).join(" ")],
  ["research", "AI research and systems observatory", "Transformers GPT BPE Whisper Conformer agents"],
  ["publications", "Research publication library", "Papers references archive"], ["intelligence", "Developer intelligence", "Analytics commit clock commit weather languages WakaTime"],
  ["contributions", "Contribution universe", "3D map city skyline Pacman Snake Space Shooter Breakout Minesweeper Koi"],
  ["achievements", "Achievement museum", "Badges cloud GSSoC Holopin AI Atlas"],
  ["hackathons", "Hackathon hall of fame", "CodeSprint Technovate LOC ERR_404 Pixel Paranoia Technova NASA"],
  ["odyssey", "Developer odyssey", "Journey expedition coding mountain seven worlds"],
  ["world", "My developer world", "Metropolis space station world connection"],
  ["playground", "BrajeshOS and playground", "Terminal RPG inventory skill tree arcade Git Animals"],
  ["journal", "Engineering journal", "Articles Medium writing knowledge"],
  ["now", "Currently exploring", "Recent repositories interests experiments"], ["lounge", "Developer lounge", "Midnight coding studio quotes"],
  ["gateway", "Visitor gateway", "Site index navigation"], ["connect", "Engineering together", "Contact collaboration"],
];
const practice: Scene[] = [
  { title: "How I design", path: G + "engineering/how-i-design/dark/architecture.svg", description: "Architecture and system design." },
  { title: "How I ship", path: G + "engineering/how-i-ship/dark/pipeline.svg", description: "Reliable delivery and deployment." },
  { title: "How I secure", path: G + "engineering/how-i-secure/dark/security.svg", description: "Security throughout the engineering lifecycle." },
  { title: "How I innovate", path: G + "engineering/how-i-innovate/dark/innovation.svg", description: "Research and practical experimentation." },
  { title: "How I decide", path: G + "engineering/how-i-make-decisions/dark/decision-framework.svg", description: "Evidence-led decisions." },
];
const universe: Scene[] = [
  { title: "Repository Galaxy", path: G + "project-universe/galaxy/dark/visual.svg", description: "Public repository stars and language arms." },
  { title: "Solar System", path: G + "project-universe/solar/dark/visual.svg", description: "Language planets and repository moons." },
  { title: "Mixtape", path: G + "about/developer-mixtape/dark/mixtape.svg", description: "Latest-created public repositories." },
  { title: "Constellation", path: G + "project-universe/constellation/dark/visual.svg", description: "Repository relationships and signals." },
  { title: "Launch Timeline", path: G + "project-universe/launch/dark/visual.svg", description: "Repository creation order." },
  { title: "Metro Map", path: G + "project-universe/metro/dark/visual.svg", description: "Language routes and repository stations." },
  { title: "Project Map", path: G + "project-universe/map/dark/visual.svg", description: "Relationships from public metadata." },
];
const contributions: Scene[] = [
  { title: "3D Contribution Map", path: C + "3d-map/profile-night-rainbow.svg", motion: false },
  { title: "Contribution City", path: C + "city/contribution-city.svg" },
  { title: "Skyline", path: C + "skyline/skyline.svg" },
  { title: "Pacman", path: C + "pacman/pacman-contribution-graph-dark.svg" },
  { title: "Snake", path: C + "snake/github-contribution-grid-snake-dark.svg" },
  { title: "Space Shooter", path: C + "space-shooter/game.gif" },
  { title: "Breakout", path: C + "breakout/custom.svg" },
  { title: "Minesweeper", path: C + "minesweeper/minesweeper-contribution-graph-dark.svg" },
  { title: "Koi Pond", path: C + "koi/koi.gif" },
];
const odyssey: Scene[] = [
  { title: "Engineering Expedition", path: "assets/developer-odyssey/engineering-expedition.svg" },
  { title: "Coding Mountain", path: "assets/developer-odyssey/coding-mountain.svg" },
  { title: "Engineering Evolution", path: "assets/developer-odyssey/engineering-evolution.svg" },
  { title: "Seven Worlds", path: "assets/developer-odyssey/seven-worlds.svg" },
  { title: "The Road Ahead", path: "assets/developer-odyssey/road-ahead.svg" },
];
const worlds: Scene[] = [
  { title: "Developer Metropolis", path: "assets/developer-world/metropolis.svg" },
  { title: "Space Station", path: "assets/developer-world/space-station.svg" },
  { title: "World Connection", path: "assets/developer-world/world-connection.svg" },
];
const research: Scene[] = [
  { title: "Foundation models", path: "assets/research-observatory/foundation.svg" },
  { title: "Speech intelligence", path: "assets/research-observatory/speech.svg" },
  { title: "Efficient AI", path: "assets/research-observatory/efficiency.svg" },
  { title: "Proposed frontiers", path: "assets/research-observatory/frontier.svg" },
];
const skills = [
  ["Programming foundations", "Python · JavaScript · TypeScript · C · C++ · Go · Java"],
  ["Frontend & UI engineering", "React · HTML · CSS · UI systems · Motion"],
  ["Backend & distributed systems", "API design · Authentication · Services"],
  ["Data & analytics", "Databases · Scientific computing · Data engineering"],
  ["AI & intelligent systems", "Machine learning · Deep learning · LLMs · Agents"],
  ["Cloud & DevOps", "Containers · CI/CD · Infrastructure · Observability"],
  ["Software quality", "Testing · Git · Code quality · Developer tooling"],
  ["Emerging technology", "Mobile · XR/AR · Creative development"],
];
const awards = [
  ["CodeSprint", "Winner"], ["Technovate", "AI/ML Track Winner"], ["LOC Hackathon", "Track Winner"],
  ["ERR_404 National", "First Runner-up"], ["Pixel Paranoia", "UI/UX First Runner-up"], ["Technova", "Third Prize"],
  ["NASA Space Apps", "Global hackathon participation"],
];
const articles: Row[] = [
  { title: "MCP Is Dead", description: "AI systems and developer tooling", href: "https://brajesh31.medium.com/mcp-is-dead-e2fd0f3ee38e" },
  { title: "Why Uber Doesn't Use Cron Jobs", description: "Distributed systems", href: "https://brajesh31.medium.com/why-uber-doesnt-use-cron-jobs-8df43b100de4" },
  { title: "Why Your API Shouldn't Send Emails", description: "Backend architecture", href: "https://brajesh31.medium.com/why-your-api-shouldnt-send-emails-1f9f99de16a9" },
];

type Snapshot = { sources: {
  github?: { lastSuccessfulAt?: string | null; data?: { repositories?: number; followers?: number; stars?: number; recent?: { name: string; url: string; language?: string | null }[] } | null };
  graphql?: { data?: { total?: number; from?: string; to?: string } | null };
  registry?: { data?: { packages?: { name: string; evidence: string }[] } | null };
  downloads?: { data?: { to?: string; totals?: Record<string, number> } | null };
} };
const snapshot = (headerSnapshot as unknown as Snapshot).sources;
const showNumber = (v: number | undefined) => typeof v === "number" ? v.toLocaleString("en-US") : "—";
const hrefProps = (href: string) => href.startsWith("https://") ? { target: "_blank", rel: "noreferrer" } : {};
const sectionHref = (id: string) => "#e-" + id;

function Section({ id, tone = "", children }: { id: string; tone?: string; children: ReactNode }) {
  const n = directory.findIndex(d => d[0] === id);
  return <section id={"e-" + id} className={"e-section " + tone} aria-labelledby={"e-heading-" + id}>
    <div className="e-wrap">
      <div className="e-section-label e-mono"><span><b>{String(n + 1).padStart(2, "0")}</b>{directory[n]?.[1]}</span><span>Developer universe / 031</span></div>
      {children}
    </div>
  </section>;
}
function Heading({ id, children }: { id: string; children: ReactNode }) {
  return <h2 id={"e-heading-" + id}>{children}</h2>;
}
function Link({ href, children }: { href: string; children: ReactNode }) {
  return <a className="e-textlink" href={href} {...hrefProps(href)}>{children} ↗</a>;
}
function Tags({ items }: { items: string[] }) {
  return <div className="e-tags">{items.map(t => <span key={t}>{t}</span>)}</div>;
}
function Art({ scene, paused = false }: { scene: Scene; paused?: boolean }) {
  const [failed, setFailed] = useState(false);
  const src = artwork["../../" + scene.path];
  const stopped = paused && scene.motion !== false;
  useEffect(() => setFailed(false), [src]);
  return <div className="e-art">
    {!src || failed || stopped ? <div className="e-art-unavailable">
      <strong>{scene.title}</strong>
      <small>{stopped ? "Motion paused — resume animation to view this artwork." : "Original artwork unavailable."}</small>
      <a href={README + "/blob/main/" + scene.path} target="_blank" rel="noreferrer">View original on GitHub ↗</a>
    </div> : <img src={src} alt={scene.title + " — original README artwork"} loading="lazy" decoding="async" onError={() => setFailed(true)} />}
  </div>;
}
function Gallery({ items, paused }: { items: Scene[]; paused: boolean }) {
  const [active, setActive] = useState(0);
  const scene = items[active];
  const move = (offset: number) => setActive(i => (i + offset + items.length) % items.length);
  return <div>
    <div className="e-tabs" role="group" aria-label="Choose artwork">{items.map((item, i) => <button key={item.title} aria-pressed={i === active} onClick={() => setActive(i)}>{item.title}</button>)}</div>
    <Art key={scene.path} scene={scene} paused={paused} />
    <div className="e-scene-caption"><div><strong>{scene.title}</strong><small>{scene.description || "Original profile visual collection"}</small></div><div><button className="e-tool" onClick={() => move(-1)} aria-label="Previous artwork">←</button><button className="e-tool" onClick={() => move(1)} aria-label="Next artwork">→</button></div></div>
  </div>;
}
function Rows({ items }: { items: Row[] }) {
  return <div className="e-lines">{items.map((r, i) => <a key={r.title} href={r.href} {...hrefProps(r.href)} className="e-row"><span className="e-mono e-muted">{String(i + 1).padStart(2, "0")}</span><div><strong>{r.title}</strong><small>{r.description}</small></div><span className="e-arrow">↗</span></a>)}</div>;
}
function Terminal({ jump }: { jump: (id: string) => void }) {
  const [input, setInput] = useState("");
  const [output, setOutput] = useState("BrajeshOS / Developer Universe\nType help to explore the public profile.");
  const commands: Record<string, string> = { about: "about", projects: "projects", research: "research", universe: "universe", skills: "skills", world: "world", achievements: "achievements", journal: "journal" };
  return <div className="e-terminal">
    <div className="e-terminal-head"><span>● ● ● &nbsp; BRAJESHOS</span><span>LOCAL NAVIGATION</span></div>
    <div className="e-terminal-output" aria-live="polite">{output}</div>
    <form onSubmit={e => { e.preventDefault(); const cmd = input.trim().toLowerCase(); setInput(""); if (cmd === "clear") setOutput(""); else if (cmd === "help") setOutput("Commands: " + Object.keys(commands).join(", ") + ", clear"); else if (Object.hasOwn(commands, cmd)) { setOutput("Opening " + cmd + "…"); jump(commands[cmd]); } else setOutput("Unknown command. Type help."); }}>
      <span>bk@31:~$</span><input aria-label="Developer terminal command" value={input} onChange={e => setInput(e.target.value)} placeholder="help" autoComplete="off" /><button type="submit">Run</button>
    </form>
  </div>;
}

export function ElectricHome({ go, theme, setTheme }: { go: (view: View) => void; theme: Theme; setTheme: (theme: Theme) => void }) {
  const [menu, setMenu] = useState(false);
  const [paused, setPaused] = useState(() => window.matchMedia("(prefers-reduced-motion: reduce)").matches);
  const [appearance, setAppearance] = useState<"manual" | "system">("manual");
  const [progress, setProgress] = useState(0);
  const [query, setQuery] = useState("");
  const [portraitError, setPortraitError] = useState(false);
  const [copied, setCopied] = useState(false);
  const [note, setNote] = useState(0);
  const dialog = useRef<HTMLDialogElement>(null);
  const searchInput = useRef<HTMLInputElement>(null);
  const menuButton = useRef<HTMLButtonElement>(null);
  const searchButton = useRef<HTMLButtonElement>(null);
  const notes = ["Make it work. Make it useful. Make it better.", "Curiosity is an engineering tool.", "Understand the problem before building the solution.", "Good software is built one decision at a time."];
  const openSearch = () => { setQuery(""); dialog.current?.showModal(); searchInput.current?.focus(); };
  const closeSearch = () => { dialog.current?.close(); };
  const toggleTheme = () => { setAppearance("manual"); setTheme(theme === "nebula" ? "aurora" : "nebula"); };
  const jump = (id: string) => {
    closeSearch(); setMenu(false);
    const target = document.getElementById("e-" + id);
    if (target) target.scrollIntoView({ behavior: paused ? "auto" : "smooth", block: "start" });
  };
  const onNavigate = (e: MouseEvent<HTMLDivElement>) => {
    const anchor = (e.target as Element).closest<HTMLAnchorElement>('a[href^="#e-"]');
    if (anchor) { e.preventDefault(); jump(anchor.getAttribute("href")!.slice(3)); }
  };
  useEffect(() => {
    const scroll = () => setProgress(Math.min(100, window.scrollY / Math.max(1, document.documentElement.scrollHeight - innerHeight) * 100));
    const resize = () => scroll();
    const key = (e: KeyboardEvent) => {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") { e.preventDefault(); if (!dialog.current?.open) openSearch(); }
      if (e.key === "Escape") setMenu(false);
    };
    window.addEventListener("scroll", scroll, { passive: true });
    window.addEventListener("resize", resize);
    window.addEventListener("keydown", key);
    scroll();
    return () => { window.removeEventListener("scroll", scroll); window.removeEventListener("resize", resize); window.removeEventListener("keydown", key); };
  }, []);
  useEffect(() => {
    if (appearance !== "system") return;
    const media = matchMedia("(prefers-color-scheme: light)");
    const update = () => setTheme(media.matches ? "aurora" : "nebula");
    update(); media.addEventListener("change", update);
    return () => media.removeEventListener("change", update);
  }, [appearance, setTheme]);

  const searchItems = [
    ...directory.map(([id, name, keywords]) => ({ name, keywords, href: sectionHref(id) })),
    ...projects.map(p => ({ name: p.title, keywords: p.description + " " + p.technologies.join(" "), href: BASE + "flagship-projects/" + p.id + "/" })),
    ...articles.map(a => ({ name: a.title, keywords: a.description, href: a.href })),
  ].filter(item => (item.name + " " + item.keywords).toLowerCase().includes(query.toLowerCase().trim()));
  const gh = snapshot.github?.data;
  const packages = snapshot.registry?.data?.packages;
  const metrics = [
    ["Public repositories", showNumber(gh?.repositories), "GitHub public inventory"],
    ["Contributions", showNumber(snapshot.graphql?.data?.total), "365-day public calendar"],
    ["Hackathon awards", showNumber(awards.length - 1), "Documented awards"],
    ["Published packages", showNumber(packages?.length), "Verified package registry"],
    ["Followers", showNumber(gh?.followers), "Current account"],
    ["Repository stars", showNumber(gh?.stars), "Owned public non-forks"],
    ["Package downloads", showNumber(snapshot.downloads?.data?.totals?.["30"]), "30-day period"],
    ["Flagship projects", showNumber(projects.length), "Curated project atlas"],
  ];
  const selected = ["bharat-xr-platform", "self-healing-ids", "multi-agent-observability", "agrotech-ai"].map(id => projects.find(p => p.id === id)).filter(p => p !== undefined);
  const packageName = packages?.[0]?.name;
  const install = packageName ? "npm install " + packageName : "";
  const recent: Row[] = (gh?.recent ?? []).map(p => ({ title: p.name, description: p.language || "Public repository", href: p.url }));
  const menuLinks = directory.filter(([id]) => !["social", "impact", "now", "lounge"].includes(id));

  return <div className={"electric-home" + (paused ? " e-paused" : "")} onClick={onNavigate}>
    <header className="e-header">
      <div className="e-wrap e-header-inner">
        <a className="e-brand" href="#e-home"><span className="e-mark">31.</span><span className="e-wordmark">brajesh.31<small>DEVELOPER UNIVERSE</small></span></a>
        <nav className="e-nav" aria-label="Primary navigation"><a href="#e-home">Home</a><a href="#e-about">About</a><a href="#e-projects">Projects</a><a href="#e-research">Research</a><a href="#e-journal">Journal</a><button ref={menuButton} aria-expanded={menu} aria-controls="electric-explore-menu" onClick={() => setMenu(!menu)}>Explore ⌄</button></nav>
        <div className="e-tools">
          <button className="e-tool" ref={searchButton} aria-label="Search and command palette" title="Search (Ctrl+K)" onClick={openSearch}>⌕</button>
          <button className="e-tool" aria-label="Switch theme" title="Switch theme" onClick={toggleTheme}>{theme === "aurora" ? "☀" : "◐"}</button>
          <button className="e-tool" aria-label={paused ? "Resume motion" : "Pause motion"} aria-pressed={paused} onClick={() => setPaused(!paused)}>{paused ? "▶" : "Ⅱ"}</button>
          <button className="e-tool e-mobile" aria-label="Toggle navigation" aria-expanded={menu} aria-controls="electric-explore-menu" onClick={() => setMenu(!menu)}>☰</button>
          <a className="e-tool e-github" aria-label="GitHub" href={PROFILE} target="_blank" rel="noreferrer">GH</a>
          <a className="e-button" href="#e-connect">Connect ↗</a>
        </div>
      </div>
      <div className="e-progress" style={{ width: progress + "%" }} />
      {menu && <nav className="e-menu" id="electric-explore-menu" aria-label="Explore all homepage sections">{menuLinks.map(([id, label]) => <a href={sectionHref(id)} key={id}>{label} ↗</a>)}<a href={PORTFOLIO} target="_blank" rel="noreferrer">Personal portfolio ↗</a></nav>}
    </header>
    <main>
      <section className="e-hero" id="e-home" aria-labelledby="e-hero-heading"><div className="e-wrap">
        <div className="e-meta e-mono"><span><i className="e-dot" />OPEN TO CONNECT</span><span>SOFTWARE / AI / OPEN SOURCE</span></div>
        <div className="e-hero-grid">
          <div><div className="e-mono e-muted">Hey, I'm Brajesh Kumar.</div><h1 id="e-hero-heading">Engineering<br />without <span>limits.</span></h1>
            <p>I build at the intersection of <strong>artificial intelligence, full-stack engineering and developer experience.</strong> Turning ideas into intelligent systems, useful products and meaningful digital experiences.</p>
            <div className="e-actions"><a className="e-button" href="#e-universe">Explore my universe ↘</a><a className="e-button e-outline" href="#e-projects">View projects ↗</a></div>
          </div>
          <div className="e-portrait">
            {portrait && !portraitError ? <img src={portrait} alt="Brajesh Kumar's original supplied photograph" fetchPriority="high" onError={() => setPortraitError(true)} /> : <div className="e-portrait-fallback"><strong>BK.</strong><span className="e-mono">Original portrait pending upload</span></div>}
            <span className="e-portrait-label e-mono">Portrait / 01</span><div className="e-nameplate"><strong>Brajesh Kumar</strong><small>Software Engineer · AI &amp; Full-Stack Products</small></div>
          </div>
        </div>
        <div className="e-hero-strip e-mono e-muted"><span>AI &amp; intelligent systems</span><span>Engineering &amp; design</span><span>Open-source development</span><a href="#e-impact">Scroll ↓</a></div>
      </div></section>
      <section className="e-social" id="e-social" aria-label="Social presence"><div className="e-wrap"><div className="e-mono e-muted">02 / Find me across the internet</div><div className="e-social-grid">{social.map(([label, mark, url]) => <a href={url} target="_blank" rel="noreferrer" key={label}><b aria-hidden="true">{mark}</b>{label}</a>)}</div></div></section>
      <Section id="impact"><Heading id="impact">Built. Shipped. <em>Measured.</em></Heading><div className="e-metrics">{metrics.map(([label, value, source]) => <div className="e-metric" key={label}><span>{label}</span><strong>{value}</strong><small>{source}</small></div>)}</div><div className="e-source">Repository-generated public snapshot{snapshot.github?.lastSuccessfulAt ? " · " + snapshot.github.lastSuccessfulAt.slice(0, 10) : ""}. Contribution counts are not coding time. <a href={WAKATIME} target="_blank" rel="noreferrer">WakaTime source ↗</a></div></Section>
      <div className="e-band" aria-hidden="true"><div className="e-ticker">{Array.from({ length: 2 }, (_, i) => <span key={i}>DESIGN WITH INTENT &nbsp; ✳ &nbsp; ENGINEER WITH CURIOSITY &nbsp; ✳ &nbsp; BUILD WITHOUT LIMITS &nbsp; ✳ &nbsp;</span>)}</div></div>
      <Section id="about" tone="e-paper"><div className="e-split"><div><Heading id="about">Curiosity<br />meets <em>craft.</em></Heading><p>I turn ideas into reliable products and build tools that simplify complex engineering workflows. I explore emerging technologies through practical implementation, research and open-source work.</p><Tags items={["AI & Agents", "Full-stack systems", "Developer tools", "Research"]} /><Link href={PORTFOLIO}>Discover my portfolio</Link></div><Art scene={{ title: "Engineering mindset", path: G + "about/engineering-mindset/dark/mindset.svg" }} paused={paused} /></div></Section>
      <Section id="engineering"><div className="e-intro"><Heading id="engineering">How I build<br />what I build.</Heading><p>Architecture, implementation, reliability and the decisions behind the system.</p></div><Gallery items={practice} paused={paused} /><div style={{ marginTop: 20 }}><Link href={README + "#engineering-in-practice"}>Engineering in practice</Link></div></Section>
      <Section id="projects"><div className="e-intro"><Heading id="projects">Ideas made <em>real.</em></Heading><p>Selected projects from the original engineering atlas, across intelligent systems, software and immersive experiences.</p></div><div className="e-projects">{selected.map(p => <a className="e-project" key={p.id} href={BASE + "flagship-projects/" + p.id + "/"}><Art scene={{ title: p.title, path: G + "flagship-projects/projects/" + p.id + "/technical-view/dark/visual.svg", motion: false }} /><div className="e-project-caption"><div><strong>{p.title}</strong><small>{p.category} · {p.description}</small></div><span className="e-arrow">↗</span></div></a>)}</div><div style={{ marginTop: 24 }}><button className="e-button e-outline" onClick={() => go("projects")}>Explore all {projects.length} flagship projects ↗</button></div></Section>
      <Section id="open-source" tone="e-paper"><div className="e-split"><div><Heading id="open-source">Useful by <em>design.</em></Heading><p>Open-source libraries, developer tools, documented releases and practical experiments.</p><Link href={PROFILE + "?tab=repositories"}>Browse repositories</Link></div><div className="e-package"><span className="e-mono e-muted">Package ecosystem / npm</span><h3>{packageName || "Published libraries"}</h3><p>Installation, documentation and public release information.</p>{install && <><div className="e-code"><code>{install}</code><button onClick={async () => { try { await navigator.clipboard.writeText(install); setCopied(true); } catch { setCopied(false); } }}>{copied ? "Copied" : "Copy"}</button></div><div style={{ marginTop: 18 }}><Link href={"https://www.npmjs.com/package/" + packageName}>View package</Link></div></>}</div></div></Section>
      <Section id="universe"><Heading id="universe">Every repository.<br />Its own <em>world.</em></Heading><p>Explore the original animated repository visualizations from the README, together in one environment.</p><Gallery items={universe} paused={paused} /><div style={{ marginTop: 20 }}><Link href={BASE + "project-universe/"}>Open repository universe</Link></div></Section>
      <Section id="skills"><Heading id="skills">Tools for <em>possibilities.</em></Heading><div className="e-matrix">{skills.map(([title, desc], i) => <article key={title}><small className="e-mono">{String(i + 1).padStart(2, "0")} / domain</small><h3>{title}</h3><p>{desc}</p></article>)}</div><div style={{ marginTop: 20 }}><Link href={README + "#-technical-expertise"}>Full technical expertise</Link></div></Section>
      <Section id="research" tone="e-blue"><div className="e-intro"><Heading id="research">Intelligence<br /><em>in motion.</em></Heading><p>From foundational language models to autonomous systems: experiments, architecture and implementation.</p></div><Gallery items={research} paused={paused} /><Tags items={["Transformers", "Custom GPT & BPE", "Whisper", "Conformer", "LLM optimization", "AI agents"]} /><Link href={README + "#-ai-research--systems-observatory"}>Explore the research observatory</Link></Section>
      <Section id="publications" tone="e-paper"><div className="e-split"><div><Heading id="publications">A record of <em>discovery.</em></Heading><p>Research references, technical findings, documented experiments and directions for future study.</p><Link href={README + "#-research-publication-library"}>Open research archive</Link></div><Art scene={{ title: "Publication archive", path: "assets/publication-library/archive.svg" }} paused={paused} /></div></Section>
      <Section id="intelligence"><Heading id="intelligence">The patterns<br />behind the code.</Heading><p>Language distribution, commit activity, repository insights and productivity with their actual data sources.</p><div className="e-art-pair"><Art scene={{ title: "Commit Clock", path: G + "coding-activity/commit-clock/dark/visual.svg" }} paused={paused} /><Art scene={{ title: "Commit Weather", path: G + "coding-activity/commit-weather/dark/visual.svg" }} paused={paused} /></div><Art scene={{ title: "Programming language spectrum", path: G + "language-analytics/language-spectrum/dark/visual.svg" }} paused={paused} /><div className="e-actions" style={{ marginTop: 20 }}><button className="e-button e-outline" onClick={() => go("analytics")}>Explore analytics ↗</button><Link href={WAKATIME}>WakaTime activity</Link></div></Section>
      <Section id="contributions"><Heading id="contributions">Every commit<br />leaves a <em>trace.</em></Heading><Gallery items={contributions} paused={paused} /><div style={{ marginTop: 20 }}><button className="e-button e-outline" onClick={() => go("contributions")}>Full contribution universe ↗</button></div></Section>
      <Section id="achievements" tone="e-paper"><div className="e-split"><div><Heading id="achievements">Milestones.<br />Not just <em>numbers.</em></Heading><p>A curated gallery of technical achievements, badges, cloud learning, community participation, GSSoC and Holopin.</p><Tags items={["Technical achievements", "Cloud & certifications", "GSSoC", "Holopin", "AI Atlas"]} /><button className="e-button e-outline" onClick={() => go("museum")}>Explore the museum ↗</button></div><Art scene={{ title: "GitHub achievements", path: G + "achievement-milestones/metrics/metrics-achievements.svg", motion: false }} /></div></Section>
      <Section id="hackathons"><Heading id="hackathons">Pressure creates <em>possibility.</em></Heading><Art scene={{ title: "Hackathon Hall of Fame", path: "assets/hackathon-hall-of-fame/trophy-museum.svg" }} paused={paused} /><div style={{ marginTop: 20 }}><Rows items={awards.map(([title, description]) => ({ title, description, href: README + "#-hackathon-hall-of-fame" }))} /></div></Section>
      <Section id="odyssey"><div className="e-intro"><Heading id="odyssey">Always <em>ascending.</em></Heading><p>A journey through the disciplines, challenges and experiments that shape my approach to engineering.</p></div><Gallery items={odyssey} paused={paused} /><div style={{ marginTop: 20 }}><button className="e-button e-outline" onClick={() => go("journey")}>Explore the journey ↗</button></div></Section>
      <Section id="world"><Heading id="world">More than code.<br /><em>Entire worlds.</em></Heading><Gallery items={worlds} paused={paused} /><div style={{ marginTop: 20 }}><button className="e-button e-outline" onClick={() => go("world")}>Enter developer world ↗</button></div></Section>
      <Section id="playground"><Heading id="playground">Enter the <em>system.</em></Heading><div className="e-split"><Art scene={{ title: "Engineering Command Center", path: "assets/developer-playground/command-center.svg" }} paused={paused} /><Terminal jump={jump} /></div><Tags items={["Command center", "File explorer", "RPG character", "Skill tree", "Inventory", "Developer arcade", "Git Animals"]} /><div className="e-actions"><button className="e-button e-outline" onClick={() => go("control")}>Control center ↗</button><button className="e-button e-outline" onClick={() => go("rpg")}>RPG workshop ↗</button></div></Section>
      <Section id="journal" tone="e-paper"><Heading id="journal">Ideas worth <em>sharing.</em></Heading><Rows items={articles} /><div style={{ marginTop: 20 }}><Link href="https://medium.com/@brajesh31">Read the journal</Link></div></Section>
      <Section id="now"><div className="e-split"><div><Heading id="now">What's <em>next?</em></Heading><p>Exploring intelligent agents, efficient AI systems, software engineering and creative developer experiences.</p><Link href={PROFILE + "?tab=repositories"}>Recently updated repositories</Link></div>{recent.length ? <Rows items={recent} /> : <p>Recent repository data unavailable.</p>}</div></Section>
      <Section id="lounge"><Heading id="lounge">Between the <em>commits.</em></Heading><Art scene={{ title: "Midnight Coding Studio", path: "assets/developer-playground/midnight-studio.svg" }} paused={paused} /><div className="e-scene-caption"><div className="e-quote">{notes[note]}</div><button className="e-tool" aria-label="Another developer note" onClick={() => setNote((note + 1) % notes.length)}>↻</button></div></Section>
      <Section id="gateway" tone="e-paper"><Heading id="gateway">Where would you<br />like to <em>go?</em></Heading><Rows items={directory.filter(([id]) => !["home", "social", "gateway", "connect"].includes(id)).map(([id, title, description]) => ({ title, description, href: sectionHref(id) }))} /></Section>
      <Section id="connect" tone="e-blue"><Heading id="connect">Good things are<br />built together.</Heading><p>Open-source collaboration, research, engineering opportunities and meaningful conversations.</p><div className="e-actions"><a className="e-button" style={{ background: "#fff", color: "#14244d", borderColor: "white" }} href={PORTFOLIO + "/#contact"} target="_blank" rel="noreferrer">Let's connect ↗</a><a className="e-button e-outline" href={PROFILE} target="_blank" rel="noreferrer">Explore GitHub ↗</a></div></Section>
    </main>
    <footer className="e-footer" id="e-footer"><div className="e-wrap e-footer-inner">
      <div className="e-section-label e-mono"><span>THE DEVELOPER UNIVERSE / 031</span><span>ALWAYS BUILDING.</span></div>
      <h2>Build things<br />that <span>matter.</span></h2><p className="e-muted">Brajesh Kumar — software engineer exploring intelligence, technology and the art of building useful software.</p>
      <div className="e-footer-grid">
        <div><strong>Connect</strong>{social.filter(([name]) => ["Portfolio", "GitHub", "LinkedIn", "WakaTime"].includes(name)).map(([name, , href]) => <a key={name} href={href} target="_blank" rel="noreferrer">{name} ↗</a>)}<a href={PORTFOLIO + "/#contact"} target="_blank" rel="noreferrer">Professional contact ↗</a></div>
        <div><strong>Explore</strong>{["about", "projects", "skills", "research", "journal", "open-source"].map(id => <a key={id} href={sectionHref(id)}>{directory.find(d => d[0] === id)?.[1]}</a>)}</div>
        <div><strong>Universe</strong>{["universe", "world", "contributions", "playground", "achievements", "odyssey"].map(id => <a key={id} href={sectionHref(id)}>{directory.find(d => d[0] === id)?.[1]}</a>)}</div>
        <div><strong>Elsewhere</strong>{social.filter(([name]) => ["YouTube", "X", "Medium", "Instagram", "AI Atlas"].includes(name)).map(([name, , href]) => <a key={name} href={href} target="_blank" rel="noreferrer">{name} ↗</a>)}</div>
      </div>
      <div style={{ marginTop: 30 }}><Art scene={{ title: "The Road Ahead", path: "assets/developer-odyssey/road-ahead.svg" }} paused={paused} /></div>
      <div className="e-signature" aria-hidden="true">brajesh<b>.</b>31</div>
      <div className="e-footer-bottom"><span>© Brajesh Kumar</span><span>Electric Signature · Homepage v1</span><a href={README} target="_blank" rel="noreferrer">Source &amp; attribution ↗</a><a href={BASE + "sitemap.xml"}>Sitemap</a><a href="#e-home">Back to top ↑</a></div>
      <div className="e-footer-bottom"><span>Data snapshot: {snapshot.github?.lastSuccessfulAt?.slice(0, 10) || "unavailable"}</span><button onClick={toggleTheme}>Switch appearance</button><button onClick={() => setAppearance("system")}>Use system appearance{appearance === "system" ? " ✓" : ""}</button><button onClick={() => setPaused(!paused)}>{paused ? "Resume" : "Pause"} motion</button></div>
    </div></footer>
    {progress > 3 && <button className="e-backtop" aria-label="Back to top" onClick={() => jump("home")}>↑</button>}
    <dialog className="e-dialog" ref={dialog} aria-label="Search Developer Universe" onClose={() => searchButton.current?.focus()} onClick={e => { if (e.target === dialog.current) closeSearch(); }}>
      <div className="e-dialog-head"><span aria-hidden="true">⌕</span><input ref={searchInput} aria-label="Search sections, projects and technologies" placeholder="Search sections, projects, technologies…" value={query} onChange={e => setQuery(e.target.value)} onKeyDown={e => { if (e.key === "Enter" && searchItems.length) { const href = searchItems[0].href; if (href.startsWith("#e-")) jump(href.slice(3)); else if (href.startsWith("https://")) window.open(href, "_blank", "noopener,noreferrer"); else window.location.assign(href); } }} /><button className="e-tool" onClick={closeSearch} aria-label="Close search">×</button></div>
      <div className="e-search-results">{searchItems.length ? searchItems.map(item => <a key={item.href + item.name} href={item.href} {...hrefProps(item.href)}>{item.name} ↗</a>) : <p className="e-muted">No matching content.</p>}</div>
    </dialog>
  </div>;
}

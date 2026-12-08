import { useEffect, useRef, useState, type MouseEvent } from "react";
import { locations } from "./data";
import metropolis from "../../assets/developer-world/metropolis.svg?url";
import station from "../../assets/developer-world/space-station.svg?url";
import transit from "../../assets/developer-world/world-connection.svg?url";
import metropolisRaw from "../../assets/developer-world/metropolis.svg?raw";
import stationRaw from "../../assets/developer-world/space-station.svg?raw";
import transitRaw from "../../assets/developer-world/world-connection.svg?raw";
import "./electric.css";
import "./electric-world.css";

type View = "home" | "world" | "journey" | "projects" | "analytics" | "control" | "rpg" | "museum" | "contributions" | "knowledge";
type Theme = "nebula" | "aurora";
const profile = "https://github.com/brajesh31-dev";
const portfolio = "https://brajesh31.com";
const routes: [View, string][] = [
  ["home", "Home"], ["world", "Developer World"], ["journey", "Developer Journey"], ["projects", "Flagship Projects"],
  ["analytics", "Developer Intelligence"], ["control", "BrajeshOS"], ["rpg", "RPG Zone"], ["museum", "Achievement Museum"],
  ["contributions", "Contribution Universe"], ["knowledge", "Engineering Journal"],
];
const scenes = [
  { name: "Developer Metropolis", label: "Earth", chapter: "Terrestrial engineering", desc: "Six illustrated engineering districts. One connected digital city.", url: metropolis, raw: metropolisRaw, modules: ["AI Lab", "Research Observatory", "Software Studio", "Cloud Deck", "Open Source", "Creative Hub"] },
  { name: "The World Connection", label: "Transit", chapter: "Earth to orbit", desc: "Create locally. Think globally. Explore beyond.", url: transit, raw: transitRaw, modules: ["Developer Metropolis", "Orbital Headquarters"] },
  { name: "Developer Space Station", label: "Orbit", chapter: "Orbital engineering", desc: "An illustrative orbital headquarters for research and engineering.", url: station, raw: stationRaw, modules: ["AI Systems", "Research Module", "Solar Infrastructure", "Software Engineering", "Open-Source Network", "Platform Engineering"] },
];
const symbols = ["⌬", "▣", "◌", "♧", "⚓", "⌂", "◎", "⚒", "♜", "✦"];
const shortNames = ["AI Lab", "Full-Stack HQ", "Cloud City", "Open Source", "Project Harbor", "Community", "Data Observatory", "Tools Workshop", "Security", "Innovation Island"];
const technologies = ["Models · agents · vision", "Products · APIs · databases", "Containers · CI/CD · observability", "Collaboration · contributions", "Flagship systems · repositories", "Writing · community", "Languages · repository analytics", "Automation · developer tooling", "Defensive engineering · self-healing systems", "Future experiments · research"];
const positions = [[17,17],[50,17],[83,17],[17,40],[50,40],[83,40],[17,63],[50,63],[83,63],[50,85]];

// A static presentation of the same original SVG for manual pause and reduced motion.
// Never alter the canonical README artwork on disk. Render through an image URL,
// not injected markup; remove SMIL and disable CSS animation in the derived copy.
function still(raw: string): string {
  const doc = new DOMParser().parseFromString(raw, "image/svg+xml");
  doc.querySelectorAll("animate, animateTransform, animateMotion, set").forEach(node => node.remove());
  const style = doc.createElementNS("http://www.w3.org/2000/svg", "style");
  style.textContent = "*{animation:none!important;transition:none!important}.moving{display:none!important}.still{display:inline!important}";
  doc.documentElement.append(style);
  return "data:image/svg+xml;charset=utf-8," + encodeURIComponent(new XMLSerializer().serializeToString(doc));
}
const staticScenes = scenes.map(s => still(s.raw));
function SceneImage({ index, paused, lazy = false }: { index: number; paused: boolean; lazy?: boolean }) {
  return <img className="ew-original" src={paused ? staticScenes[index] : scenes[index].url} alt={scenes[index].name + " — original README artwork"} loading={lazy ? "lazy" : "eager"} decoding="async" data-static={paused} />;
}

export function ElectricWorld({ go, theme, setTheme }: { go: (view: View) => void; theme: Theme; setTheme: (theme: Theme) => void }) {
  const [scene, setScene] = useState(0);
  const [selected, setSelected] = useState(0);
  const [paused, setPaused] = useState(() => matchMedia("(prefers-reduced-motion: reduce)").matches);
  const [menu, setMenu] = useState(false);
  const [progress, setProgress] = useState(0);
  const [query, setQuery] = useState("");
  const dialog = useRef<HTMLDialogElement>(null);
  const searchButton = useRef<HTMLButtonElement>(null);
  const input = useRef<HTMLInputElement>(null);
  const location = locations[selected];
  const current = scenes[scene];
  const matches = locations.map((item, i) => ({ item, i })).filter(({ item }) => item.slice(0,3).join(" ").toLowerCase().includes(query.toLowerCase().trim()));
  const jump = (id: string) => document.getElementById(id)?.scrollIntoView({ behavior: paused ? "auto" : "smooth", block: "start" });
  const openSearch = () => { setQuery(""); if (!dialog.current?.open) dialog.current?.showModal(); input.current?.focus(); };
  const choose = (i: number, scroll = false) => { setSelected(i); if (dialog.current?.open) dialog.current.close(); if (scroll) jump("ew-districts"); };
  const chooseScene = (i: number, scroll = false) => { setScene(i); if (scroll) jump("ew-top"); };
  const switchTheme = () => setTheme(theme === "nebula" ? "aurora" : "nebula");
  const navigate = (event: MouseEvent<HTMLAnchorElement>, view: View) => { if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return; event.preventDefault(); setMenu(false); if (view === "world") jump("ew-top"); else go(view); };
  const localNavigate = (event: MouseEvent<HTMLAnchorElement>, id: string) => { event.preventDefault(); setMenu(false); jump(id); };
  useEffect(() => {
    window.scrollTo({ top: 0, behavior: "instant" });
    const measure = () => setProgress(Math.min(100, window.scrollY / Math.max(1, document.documentElement.scrollHeight - innerHeight) * 100));
    const key = (event: KeyboardEvent) => {
      if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === "k") { event.preventDefault(); openSearch(); }
      if (event.key === "Escape") setMenu(false);
    };
    const media = matchMedia("(prefers-reduced-motion: reduce)");
    const motionChanged = (event: MediaQueryListEvent) => { if (event.matches) setPaused(true); };
    window.addEventListener("scroll", measure, { passive: true });
    window.addEventListener("resize", measure);
    window.addEventListener("keydown", key);
    media.addEventListener("change", motionChanged);
    measure();
    return () => { window.removeEventListener("scroll", measure); window.removeEventListener("resize", measure); window.removeEventListener("keydown", key); media.removeEventListener("change", motionChanged); };
  }, []);
  const routeLink = (view: View, name: string, className?: string) => <a href={"#" + view} className={className} onClick={event => navigate(event, view)}>{name}</a>;
  return <div className={"electric-home electric-world" + (paused ? " e-paused" : "")}>
    <header className="e-header"><div className="e-wrap e-header-inner">
      <a className="e-brand" href="#home" onClick={event => navigate(event, "home")}><span className="e-mark">31.</span><span className="e-wordmark">brajesh.31<small>DEVELOPER UNIVERSE</small></span></a>
      <nav className="e-nav" aria-label="Primary navigation">{routeLink("home", "Home")}<a aria-current="page" href="#world" onClick={event => navigate(event,"world")}>World</a>{routeLink("journey","Journey")}{routeLink("projects","Projects")}<button aria-expanded={menu} aria-controls="ew-menu" onClick={() => setMenu(!menu)}>Explore ⌄</button></nav>
      <div className="e-tools"><button ref={searchButton} className="e-tool" aria-label="Search destinations" title="Search (Ctrl+K)" onClick={openSearch}>⌕</button><button className="e-tool" aria-label="Switch theme" onClick={switchTheme}>{theme === "aurora" ? "☀" : "◐"}</button><button className="e-tool" aria-label={paused ? "Resume motion" : "Pause motion"} aria-pressed={paused} onClick={() => setPaused(!paused)}>{paused ? "▶" : "Ⅱ"}</button><button className="e-tool e-mobile" aria-label="Toggle navigation" aria-expanded={menu} aria-controls="ew-menu" onClick={() => setMenu(!menu)}>☰</button><a className="e-tool e-github" href={profile} target="_blank" rel="noreferrer" aria-label="GitHub">GH</a><a className="e-button" href={portfolio + "/#contact"} target="_blank" rel="noreferrer">Connect ↗</a></div>
    </div><div className="e-progress" style={{ width: progress + "%" }} />{menu && <nav className="e-menu" id="ew-menu" aria-label="All website pages">{routes.map(([id,name]) => <a key={id} href={"#" + id} onClick={event => navigate(event,id)}>{name} ↗</a>)}<a href={portfolio} target="_blank" rel="noreferrer">Personal portfolio ↗</a></nav>}</header>
    <main>
      <section className="ew-hero" id="ew-top"><div className="e-wrap">
        <div className="e-meta e-mono"><span>{routeLink("home","Home")} / Universe / Developer World</span><span className="ew-accent">Environment 01</span></div>
        <div className="ew-hero-copy"><h1>A world<br />built on <em>code.</em></h1><p>From the engineering districts of my digital metropolis to the orbital research station. Explore the places where ideas become systems.</p></div>
        <div className="ew-stage" aria-label="World explorer">
          <div className="ew-stagebar"><span className="e-mono ew-accent"><i className="e-dot" /> World explorer</span><div className="ew-selector" role="group" aria-label="World environments">{scenes.map((s,i) => <button key={s.label} aria-pressed={scene === i} onClick={() => chooseScene(i)}>{s.label}</button>)}</div></div>
          <div className="ew-artboard"><SceneImage index={scene} paused={paused} /></div>
          <div className="ew-caption" aria-live="polite"><div><strong>{current.name}</strong><small>{current.desc}</small></div><span className="e-mono e-muted">{String(scene+1).padStart(2,"0")} / 03</span></div>
        </div>
        <div className="ew-chapters" role="group" aria-label="Environment chapters">{scenes.map((s,i) => <button key={s.name} aria-pressed={scene===i} onClick={() => chooseScene(i)}><small className="e-mono">{String(i+1).padStart(2,"0")} / {s.label}</small><strong>{s.name} ↗</strong><span>{s.chapter}</span></button>)}</div>
      </div></section>
      <section id="ew-districts" className="e-section"><div className="e-wrap">
        <div className="e-section-label e-mono"><span><b>01</b>The world directory</span><span>{locations.length} destinations</span></div>
        <div className="e-intro"><h2>Find your<br /><em>destination.</em></h2><p>Select a location on the schematic map or use the directory to discover the engineering themes behind it.</p></div>
        <div className="ew-maplayout">
          <div className="ew-map" aria-label="Conceptual engineering network map">
            <svg viewBox="0 0 600 440" preserveAspectRatio="none" aria-hidden="true">
              <defs><pattern id="ew-grid" width="25" height="25" patternUnits="userSpaceOnUse"><path d="M25 0H0V25" fill="none" stroke="#26344a" strokeWidth=".8"/></pattern></defs>
              <rect width="600" height="440" fill="#0e1420"/><rect width="600" height="440" fill="url(#ew-grid)"/>
              {positions.map(([x,y],i) => <g key={i} transform={"translate("+x*6+" "+y*4.4+")"}><path d="M-83-36L-25-53 78-39 83 32 16 53-83 37Z" fill="#142132" stroke="#354964"/><rect x="-66" y="-29" width="19" height="22" fill="#304666"/><rect x="51" y="11" width="15" height="24" fill="#304666"/><path d="M-77 44H64" stroke="#52678a" strokeOpacity=".4"/></g>)}
              <g fill="none" strokeLinejoin="round"><path d="M102 75H498V277H102V75M102 176H498M300 75V374" stroke="#283e67" strokeWidth="10"/><path d="M102 75H498V277H102V75M102 176H498M300 75V374" stroke="#8da8ff" strokeWidth="1.5" className="ew-flow"/><path d="M102 75L300 176 498 277M498 75L300 176 102 277M102 277L300 374 498 277" stroke="#6178a2" strokeDasharray="4 8"/></g>
            </svg>
            {locations.map(([name],i) => <button key={name} className="ew-marker" style={{ left:positions[i][0]+"%",top:positions[i][1]+"%" }} aria-label={name} aria-pressed={selected===i} onClick={() => choose(i)}><span className="ew-pin">{String(i+1).padStart(2,"0")}</span><span className="ew-pin-label">{shortNames[i]}</span></button>)}
            <span className="ew-map-note e-mono">Illustrative network · not geographic or live infrastructure</span>
          </div>
          <aside className="ew-detail" aria-live="polite"><div><div className="e-mono e-muted">Location {String(selected+1).padStart(2,"0")} / {locations.length}</div><div className="ew-symbol" aria-hidden="true">{symbols[selected]}</div><h3>{location[0]}</h3><p>{location[1]}.</p><div className="e-tags"><span>{location[2]}</span></div><p className="ew-tech">{technologies[selected]}</p></div><button className="e-button" onClick={() => go(location[3])}>Explore destination ↗</button></aside>
        </div>
        <div className="ew-directory" aria-label="Destination directory">{locations.map(([name,,tag],i) => <button key={name} aria-pressed={selected===i} onClick={() => choose(i,true)}><span className="e-mono e-muted">{String(i+1).padStart(2,"0")}</span><span><strong>{name}</strong><small>{tag}</small></span><span className="e-arrow">↗</span></button>)}</div>
      </div></section>
      <section className="e-section e-paper" id="ew-architecture"><div className="e-wrap"><div className="e-section-label e-mono"><span><b>02</b>Earth &amp; orbit</span><span>Connected environments</span></div><h2>Two worlds.<br /><em>One ecosystem.</em></h2><p>The city represents practical engineering. The station represents research, innovation and exploration beyond the familiar.</p>
        <div className="ew-world-pair">{[0,2].map(i => <article key={i}><div className="ew-story-art"><SceneImage index={i} paused={paused} lazy /></div><div className="ew-story-content"><div className="e-mono e-muted">{scenes[i].chapter}</div><h3>{scenes[i].name}</h3><div className="e-tags">{scenes[i].modules.map(m => <span key={m}>{m}</span>)}</div><button className="e-button e-outline" onClick={() => chooseScene(i,true)}>Explore {i===0?"the city":"the station"} ↗</button></div></article>)}</div>
      </div></section>
      <section className="e-section e-blue" id="ew-transit"><div className="e-wrap"><div className="e-section-label e-mono"><span><b>03</b>The world connection</span><span>Earth → orbit</span></div><h2>Create locally.<br />Explore beyond.</h2><p>A visual connection between the original metropolis and orbital engineering headquarters.</p><div className="ew-flight"><SceneImage index={1} paused={paused} lazy /></div><div className="ew-caption"><span className="e-mono">Metropolis ───── Orbital HQ</span><button className="e-button ew-white" onClick={() => chooseScene(2,true)}>Enter orbit ↗</button></div></div></section>
      <section className="e-section" id="ew-next"><div className="e-wrap"><div className="e-section-label e-mono"><span><b>04</b>Continue exploring</span><span>Universe index</span></div><h2>Beyond this <em>world.</em></h2><div className="ew-related">{([["journey","Developer Odyssey","Journey"],["projects","Project Harbor","Work"],["control","BrajeshOS","System"]] as [View,string,string][]).map(([id,title,tag],i) => <a key={id} href={"#"+id} onClick={event => navigate(event,id)}><span className="e-mono ew-accent">{String(i+1).padStart(2,"0")} / {tag}</span><strong>{title}</strong><span className="ew-accent">Explore ↗</span></a>)}</div></div></section>
    </main>
    <footer className="e-footer"><div className="e-wrap e-footer-inner"><div className="e-section-label e-mono"><span>Brajesh Kumar / Developer Universe</span><span>Always building.</span></div><h2>There is always<br /><span>more to explore.</span></h2><p className="e-muted">Software engineering, intelligent systems and the spaces between.</p><div className="e-footer-grid ew-footer-grid"><div><strong>Navigate</strong>{routeLink("home","Home")}{routeLink("world","Developer World")}<a href="#ew-districts" onClick={event => localNavigate(event,"ew-districts")}>World directory</a></div><div><strong>Explore</strong>{routeLink("analytics","Developer Intelligence")}{routeLink("contributions","Contributions")}{routeLink("museum","Achievement Museum")}{routeLink("knowledge","Journal")}</div><div><strong>Connect</strong><a href={portfolio} target="_blank" rel="noreferrer">Portfolio ↗</a><a href={profile} target="_blank" rel="noreferrer">GitHub ↗</a><a href="https://medium.com/@brajesh31" target="_blank" rel="noreferrer">Medium ↗</a></div></div><div className="e-signature" aria-hidden="true">brajesh<b>.</b>31</div><div className="e-footer-bottom"><span>© Brajesh Kumar</span><span>Electric Signature / Developer World</span><a href="#ew-top" onClick={event => localNavigate(event,"ew-top")}>Back to top ↑</a></div></div></footer>
    {progress>3 && <button className="e-backtop" aria-label="Back to top" onClick={() => jump("ew-top")}>↑</button>}
    <dialog className="e-dialog" aria-label="Search world destinations" ref={dialog} onClose={() => searchButton.current?.focus()} onClick={event => {if(event.target===dialog.current)dialog.current.close();}}><div className="e-dialog-head"><span aria-hidden="true">⌕</span><input ref={input} aria-label="Find a destination" placeholder="Find a destination…" value={query} onChange={event => setQuery(event.target.value)} onKeyDown={event => {if(event.key==="Enter"&&matches.length)choose(matches[0].i,true);}}/><button className="e-tool" aria-label="Close search" onClick={() => dialog.current?.close()}>×</button></div><div className="e-search-results ew-search-results">{matches.length ? matches.map(({item,i}) => <button key={item[0]} onClick={() => choose(i,true)}>{item[0]} ↗</button>) : <p className="e-muted">No matching destinations.</p>}</div></dialog>
  </div>;
}

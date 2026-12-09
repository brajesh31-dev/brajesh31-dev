// Canonical route and section catalog. Main navigation contains only real pages.
export const mainPages = [
  { id: "home", label: "Home", title: "Homepage" },
  { id: "world", label: "Developer World", title: "Developer World" },
  { id: "journey", label: "Journey", title: "Developer Journey" },
  { id: "projects", label: "Projects", title: "Flagship Projects" },
  { id: "analytics", label: "Intelligence", title: "Developer Intelligence" },
  { id: "control", label: "BrajeshOS", title: "BrajeshOS Control Center" },
  { id: "rpg", label: "RPG Zone", title: "Developer RPG Zone" },
  { id: "museum", label: "Achievements", title: "Achievement Museum" },
  { id: "contributions", label: "Contributions", title: "Contribution Universe" },
  { id: "knowledge", label: "Journal", title: "Knowledge & Engineering Journal" },
] as const;
export const supplementaryPages = [{id:"about",label:"About Me",title:"About Me"},{id:"expertise",label:"Technical Expertise",title:"Technical Expertise"},{id:"engineering-practice",label:"Engineering in Practice",title:"Engineering in Practice"},{id:"open-source",label:"Open-Source Ecosystem",title:"Open-Source Ecosystem"},{id:"research-observatory",label:"AI Research Observatory",title:"AI Research Observatory"},{id:"repository-universe",label:"Repository Universe",title:"Repository Universe"},{id:"hackathon-hall-of-fame",label:"Hackathon Hall of Fame",title:"Hackathon Hall of Fame"},{id:"publication-library",label:"Research Publication Library",title:"Research Publication Library"},{id:"developer-arcade",label:"Developer Arcade",title:"Developer Arcade"},{id:"developer-lounge",label:"Developer Lounge",title:"Developer Lounge"},{id:"contact-collaboration",label:"Contact & Collaboration",title:"Contact & Collaboration"},{id:"currently-exploring",label:"Currently Exploring",title:"Currently Exploring"},{id:"website-changelog",label:"Website Changelog",title:"Website Changelog"},{id:"accessibility",label:"Accessibility",title:"Accessibility"},{id:"license-attribution",label:"License & Attribution",title:"License & Attribution"}] as const;
export const openSourceSections = [["os-top","Open-source exhibition"],["os-packages","Package registry and downloads"],["os-repos","Public repository exhibition"],["os-releases","Software release timeline"],["os-contributions","External open-source contributions"],["os-docs","Open engineering standards"],["os-collaborate","Contributor gateway"],["os-transparency","Open-source data and transparency"],["os-next","Continue exploring open source"]] as const;
export const expertiseSections = [["te-top","Technology atlas"],["te-catalog","Technology exhibition"],["te-evidence","Technology in practice"],["te-stack","Connected engineering stack"],["te-atlas","AI Atlas"],["te-directory","Technology domain index"],["te-transparency","Technology transparency"],["te-next","Continue exploring expertise"]] as const;
export type View = typeof mainPages[number]["id"] | typeof supplementaryPages[number]["id"] | "not-found";
export type Theme = "nebula" | "aurora";
export const homeSections: [string, string, string][] = [
  ["home", "Home", "Brajesh Kumar personal portrait"], ["social", "Social presence", "Portfolio GitHub LinkedIn YouTube X Medium AI Atlas Instagram WakaTime"],
  ["impact", "Engineering impact", "Repositories contributions packages awards metrics"], ["about", "About me", "Engineering philosophy"],
  ["engineering", "Engineering in practice", "Design ship secure innovate decisions architecture workflow"],
  ["projects", "Flagship projects", "Engineering exhibition project atlas"], ["open-source", "Open-source ecosystem", "npm UI libraries packages releases documentation"],
  ["universe", "My project universe", "Repository galaxy solar system mixtape constellation metro map launch"],
  ["skills", "Technical expertise", "Programming languages frameworks frontend backend AI cloud security DevOps"],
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
export const worldSections = [
  ["ew-top", "World explorer"], ["ew-districts", "World directory"],
  ["ew-architecture", "Earth and orbit"], ["ew-transit", "World connection"],
  ["ew-next", "Continue exploring"],
] as const;
export const journeySections = [
  ["ej-top","The Engineering Expedition"],
  ["ej-worlds","Seven Worlds of Engineering"],
  ["ej-timeline","Engineering Journey Chapters"],
  ["ej-mountain","Coding Mountain"],
  ["ej-evolution","Engineering Evolution"],
  ["ej-evidence","From Journey to Practice"],
  ["ej-future","The Road Ahead"],
  ["ej-next","Continue Exploring"],
] as const;
export const projectSections = [
  ["ep-top", "Project exhibition"], ["ep-catalog", "Project catalog"],
  ["ep-spotlight", "Architecture spotlight"], ["ep-directory", "Project directory"],
  ["ep-open-source", "Open-source engineering"], ["ep-next", "Continue exploring projects"],
] as const;
export const controlSections = [
  ["bos-top","BrajeshOS overview"], ["bos-workspace","Developer terminal and workspace"],
  ["bos-architecture","Engineering command center"], ["bos-public","Public engineering signals"],
  ["bos-commands","Command reference"], ["bos-files","Engineering file system"],
  ["bos-system","System information"], ["bos-play","Developer playground"],
  ["bos-nextpage","Workspace applications"],
] as const;

export const intelligenceSections = [
  ["ei-top","Developer Intelligence overview"], ["ei-languages","Programming language analytics"],
  ["ei-repos","Repository intelligence"], ["ei-visuals","Language visual laboratory"],
  ["ei-activity","GitHub activity observatory"], ["ei-coding","Coding activity and productivity"],
  ["ei-health","Engineering health and operations"], ["ei-packages","Package and release intelligence"],
  ["ei-impact","Developer impact"], ["ei-sources","Data and transparency"], ["ei-next","Continue exploring intelligence"],
] as const;
export const rpgSections = [
  ["rg-top","RPG character workshop"], ["rg-skills","Engineering skill tree"], ["rg-inventory","Equipped inventory"],
  ["rg-quests","Engineering quest board"], ["rg-artwork","Original RPG workshop"], ["rg-achievements","Achievement collection"],
  ["rg-arcade","Developer arcade"], ["rg-sanctuary","Developer sanctuary"], ["rg-next","Next RPG destinations"],
] as const;
export const museumSections = [
  ["am-top","Achievement Museum entrance"], ["am-hall","Hackathon Hall of Fame"],
  ["am-archive","Original badge archive"], ["am-cloud","Cloud and certification gallery"],
  ["am-community","GSSoC and open-source recognition"], ["am-holopin","Holopin and AI Atlas"],
  ["am-experiences","Participation experiences"], ["am-impact","Engineering milestones"],
  ["am-sources","Museum archive and transparency"], ["am-explore","Continue exploring achievements"],
] as const;
export const contributionSections = [
  ["cu-top","Contribution observatory"],["cu-calendar","Activity calendar"],["cu-pulse","Contribution pulse"],
  ["cu-landscapes","Contribution landscapes"],["cu-nature","Living contribution worlds"],["cu-arcade","Contribution arcade"],
  ["cu-directory","Visual exhibition index"],["cu-data","Contribution data and transparency"],["cu-next","Continue exploring contributions"],
] as const;
export const contributionExhibits = [
  ["map","3D Contribution Map"],["city","Contribution City"],["skyline","Contribution Skyline"],["mosaic","Contribution Mosaic"],
  ["garden","Contribution Garden"],["fireflies","Contribution Fireflies"],["river","Contribution River"],["lighthouse","Contribution Lighthouse"],["koi","Contribution Koi Pond"],
  ["snake","Contribution Snake"],["pacman","Contribution Pacman"],["space-shooter","Contribution Space Shooter"],["breakout","GitHub Breakout"],["minesweeper","Contribution Minesweeper"],
] as const;
export const knowledgeSections = [
 ["kj-top","Knowledge Library entrance"], ["kj-journal","Engineering Journal"],
 ["kj-research","AI Research Observatory"], ["kj-modules","Research module directory"],
 ["kj-publications","Research publication library"], ["kj-frontier","Proposed research directions"],
 ["kj-index","Engineering knowledge index"], ["kj-sources","Research transparency"],
 ["kj-collaboration","Engineering collaboration"], ["kj-next","Continue exploring knowledge"],
] as const;
export const aboutSections = [
  ["ab-top","About Me introduction"],["ab-story","Personal biography"],["ab-focus","Professional focus"],
  ["ab-mindset","Engineering mindset"],["ab-education","Education and learning"],["ab-beliefs","Engineering philosophy"],
  ["ab-journey","Beyond the biography"],["ab-presence","Digital presence"],["ab-next","Explore my work"],["ab-connect","Personal collaboration"],
] as const;
export const engineeringSections = [
  ["epr-top","Engineering Studio entrance"],["epr-design","How I Design"],["epr-delivery","How I Ship"],
  ["epr-security","How I Secure"],["epr-innovation","How I Innovate"],["epr-decisions","How I Make Decisions"],
  ["epr-evidence","Public engineering evidence"],["epr-documentation","Engineering documentation"],
  ["epr-projects","Applied engineering"],["epr-next","Continue exploring engineering"],
] as const;
export const researchSections = [
 ["ar-top","Intelligence Laboratory"],["ar-architectures","Architecture observatory"],["ar-modules","Research module directory"],
 ["ar-specifications","Model specification laboratory"],["ar-methods","Research methods"],["ar-frontier","Research frontier"],
 ["ar-projects","Applied AI engineering"],["ar-sources","Research transparency"],["ar-next","Connected knowledge"],
] as const;
export const repositorySections = [["ru-top","Repository cosmos"],["ru-observatory","Repository observatory"],["ru-directory","Universe navigation"],["ru-languages","Language solar system"],["ru-launch","Project launch sequence"],["ru-mixtape","Developer mixtape"],["ru-connections","Connected repositories"],["ru-inventory","Repository directory"],["ru-data","Universe data and transparency"],["ru-next","Continue exploring repository universe"]] as const;
export const hackathonSections = [
 ["hf-top","Innovation Arena"],["hf-awards","Award exhibition"],["hf-trophy","Original trophy museum"],
 ["hf-breakdown","Competition results"],["hf-events","Complete hackathon event archive"],["hf-experiences","Participation experiences"],
 ["hf-method","Hackathon workbench"],["hf-sources","Event records and transparency"],["hf-next-section","Continue exploring hackathons"],
] as const;
export const publicationSections = [["pl-top","Publication Library entrance"],["pl-catalog","Research collection"],["pl-disciplines","Research disciplines"],["pl-timeline","Research chronology"],["pl-reading","Reading desk"],["pl-archive","Original research archive"],["pl-transparency","Publication transparency"],["pl-next","Continue exploring publications"],["pl-collaboration","Research collaboration"]] as const;
export const arcadeSections = [["da-top","Developer Arcade entrance"],["da-console","Playable game console"],["da-catalog","Game collection"],["da-exhibits","Contribution arcade gallery"],["da-scores","Local player statistics"],["da-tetris","Classic Tetris arcade"],["da-engineering","Game engineering"],["da-accessibility","Arcade controls and accessibility"],["da-next","Continue exploring arcade"]] as const;
export const loungeSections = [["dl-top","Developer Lounge entrance"],["dl-studio","Midnight Coding Studio and Developer Sanctuary"],["dl-focus","Focus workspace and break timer"],["dl-notes","Original developer notes and quote gallery"],["dl-explore","Life Between Commits and creative resources"],["dl-mindset","Developer mindset"],["dl-next","Continue exploring the universe"],["dl-footer","Lounge footer"]] as const;
export const contactSections = [["ct-top","Contact gateway"],["ct-opportunities","Collaboration opportunities"],["ct-form","Communication terminal and message preparation"],["ct-direct","Direct connections and IST clock"],["ct-workflow","Collaboration workflow"],["ct-social","Digital presence"],["ct-guide","Connection guide"],["ct-next","Connected experiences"],["ct-connect","Start a conversation"],["ct-footer","Contact footer"]] as const;
export const exploringSections = [["ce-top","Exploration log"],["ce-radar","Exploration radar"],["ce-focus","Current interests"],["ce-frontiers","Research frontier"],["ce-recent","Recent engineering activity"],["ce-method","Exploration method"],["ce-resources","Connected learning"],["ce-data","Exploration transparency"],["ce-next","Continue exploring"],["ce-collaborate","Collaborative exploration"]] as const;
export const changelogSections = [["cl-top","Website changelog"],["cl-latest","Latest recorded checkpoint"],["cl-milestones","Development milestones"],["cl-history","Engineering change archive"],["cl-directory","Website page directory"],["cl-verification","Engineering verification"],["cl-sources","Canonical records"],["cl-feedback","Feedback gateway"]] as const;
export const accessibilitySections = [["ac-top","Accessibility"],["ac-principles","Inclusive design principles"],["ac-preferences","Reading preference laboratory"],["ac-keyboard","Keyboard practice and shortcuts"],["ac-contrast","Contrast calculator"],["ac-support","Accessibility feature inventory"],["ac-status","Accessibility statement"],["ac-feedback","Report an accessibility barrier"]] as const;
export const licenseSections = [["lc-top","License & Attribution"],["lc-license","Repository MIT license"],["lc-scope","License boundaries"],["lc-advisor","Reuse guidance"],["lc-ledger","Attribution ledger"],["lc-attribution","Attribution generator"],["lc-checklist","Redistribution checklist"],["lc-sources","Canonical license records"],["lc-feedback","Attribution feedback"]] as const;
export function resolveHash(hash: string): { view: View; anchor?: string } {
  const id = hash.replace(/^#/, "");
  if (!id) return { view: "home" };
  if (id === "not-found" || id === "404") return { view: "not-found" };
  if (["nf-top","nf-recovery","nf-search-area","nf-directory-area","nf-diagnostics","nf-support"].includes(id)) return { view: "not-found", anchor: id };
  if (supplementaryPages.some(page => page.id === id)) return { view: id as View };
  if (licenseSections.some(section => section[0] === id)) return { view: "license-attribution", anchor: id };
  if (accessibilitySections.some(section => section[0] === id)) return { view: "accessibility", anchor: id };
  if (changelogSections.some(section => section[0] === id) || /^cl-change-[a-z0-9-]+$/.test(id)) return { view: "website-changelog", anchor: id };
  if (loungeSections.some(section => section[0] === id)) return { view: "developer-lounge", anchor: id };
  if (contactSections.some(section => section[0] === id)) return { view: "contact-collaboration", anchor: id };
  if (aboutSections.some(section => section[0] === id) || /^ab-principle-[0-3]$/.test(id)) return { view: "about", anchor: id };
  if (expertiseSections.some(section => section[0] === id) || /^te-domain-(programming|frontend|backend|data|ai|cloud|tools|emerging)$/.test(id) || /^te-tech-\d{1,3}$/.test(id)) return { view: "expertise", anchor: id };
  if (openSourceSections.some(section => section[0] === id) || /^os-repo-[a-z0-9_.-]+$/.test(id) || /^os-(package|release)-\d+$/.test(id)) return { view: "open-source", anchor: id };
  if (repositorySections.some(section => section[0] === id) || /^ru-scene-(galaxy|solar|mixtape|constellation|launch|metro|map)$/.test(id) || /^ru-repo-\d+$/.test(id)) return { view: "repository-universe", anchor: id };
  if (publicationSections.some(section => section[0] === id) || /^pl-volume-[0-4]$/.test(id)) return { view: "publication-library", anchor: id };
  if (arcadeSections.some(section => section[0] === id) || /^da-game-(snake|breakout|mines)$/.test(id) || /^da-exhibit-(snake|pacman|space-shooter|breakout|minesweeper)$/.test(id)) return { view: "developer-arcade", anchor: id };
  if (exploringSections.some(section => section[0] === id) || /^ce-interest-(agents|efficiency|engineering|creative)$/.test(id) || /^ce-(frontier|repo)-\d+$/.test(id)) return { view: "currently-exploring", anchor: id };
  if (mainPages.some(page => page.id === id)) return { view: id as View };
  if (homeSections.some(section => "e-" + section[0] === id)) return { view: "home", anchor: id };
  if (worldSections.some(section => section[0] === id)) return { view: "world", anchor: id };
  if (journeySections.some(section => section[0] === id) || /^ej-chapter-[0-9]$/.test(id)) return { view: "journey", anchor: id };
  if (projectSections.some(section => section[0] === id)) return { view: "projects", anchor: id };
  if (controlSections.some(section => section[0] === id)) return { view: "control", anchor: id };
  if (intelligenceSections.some(section => section[0] === id)) return { view: "analytics", anchor: id };
  if (rpgSections.some(section => section[0] === id)) return { view: "rpg", anchor: id };
  if (museumSections.some(section => section[0] === id) || /^am-(badge|event)-[0-9]+$/.test(id)) return { view: "museum", anchor: id };
  if (contributionSections.some(section => section[0] === id) || contributionExhibits.some(exhibit => "cu-exhibit-"+exhibit[0] === id)) return { view: "contributions", anchor: id };
  if (knowledgeSections.some(section => section[0] === id) || /^kj-module-[0-6]$/.test(id) || /^kj-volume-[0-4]$/.test(id)) return { view: "knowledge", anchor: id };
  if (engineeringSections.some(section => section[0] === id)) return { view: "engineering-practice", anchor: id };
  if (researchSections.some(section => section[0] === id) || /^ar-module-[0-6]$/.test(id)) return { view: "research-observatory", anchor: id };
  if (hackathonSections.some(section => section[0] === id) || /^hf-event-\d+$/.test(id)) return { view: "hackathon-hall-of-fame", anchor: id };
  return { view: "not-found" };
}

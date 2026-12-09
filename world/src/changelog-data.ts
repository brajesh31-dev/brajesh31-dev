import repositoryLog from "../../CHANGELOG.md?raw";
import profileLog from "../../profile-system/CHANGELOG.md?raw";
import roadmapLog from "../../ROADMAP.md?raw";
import projects from "../../profile-system/data/public/flagship-projects.json";
export const repository="https://github.com/brajesh31-dev/brajesh31-dev";
export const roadmap=repository+"/blob/main/ROADMAP.md";
export const profile=repository+"/blob/main/profile-system/CHANGELOG.md";
export const changelog=repository+"/blob/main/CHANGELOG.md";
export const categories=["All","Features","Design","Fixes","Infrastructure","Documentation"] as const;
export type Category=typeof categories[number];
export type Change={id:string;title:string;phase:string;date?:string;category:Exclude<Category,"All">;scope:"website"|"profile";description:string;details:string[];source:string;workflow?:string;verification?:string};
const commit=(sha:string)=>repository+"/commit/"+sha;
const run=(id:string)=>repository+"/actions/runs/"+id;
export const checkpoint:Change={id:"speech-32",title:"Speech Emotion Detection laboratory",phase:"Page 32",date:"2026-12-09",category:"Features",scope:"website",description:"Audio waveform, sample scores, illustrative 40-coefficient MFCC map and preprocessing controls.",details:["Dedicated case-study source, styling and interaction modules.","Synthetic audio and shape simulators; no microphone or trained model invocation.","Preserved canonical project metadata.","Initial publishing run failed at artifact retrieval; subsequent shared Pages deployment completed successfully after the Page 31 integration."],source:commit("991fd03450f37893a7ca4979330c512e8347f13e"),workflow:run("48357749972"),verification:"Subsequent deployment passed; browser acceptance not established."};
const selected:Change[]=[
 checkpoint,
 {id:"ids-31",title:"Self-Healing Intrusion Detection System",phase:"Page 31",date:"2026-12-09",category:"Features",scope:"website",description:"Dedicated canonical IDS case study integration.",details:["Latest inspected shared flagship generator integration.","Pages deployment succeeded; corresponding audit run cancelled."],source:commit("e1b413e2f1ae76363ba0a1c1f73ebd794cf609d5"),workflow:run("48357749972")},
 {id:"ar-30",title:"AR Core Studio",phase:"Page 30",date:"2026-12-09",category:"Features",scope:"website",description:"AR viewer simulation, lens group manager and media pipeline.",details:["Six conceptual lens effects.","Simulated camera, capture and upload controls."],source:commit("cea8aca289327df7d93130e124db00531960cefe"),workflow:run("48316683730")},
 {id:"arexa-28",title:"Arexa Website",phase:"Page 28",category:"Design",scope:"website",description:"Responsive frontend experience laboratory and media carousel.",details:["Desktop, tablet and mobile conceptual previews.","Route transitions and technical SEO section."],source:commit("03b68dd74a3aa18479414998a71dd4d06704658a"),workflow:run("48313897041")},
 {id:"observability-26",title:"Multi-Agent Observability",phase:"Page 26",category:"Features",scope:"website",description:"Synthetic traces, telemetry events and component inspector.",details:["Successful, failed and guardrail scenarios.","Trace waterfall and JSON record inspector."],source:commit("0f0a1f4ca6ec405d218519170177247c6cd79abf"),workflow:run("48311519779")},
 {id:"search-fix",title:"Search-index TypeScript correction",phase:"Case study integration",category:"Fixes",scope:"website",description:"Corrected the earlier shared search-index typing issue.",details:["Explicit search-entry label type.","Subsequent Page 26 deployment passed."],source:run("48311519779")}
];
function plain(s:string){return s.replace(/\[([^\]]+)\]\([^)]*\)/g,"$1").replace(/[`*]/g,"").trim()}
function parse(raw:string,scope:Change["scope"],source:string,prefix:string,headingLevel:number):Change[]{
 const headings=new RegExp("^"+"#".repeat(headingLevel)+" (.+)$","gm");
 const matches=[...raw.matchAll(headings)];
 return matches.flatMap((m,i)=>{
  const title=plain(m[1]),body=raw.slice((m.index??0)+m[0].length,matches[i+1]?.index??raw.length);
  if(prefix==="road"&&!/^W\d/.test(title))return [];
  const details=body.split(/\r?\n/).filter(l=>/^\s*- /.test(l)).map(l=>plain(l.replace(/^\s*- /,"")));
  if(!details.length)return [];
  const date=title.match(/\d{4}-\d{2}-\d{2}/)?.[0];
  const category:Change["category"]=prefix==="root"?"Documentation":/fix|correction/i.test(title)?"Fixes":/architecture|automation|navigation|structure/i.test(title)?"Infrastructure":/Electric|visual/i.test(title)?"Design":"Features";
  return [{id:prefix+"-"+i,title,phase:prefix==="road"?"Website milestone":prefix==="root"?"Repository documentation":"Profile enhancement",date,category,scope,description:details[0],details,source}];
 });
}
export const records:Change[]=[...selected,...parse(roadmapLog,"website",roadmap,"road",3).reverse(),...parse(profileLog,"profile",profile,"profile",2).sort((a,b)=>(b.date||"").localeCompare(a.date||"")),...parse(repositoryLog,"profile",changelog,"root",2)];
export const milestones=[
 ["Profile foundations","Centralized configuration, local assets, themed artwork and repository documentation.",profile],
 ["Automation & organization","Controlled publishing, workflow evidence and canonical output ownership.",roadmap],
 ["Electric homepage","Approved 23-section homepage, original portrait, searchable navigation and appearance controls.",roadmap],
 ["Main environments","Ten primary environments and consistent Electric navigation.",roadmap],
 ["Flagship case studies","Dedicated project URLs and project-specific interactive laboratories.",repository+"/tree/main/world/project-case-studies"],
 ["Supporting information","Website information, transparency and visitor navigation.",roadmap]
] as const;
type Page={number:number;name:string;route?:string;recorded:boolean};
const routes:Record<number,[string,string]>={1:["Homepage","home"],2:["Developer World","world"],3:["Developer Journey","journey"],4:["Flagship Projects","projects"],5:["Developer Intelligence","analytics"],6:["BrajeshOS Control Center","control"],7:["Developer RPG Zone","rpg"],8:["Achievement Museum","museum"],9:["Contribution Universe","contributions"],10:["Knowledge & Engineering Journal","knowledge"],11:["About Me","about"],12:["Engineering in Practice","engineering-practice"],13:["Technical Expertise","expertise"],14:["Open-Source Ecosystem","open-source"],15:["Repository Universe","repository-universe"],16:["AI Research Observatory","research-observatory"],17:["Research Publication Library","publication-library"],18:["Hackathon Hall of Fame","hackathon-hall-of-fame"],19:["Developer Arcade","developer-arcade"],20:["Developer Lounge","developer-lounge"],21:["Currently Exploring","currently-exploring"],22:["Contact & Collaboration","contact-collaboration"],34:["Website Changelog","website-changelog"],36:["Accessibility","accessibility"],38:["License & Attribution","license-attribution"]};
const staticRoutes:Record<number,[string,string]>={33:["Sitemap","sitemap/"],35:["Data & Transparency","data-transparency/"],37:["Privacy Policy","privacy-policy/"],39:["Website Status","website-status/"],40:["Custom 404","404.html"]};
export const directory:Page[]=Array.from({length:40},(_,i)=>{
 const n=i+1,p=projects.projects.find(p=>22+p.order===n),route=routes[n],file=staticRoutes[n];
 if(file)return {number:n,name:file[0],route:import.meta.env.BASE_URL+file[1],recorded:true};
 if(p)return {number:n,name:p.name,route:import.meta.env.BASE_URL+"flagship-projects/"+p.id+"/",recorded:true};
 if(route)return {number:n,name:route[0],route:"#"+route[1],recorded:true};
 return {number:n,name:"Unconfirmed page",recorded:false};
});

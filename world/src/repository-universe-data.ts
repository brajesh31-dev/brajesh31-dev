import inventory from "../../profile-system/data/public/project-universe.json";
import limits from "../../profile-system/config/layout/project-universe/limits.json";
import palette from "../../profile-system/config/layout/project-universe/linguist-colors.json";
export {inventory,limits};
export const profile="https://github.com/brajesh31-dev";
export const repository=profile+"/brajesh31-dev";
export const repositories=inventory.repositories.filter(r=>r.visibility==="public"&&!r.archived&&!r.disabled&&!r.fork).sort((a,b)=>b.createdAt.localeCompare(a.createdAt)||b.name.localeCompare(a.name));
export const latest=repositories.slice(0,10);
export const launches=repositories.slice(0,limits.launch).reverse();
export const colors=palette.colors as Record<string,string>;
export const color=(name:string)=>colors[name.toLowerCase()]??"#90a6ff";
const totals=new Map<string,number>();
for(const r of repositories)for(const [name,n] of Object.entries(r.languages??{}))if(typeof n==="number"&&n>0)totals.set(name,(totals.get(name)??0)+n);
export const languages=[...totals.entries()].sort((a,b)=>b[1]-a[1]||a[0].localeCompare(b[0]));
export const totalBytes=languages.reduce((s,[,n])=>s+n,0);
const mapCount=limits.map==="all"?repositories.length:Math.min(repositories.length,Number(limits.map));
export const scenes=[
["galaxy","Galaxy","Developer Repo Galaxy","Repository stars and animated language arms. Latest "+limits.galaxy+" repositories.","project-universe/galaxy/{theme}/visual.svg","✳"],
["solar","Solar System","Developer Solar System","Language planets, "+limits.moons+" recent moons and "+limits.comets+" latest-push comets.","project-universe/solar/{theme}/visual.svg","◎"],
["mixtape","Mixtape","Developer Mixtape","Latest ten created repositories in a visual record collection.","about/developer-mixtape/{theme}/mixtape.svg","◉"],
["constellation","Constellation","Project Constellation","Newest repository at the center of a "+limits.constellation+"-project constellation.","project-universe/constellation/{theme}/visual.svg","◇"],
["launch","Launch Timeline","Project Launch Sequence","Latest "+limits.launch+" selected repositories in creation order.","project-universe/launch/{theme}/visual.svg","↗"],
["metro","Metro Map","Commit Metro","Moving trains, shared interchange and "+limits.metro+" repository stations.","project-universe/metro/{theme}/visual.svg","⇄"],
["map","Project Map","Project Map",mapCount.toLocaleString("en-US")+" public repository nodes "+(mapCount>10?"grouped by language.":"linked by shared languages and topics."),"project-universe/map/{theme}/visual.svg","⌘"]
] as const;
export const repoAnchor=(id:number)=>"ru-repo-"+id;

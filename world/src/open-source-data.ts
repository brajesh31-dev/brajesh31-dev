import header from "../../profile-system/data/analytics/status/header-snapshot.json";
import engineering from "../../profile-system/data/analytics/status/engineering-snapshot.json";
import inventory from "../../profile-system/data/public/project-universe.json";
import insights from "../../profile-system/data/public/github-insights.json";
export const profile="https://github.com/brajesh31-dev";
export const repository=profile+"/brajesh31-dev";
export const docs=repository+"/blob/main/profile-system/documentation/engineering/";
export const sources=header.sources;
export const repositories=inventory.repositories.filter(r=>r.visibility==="public"&&!r.archived&&!r.disabled&&!r.fork);
export const releases=engineering.releases.data??[];
export const releaseSource=engineering.releases;
export const packages=sources.registry.data?.packages??[];
export const downloads=sources.downloads.data;
export const external=insights.supplemental.external;
export const inventoryAt=inventory.lastSuccessfulRefresh||inventory.generatedAt;
export const inventoryCached=inventory.cached;
export const documentation=[
["README & source","Original project documentation and public source code.",repository],
["Published package evidence","Registry-verified npm package inventory.",docs+"published-packages.md"],
["Release documentation","Verified published releases and release scope.",docs+"public-releases.md"],
["Engineering documentation","Original architecture and engineering practice records.",repository+"/tree/main/profile-system/documentation/engineering"],
["Issues & discussions","Report issues through the public repository.",repository+"/issues"],
["Repository licenses","Inspect the applicable license within each project.",profile+"?tab=repositories"]
] as const;
export const packageUrl=(name:string)=>"https://www.npmjs.com/package/"+encodeURIComponent(name);
export const repoAnchor=(name:string)=>"os-repo-"+name.toLowerCase();
export const releaseAnchor=(i:number)=>"os-release-"+i;
export const packageAnchor=(i:number)=>"os-package-"+i;

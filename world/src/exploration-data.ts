import {researchFrontiers} from "./knowledge-data";
import {repositories,inventory} from "./repository-universe-data";
export const interests=[
 ["agents","Intelligent Agents","Agent systems","Explore intelligent agents and how software can coordinate reasoning, tools and actions.","#research-observatory","✳",110,110],
 ["efficiency","Efficient AI Systems","AI efficiency","Explore efficient language model architectures, inference and resource-conscious AI engineering.","#research-observatory","◎",265,110],
 ["engineering","Software Engineering","Engineering","Explore dependable software systems, practical architectures and developer tools.","#engineering-practice","⌘",98,250],
 ["creative","Creative Developer Experiences","Creative technology","Explore interactive interfaces, motion and expressive software experiences.","#developer-arcade","◇",250,250]
] as const;
const questions:Record<string,string>={
 "Retrieval-Augmented Generation":"How can retrieval quality and answer grounding be evaluated together?",
 "Mixture of Experts":"How does expert routing affect resource use and model performance?",
 "Vision Transformers":"How do patch representations influence visual understanding?",
 "Diffusion Models":"What trade-offs appear between sampling steps and output quality?",
 "PagedAttention & KV cache":"How can cache management improve memory use during inference?"
};
export const frontiers=researchFrontiers.map(([title,description],index)=>({title,description,index,question:questions[title]??"What evidence would help evaluate this direction?"}));
export const recentRepositories=[...repositories].filter(r=>r.pushedAt).sort((a,b)=>(b.pushedAt||"").localeCompare(a.pushedAt||"")||a.name.localeCompare(b.name)).slice(0,6);
export const snapshot=inventory.lastSuccessfulRefresh||inventory.generatedAt;
export const cached=inventory.cached;
export const resources=[
 ["AI Research Observatory","Original technical research architectures and supplied specifications.","#research-observatory"],
 ["Technical Expertise","The complete engineering technology atlas.","#expertise"],
 ["Engineering in Practice","Practical software development and engineering decisions.","#engineering-practice"],
 ["Research Publication Library","The original academic reference collection.","#publication-library"],
 ["Engineering Journal","Technical writing, research notes and engineering knowledge.","#knowledge"],
 ["AI Atlas","Public AI learning profile.","https://getaiatlas.com/u/brajesh31-dev"]
] as const;

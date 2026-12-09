/* Shared recovery controls for the static error page and React hash fallback. */
export function wireNotFound(page, requested){
 const controller=new AbortController(),signal=controller.signal;
 const $=id=>page.querySelector("#"+id),put=(id,value)=>{$(id).textContent=String(value)};
 const on=(node,event,handler)=>node?.addEventListener(event,handler,{signal});
 const safe=(value)=>String(value||"").split("?")[0].slice(0,180);
 const actual=safe(requested);
 put("nf-requested",actual||"Page not found");
 const records=Array.from($("nf-results").querySelectorAll("a[data-nf-route]"));
 const normalize=s=>s.toLowerCase().replace(/[^a-z0-9]/g,"");
 const leaf=s=>{const t=safe(s);return (t.includes("#")?t.split("#").pop():t.split("/").filter(Boolean).pop()||"")||""};
 const distance=(a,b)=>{let prev=Array.from({length:b.length+1},(_,i)=>i);for(let i=1;i<=a.length;i++){const next=[i];for(let j=1;j<=b.length;j++)next[j]=Math.min(next[j-1]+1,prev[j]+1,prev[j-1]+(a[i-1]===b[j-1]?0:1));prev=next}return prev[b.length]};
 const similarity=(a,b)=>b?distance(a,b)/Math.max(a.length,b.length):1;
 const root=page.dataset.nfRoot, sitemap=root+"sitemap/";
 let category="All",limit=6;
 function render(){
  const q=$("nf-query").value.trim().toLowerCase();let count=0;
  for(const a of records){const match=(category==="All"||a.dataset.nfCategory===category)&&[a.textContent,a.dataset.nfKeywords,a.dataset.nfRoute].join(" ").toLowerCase().includes(q);if(match)count++;a.hidden=!match||count>limit}
  put("nf-count","Showing "+Math.min(count,limit)+" of "+count+" destinations"+(count===0?". Try a different keyword.":""));
  $("nf-more").hidden=limit>=count;
 }
 function setCategory(value){category=value;limit=6;page.querySelectorAll("[data-nf-filter]").forEach(b=>b.setAttribute("aria-pressed",String(b.dataset.nfFilter===value)));render()}
 page.querySelectorAll(".nf-interactive").forEach(n=>n.hidden=false);
 page.querySelectorAll("[data-nf-filter]").forEach(b=>on(b,"click",()=>setCategory(b.dataset.nfFilter)));
 on($("nf-query"),"input",()=>{limit=6;render()});on($("nf-more"),"click",()=>{limit+=6;render()});
 on($("nf-clear"),"click",()=>{$("nf-query").value="";setCategory("All");$("nf-query").focus()});
 on($("nf-project-find"),"click",()=>{$("nf-query").value="";setCategory("Projects");$("nf-search-area").scrollIntoView({block:"start",behavior:"auto"});$("nf-query").focus({preventScroll:true})});
 page.querySelectorAll("[data-nf-jump]").forEach(a=>on(a,"click",e=>{if(e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return;e.preventDefault();const dest=$(a.dataset.nfJump);dest?.scrollIntoView({block:"start",behavior:"auto"});dest?.setAttribute("tabindex","-1");dest?.focus({preventScroll:true})}));
 function inspect(){
  const q=normalize(leaf($("nf-path").value));
  const ranked=q?records.map(a=>({a,score:Math.min(similarity(q,normalize(leaf(a.dataset.nfRoute))),similarity(q,normalize(a.querySelector("strong").textContent)))})).sort((a,b)=>a.score-b.score):[];
  const best=ranked[0],match=q.length>=3&&best&&best.score<=.42;
  put("nf-log",!q?"[LOCAL] No route entered.":match?"[LOCAL] Example path normalized.\n[CATALOGUE] Closest known destination found.\n[RECOVERY] Awaiting visitor selection.":"[LOCAL] Example path normalized.\n[CATALOGUE] No strong match found.\n[RECOVERY] Sitemap recommended.");
  put("nf-match-title",match?best.a.querySelector("strong").textContent:q?"No strong match":"No route provided");
  put("nf-match-desc",match?"Suggested match from the local catalogue. This is not a live availability check.":"Try a page name or use the searchable sitemap.");
  $("nf-match-link").href=match?best.a.href:sitemap;put("nf-match-link",match?"Open suggested destination ↗":"Open sitemap ↗");
 }
 on($("nf-inspect"),"click",inspect);on($("nf-path"),"keydown",e=>{if(e.key==="Enter")inspect()});
 on($("nf-demo-reset"),"click",()=>{$("nf-path").value="/flagship-projects/ar-core-studo/";inspect()});
 if(actual&&actual!==root+"404.html"&&actual!=="#not-found")$("nf-path").value=actual;
 render();inspect();
 return ()=>controller.abort();
}
const staticPage=document.querySelector('.nf-page[data-nf-static="true"]');
if(staticPage)wireNotFound(staticPage,location.pathname);

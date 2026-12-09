/* Progressive enhancement; all directory links are generated into HTML. */
(()=>{
 const page=document.querySelector(".sitemap-page");if(!page)return;
 const $=id=>page.querySelector("#"+id),all=s=>[...page.querySelectorAll(s)];
 const entries=all("[data-sm-number]"),results=$("sm-results");let group="all";
 function render(){const q=$("sm-query").value.trim().toLowerCase(),az=$("sm-sort").value==="az";let count=0;
  for(const entry of entries.slice().sort((a,b)=>az?a.dataset.smTitle.localeCompare(b.dataset.smTitle):Number(a.dataset.smNumber)-Number(b.dataset.smNumber))){entry.hidden=!(group==="all"||entry.dataset.smGroup===group)||!q.split(/\s+/).every(word=>entry.dataset.smSearch.toLowerCase().includes(word));if(!entry.hidden)count++;results.append(entry)}
  results.classList.toggle("cards",$("sm-layout").value==="cards");$("sm-count").textContent=count+" / "+entries.length+" pages"+(count?"":" — No matching pages");
  for(const b of all("[data-sm-filter]"))b.setAttribute("aria-pressed",String(b.dataset.smFilter===group))
 }
 for(const b of all("[data-sm-filter]"))b.addEventListener("click",()=>{group=b.dataset.smFilter;render()});
 for(const b of all("[data-sm-map]"))b.addEventListener("click",()=>{group=b.dataset.smMap;$("sm-query").value="";render();$("sm-directory").scrollIntoView({block:"start",behavior:document.documentElement.dataset.casePaused==="true"?"auto":"smooth"});$("sm-query").focus({preventScroll:true})});
 $("sm-query").addEventListener("input",render);$("sm-sort").addEventListener("change",render);$("sm-layout").addEventListener("change",render);
 $("sm-clear").addEventListener("click",()=>{$("sm-query").value="";group="all";render();$("sm-query").focus()});
 for(const b of all("[data-sm-copy]"))b.addEventListener("click",async()=>{try{await navigator.clipboard.writeText(b.dataset.smCopy);$("sm-copy-message").textContent="Link copied."}catch{$("sm-copy-message").textContent="Clipboard unavailable. Copy "+b.dataset.smCopy+" manually."}});
 $("sm-expand").addEventListener("click",()=>all(".sm-tree details").forEach(d=>d.open=true));$("sm-collapse").addEventListener("click",()=>all(".sm-tree details").forEach(d=>d.open=false));
 function section(){for(const d of all("[data-sm-section]")){const selected=d.dataset.smSection===$("sm-section-select").value;d.hidden=!selected;d.open=selected}}
 $("sm-section-select").addEventListener("change",section);section();render();
 const progress=document.createElement("div");progress.setAttribute("aria-hidden","true");progress.style.cssText="position:absolute;bottom:0;left:0;height:2px;width:0;background:#4265ff;pointer-events:none";document.querySelector(".static-site-header")?.append(progress);const update=()=>{progress.style.width=Math.min(100,Math.max(0,scrollY/Math.max(1,document.documentElement.scrollHeight-innerHeight)*100))+"%"};addEventListener("scroll",update,{passive:true});addEventListener("resize",update);update();
})();

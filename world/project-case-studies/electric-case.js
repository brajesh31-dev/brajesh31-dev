/* Progressive enhancement for static Electric case studies. */
(() => {
 const page=document.querySelector(".case-page");
 if(!page)return;
 const root=document.documentElement;
 const theme=matchMedia("(prefers-color-scheme: light)");
 const motion=matchMedia("(prefers-reduced-motion: reduce)");
 let manualTheme=false,paused=motion.matches;
 const image=document.getElementById("case-art");
 let art="exhibition";
 function refreshArt(){
  if(!image)return;
  const variant=root.dataset.caseTheme==="light"?"light":"dark";
  image.src="./artwork/"+art+"-"+variant+(paused?"-still":"")+".svg";
  image.alt="Original "+page.dataset.project+" "+art.replaceAll("-"," ")+" artwork";
  const link=document.getElementById("case-original");
  if(link)link.href=page.dataset.artRoot+art+"/"+variant+"/visual.svg";
 }
 function setTheme(value){root.dataset.caseTheme=value;const b=document.getElementById("case-theme");if(b){b.textContent=value==="light"?"☾":"☼";b.setAttribute("aria-label",value==="light"?"Switch to dark theme":"Switch to light theme")}refreshArt()}
 function setMotion(value){paused=value;root.dataset.casePaused=String(value);const b=document.getElementById("case-motion");if(b){b.textContent=value?"▷":"Ⅱ";b.setAttribute("aria-label",value?"Resume animations":"Pause animations");b.setAttribute("aria-pressed",String(value))}refreshArt()}
 setTheme(theme.matches?"light":"dark");setMotion(paused);
 document.getElementById("case-theme")?.addEventListener("click",()=>{manualTheme=true;setTheme(root.dataset.caseTheme==="light"?"dark":"light")});
 document.getElementById("case-motion")?.addEventListener("click",()=>setMotion(!paused));
 theme.addEventListener("change",e=>{if(!manualTheme)setTheme(e.matches?"light":"dark")});
 motion.addEventListener("change",e=>{if(e.matches)setMotion(true)});
 function wire(group,title,description){const buttons=Array.from(page.querySelectorAll("[data-case-"+group+"]"));for(const b of buttons)b.addEventListener("click",()=>{for(const c of buttons)c.setAttribute("aria-pressed",String(c===b));document.getElementById(title).textContent=b.dataset.title;document.getElementById(description).textContent=b.dataset.description})}
 wire("feature","case-feature-title","case-feature-description");
 wire("node","case-node-title","case-node-description");
 wire("flow","case-flow-title","case-flow-description");
 const tabs=Array.from(page.querySelectorAll("[data-case-art]"));
 for(const b of tabs)b.addEventListener("click",()=>{art=b.dataset.caseArt;for(const c of tabs)c.setAttribute("aria-pressed",String(c===b));refreshArt()});
 if(image)image.addEventListener("error",()=>{document.getElementById("case-art-status").textContent="Artwork unavailable. Use the original GitHub artwork link.";});
 if(image)image.addEventListener("load",()=>{document.getElementById("case-art-status").textContent=""});
 const dialog=document.getElementById("case-search"),input=document.getElementById("case-query"),opener=document.getElementById("case-search-open");
 function filter(){const q=input.value.trim().toLowerCase();let count=0;for(const li of dialog.querySelectorAll("li")){li.hidden=!li.textContent.toLowerCase().includes(q);if(!li.hidden)count++}document.getElementById("case-search-status").textContent=count+" results"}
 function open(){if(!dialog.open){dialog.showModal();input.value="";filter();input.focus()}}
 opener?.addEventListener("click",open);input?.addEventListener("input",filter);
 document.getElementById("case-search-close")?.addEventListener("click",()=>dialog.close());
 dialog?.addEventListener("close",()=>opener?.focus());
 dialog?.addEventListener("click",e=>{if(e.target.closest("a"))dialog.close()});
 document.addEventListener("keydown",e=>{if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==="k"&&dialog){e.preventDefault();open()}});
})();

/* Fictional local ambassador studio. No backend, authentication, uploads or payments. */
(()=>{
 const page=document.querySelector(".ambassador-case");if(!page)return;
 const $=id=>page.querySelector("#"+id),all=s=>[...page.querySelectorAll(s)];
 const seed=()=>[{id:1,name:"Community introduction",state:"available"},{id:2,name:"XR awareness activity",state:"submitted"},{id:3,name:"Workshop summary",state:"approved"}];
 let role="student",tab="overview",onboarded=false,chapter=false,event=false,finance="pending",tasks=seed();
 const status=t=>$("amb-status").textContent=t;
 const node=(tag,cls,text)=>{const e=document.createElement(tag);if(cls)e.className=cls;if(text!==undefined)e.textContent=text;return e};
 const button=(label,fn)=>{const b=node("button","case-button",label);b.type="button";b.addEventListener("click",fn);return b};
 const state=(s)=>node("span","amb-state "+s,s);
 function record(title,desc,actions=[],id){const row=node("div","amb-record");if(id!==undefined)row.dataset.taskId=String(id);const info=node("div");info.append(node("strong","",title),node("small","",desc));const controls=node("div","amb-record-actions");controls.append(...actions);row.append(info,controls);return row}
 function render(){
  const tabs=role==="student"?[["overview","Overview"],["onboarding","Onboarding"],["tasks","Tasks"],["chapters","Chapters"],["events","Events"]]:[["overview","Analytics"],["tasks","Reviews"],["chapters","Chapters"],["events","Events"],["finance","Finance"]];
  const side=$("amb-side");side.replaceChildren();for(const [id,label] of tabs){const b=button(label,()=>{tab=id;render();side.querySelector('[data-amb-tab="'+id+'"]')?.focus()});b.className="";b.dataset.ambTab=id;b.setAttribute("aria-pressed",String(tab===id));side.append(b)}
  $("amb-role").textContent=role+" / Demo workspace";$("amb-dash-title").textContent=tabs.find(t=>t[0]===tab)?.[1]||"Overview";
  const stats=$("amb-stats");stats.replaceChildren();for(const [label,n] of [["Tasks",tasks.length],["In review",tasks.filter(t=>t.state==="submitted").length],["Approved",tasks.filter(t=>t.state==="approved").length]]){const d=node("div");d.append(node("strong","",String(n).padStart(2,"0")),node("small","",label));stats.append(d)}
  const content=$("amb-content");content.replaceChildren();
  const update=(message,fn)=>{fn();status(message);render();$("amb-dash-title").tabIndex=-1;$("amb-dash-title").focus({preventScroll:true})};
  if(tab==="overview"){content.append(record(role==="student"?"Demo Student":"Administrator overview",role==="student"?"Fictional ambassador account":"Local demonstration analytics",[state(onboarded?"onboarded":"onboarding pending")]),record("Demo Campus Chapter",chapter?"Membership selected":"Not joined"),record("Demo XR Workshop",event?"Registered":"Not registered"),node("p","","Select a module to explore its workflow."))}
  else if(tab==="onboarding"&&role==="student"){content.append(record("Ambassador onboarding","Example checklist; no personal information required.",[onboarded?state("completed"):button("Complete demo onboarding",()=>update("Demo onboarding completed.",()=>{onboarded=true}))]))}
  else if(tab==="tasks"){
   const visible=role==="admin"?tasks.filter(t=>["submitted","approved","revision"].includes(t.state)):tasks;
   for(const t of visible){const controls=[state(t.state)];if(role==="student"&&["available","revision"].includes(t.state))controls.push(button(t.state==="revision"?"Resubmit example proof":"Submit example proof",()=>update("Example proof submitted. Switch to admin to review.",()=>{t.state="submitted"})));if(role==="admin"&&t.state==="submitted"){controls.push(button("Approve",()=>update("Demo submission approved.",()=>{t.state="approved"})),button("Request revision",()=>update("Demo revision requested.",()=>{t.state="revision"})))}content.append(record(t.name,"DEMO-TASK-"+String(t.id).padStart(3,"0"),controls,t.id))}
   if(!visible.length)content.append(node("p","","No submissions available for review."));
  }
  else if(tab==="chapters"){content.append(record("Demo Campus Chapter",chapter?"One fictional membership selected":"Community membership example",role==="student"?[button(chapter?"Leave demo chapter":"Join demo chapter",()=>update("Fictional chapter membership updated.",()=>{chapter=!chapter}))]:[state(chapter?"1 demo member":"0 demo members")]))}
  else if(tab==="events"){content.append(record("Demo XR Workshop",event?"Local registration selected":"Example community event",role==="student"?[button(event?"Cancel registration":"Register for demo",()=>update("Fictional event registration updated.",()=>{event=!event}))]:[state(event?"1 registration":"0 registrations")]))}
  else if(tab==="finance"&&role==="admin"){const controls=[state(finance)];if(finance==="pending")controls.push(button("Mark reviewed",()=>update("Demo record marked reviewed. No transaction performed.",()=>{finance="reviewed"})));content.append(record("Demo event expense","Fictional expense record; no payment or real transaction.",controls))}
  for(const b of all("[data-amb-role]"))b.setAttribute("aria-pressed",String(b.dataset.ambRole===role));
 }
 for(const b of all("[data-amb-role]"))b.addEventListener("click",()=>{role=b.dataset.ambRole;tab="overview";status("Switched to "+role+" perspective.");render()});
 for(const b of all("[data-amb-module]"))b.addEventListener("click",()=>{role=b.dataset.ambPerspective;tab=b.dataset.ambModule;render();$("amb-workspace").scrollIntoView({block:"start",behavior:matchMedia("(prefers-reduced-motion: reduce)").matches||document.documentElement.dataset.casePaused==="true"?"auto":"smooth"});$("amb-dash-title").tabIndex=-1;$("amb-dash-title").focus({preventScroll:true})});
 $("amb-reset").addEventListener("click",()=>{role="student";tab="overview";tasks=seed();onboarded=chapter=event=false;finance="pending";status("Demo restored.");render()});
 $("amb-copy").addEventListener("click",async()=>{const url=$("amb-copy").dataset.url;try{await navigator.clipboard.writeText(url);$("amb-copy-status").textContent="Website link copied."}catch{$("amb-copy-status").textContent="Clipboard unavailable. Copy "+url+" manually."}});
 render();
})();

/* Fictional local sandbox; no external requests, authentication or persistent storage. */
(()=>{
 const page=document.querySelector(".campaign-case");if(!page)return;
 const $=id=>page.querySelector("#"+id),all=s=>[...page.querySelectorAll(s)];
 let role="sponsor",filter="all",nextId=4,runs=0;
 const seed=()=>[{id:1,name:"Demo Launch Campaign",creator:"Creator A",status:"pending"},{id:2,name:"Demo Product Showcase",creator:"Creator B",status:"accepted"},{id:3,name:"Demo Creative Campaign",creator:"Creator A",status:"pending"}];
 let records=seed();
 const pending=()=>records.filter(r=>r.status==="pending").length;
 const node=(tag,cls,text)=>{const e=document.createElement(tag);if(cls)e.className=cls;if(text!==undefined)e.textContent=text;return e};
 const press=(selector,key,value)=>all(selector).forEach(b=>b.setAttribute("aria-pressed",String(b.dataset[key]===value)));
 function render(){
  $("ic-role-label").textContent=role+" workspace";$("ic-role-title").textContent=role==="sponsor"?"Campaign overview":"Incoming ad requests";$("ic-create").hidden=role!=="sponsor";
  const stats=$("ic-stats");stats.replaceChildren();for(const [label,n] of [["Total requests",records.length],["Pending",pending()],["Accepted",records.filter(r=>r.status==="accepted").length]]){const d=node("div");d.append(node("strong","",String(n).padStart(2,"0")),node("small","",label));stats.append(d)}
  const list=$("ic-requests");list.replaceChildren();const visible=records.filter(r=>filter==="all"||r.status===filter);
  for(const r of visible){const row=node("div","ic-request");row.dataset.requestId=String(r.id);const info=node("div");info.append(node("strong","",r.name),node("small","","DEMO-"+String(r.id).padStart(3,"0")+" · "+r.creator));const actions=node("div","ic-request-actions");actions.append(node("span","ic-state "+r.status,r.status));
   if(role==="influencer"&&r.status==="pending")for(const [label,status] of [["Accept","accepted"],["Decline","declined"]]){const b=node("button","case-button",label);b.type="button";b.addEventListener("click",()=>{if(role!=="influencer"||r.status!=="pending")return;r.status=status;$("ic-action").textContent=r.name+" — "+status+". Local demo updated.";render()});actions.append(b)}
   row.append(info,actions);list.append(row)
  }
  if(!visible.length)list.append(node("p","","No matching requests."));
  press("[data-ic-role]","icRole",role);press("[data-ic-filter]","icFilter",filter)
 }
 const examples={list:{method:"GET",operation:"list_ad_requests"},create:{method:"POST",operation:"create_ad_request",body:{campaign:"Demo Campaign",influencer:"Creator A"}},update:{method:"PATCH",operation:"update_request_status",body:{request_id:1,status:"accepted"}}};
 function requestCode(){$("ic-request-code").textContent=JSON.stringify(examples[$("ic-operation").value],null,2);$("ic-response-code").textContent="Run the selected simulation."}
 function clearLog(message){runs=0;for(const id of ["ic-runs","ic-scanned","ic-pending"])$(id).textContent="0";$("ic-sched-state").textContent="Ready";$("ic-log").replaceChildren(node("div","",message))}
 for(const b of all("[data-ic-role]"))b.addEventListener("click",()=>{role=b.dataset.icRole;filter="all";$("ic-action").textContent="Switched to "+role+" demonstration.";render()});
 for(const b of all("[data-ic-filter]"))b.addEventListener("click",()=>{filter=b.dataset.icFilter;render()});
 $("ic-create").addEventListener("click",()=>{if(role!=="sponsor")return;records.unshift({id:nextId,name:"Demo Campaign "+String(nextId).padStart(2,"0"),creator:"Creator A",status:"pending"});nextId++;filter="all";$("ic-action").textContent="Fictional request created. Switch to the influencer view to respond.";render()});
 $("ic-reset").addEventListener("click",()=>{records=seed();nextId=4;role="sponsor";filter="all";clearLog("Demonstration reset.");$("ic-operation").value="list";requestCode();$("ic-action").textContent="Demo records restored.";render()});
 $("ic-operation").addEventListener("change",requestCode);
 $("ic-run-api").addEventListener("click",()=>{const op=$("ic-operation").value;const response=op==="list"?{simulated:true,status:200,count:records.length,requests:records.map(r=>({request_id:r.id,campaign:r.name,status:r.status}))}:op==="create"?{simulated:true,status:201,example:{request_id:nextId,campaign:"Demo Campaign",status:"pending"},persisted:false}:{simulated:true,status:200,example:{request_id:1,status:"accepted"},persisted:false};$("ic-response-code").textContent=JSON.stringify(response,null,2)});
 $("ic-check").addEventListener("click",()=>{runs++;$("ic-runs").textContent=String(runs);$("ic-scanned").textContent=String(records.length);$("ic-pending").textContent=String(pending());$("ic-sched-state").textContent="Check complete";const log=$("ic-log");log.prepend(node("div","","[CHECK "+String(runs).padStart(2,"0")+"] "+records.length+" local records inspected; "+pending()+" pending. No external action performed."));while(log.children.length>51)log.lastElementChild.remove()});
 $("ic-clear-log").addEventListener("click",()=>clearLog("Local check log cleared."));
 requestCode();render();
})();

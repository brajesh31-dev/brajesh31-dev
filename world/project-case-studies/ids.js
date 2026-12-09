/* Local illustrative security records. No model inference, network access or mitigation. */
(()=>{
 const page=document.querySelector(".ids-case");if(!page)return;
 const $=id=>page.querySelector("#"+id),all=s=>[...page.querySelectorAll(s)];
 const scenarios={normal:{label:"Normal",action:"Monitor",desc:"Example normal record. No mitigation selected.",color:"#68bca3"},dos:{label:"DoS-like",action:"Rate-limit (simulated)",desc:"Illustrative traffic-limiting response.",color:"#e6a15c"},recon:{label:"Reconnaissance",action:"Filter source (simulated)",desc:"Illustrative source-filtering response.",color:"#db8293"},other:{label:"Other suspicious",action:"Isolate (simulated)",desc:"Illustrative isolation response.",color:"#a6a0ee"}};
 let records=[],count=0,totals={normal:0,dos:0,recon:0,other:0},last=null;
 const node=(tag,cls,t)=>{const e=document.createElement(tag);if(cls)e.className=cls;if(t!==undefined)e.textContent=t;return e};
 function append(type){const s=scenarios[type];if(!s)return;count++;totals[type]++;last={id:count,type,label:s.label,action:s.action};records.push(last);if(records.length>500)records.shift()}
 function renderLog(){const filter=$("ids-log-filter").value,visible=records.filter(r=>filter==="all"||(filter==="normal"?r.type==="normal":r.type!=="normal")).slice().reverse();const log=$("ids-log");log.replaceChildren();for(const r of visible){const row=node("div","ids-logrow");row.dataset.type=r.type;row.append(node("span","",String(r.id).padStart(3,"0")),node("span","",r.label+" → "+r.action));log.append(row)}if(!visible.length)log.append(node("p","","No matching demo records."));if(count>records.length)log.append(node("p","","Showing retained records only (last 500). Session counters include all records."))}
 function render(){
  const alerts=count-totals.normal,counters=$("ids-counters");counters.replaceChildren();
  for(const [label,n,color,key] of [["Processed",count,"#e6edff","processed"],["Normal",totals.normal,"#68bca3","normal"],["Suspicious",alerts,"#efadba","alert"],["Demo actions",alerts,"#90a6ff","actions"]]){const d=node("div","ids-counter");d.dataset.counter=key;const v=node("strong","",String(n).padStart(2,"0"));v.style.color=color;d.append(v,node("small","",label));counters.append(d)}
  const dist=$("ids-distribution");dist.replaceChildren();for(const [key,s] of Object.entries(scenarios)){const r=node("div","ids-distribution-row");r.dataset.category=key;const track=node("div","ids-track"),fill=node("div","ids-fill");fill.style.background=s.color;fill.style.width=(count?totals[key]/count*100:0)+"%";track.append(fill);r.append(node("span","",s.label),track,node("span","",String(totals[key])));dist.append(r)}
  for(const el of all("[data-ids-node]"))el.dataset.active=String(last?.type===el.dataset.idsNode);
  $("ids-network-status").textContent=last?last.action:"No simulated action selected.";
  $("ids-decision").textContent=last?last.label+" → "+last.action:"Awaiting sample flow.";
  $("ids-action-desc").textContent=last?scenarios[last.type].desc:"Run the demonstration to inspect a synthetic classification and response.";
  const packets=$("ids-packets"),recent=records.slice(-50);packets.replaceChildren();for(let i=0;i<50;i++){const r=recent[i],p=node("div","ids-packet"+(r?(r.type==="normal"?" normal":" alert"):""),r?(r.type==="normal"?"N":"S"):"·");p.title=r?"Record "+r.id+" / "+r.label:"Empty";p.setAttribute("aria-label",p.title);packets.append(p)}
  renderLog();
 }
 function single(){append($("ids-scenario").value);$("ids-status").textContent="Single sample processed / Demo";render()}
 function batch(){const pattern=["normal","normal","dos","normal","recon","normal","other","dos","normal","normal"];for(let i=0;i<50;i++)append(pattern[i%pattern.length]);$("ids-status").textContent="50 sample records processed";render()}
 function jump(){const lab=$("ids-lab");lab.scrollIntoView({block:"start",behavior:matchMedia("(prefers-reduced-motion: reduce)").matches||document.documentElement.dataset.casePaused==="true"?"auto":"smooth"});$("ids-status").tabIndex=-1;$("ids-status").focus({preventScroll:true})}
 $("ids-single").addEventListener("click",single);$("ids-batch").addEventListener("click",batch);
 $("ids-reset").addEventListener("click",()=>{records=[];count=0;totals={normal:0,dos:0,recon:0,other:0};last=null;$("ids-scenario").value="normal";$("ids-log-filter").value="all";$("ids-status").textContent="Ready / Demo only";$("ids-copy-status").textContent="";render()});
 $("ids-log-filter").addEventListener("change",renderLog);
 $("ids-copy-log").addEventListener("click",async()=>{try{await navigator.clipboard.writeText("ILLUSTRATIVE DEMO LOG — NO MODEL INFERENCE\nRetained records: "+records.length+" / "+count+"\n"+records.map(r=>r.id+"\t"+r.label+"\t"+r.action).join("\n"));$("ids-copy-status").textContent="Demo log copied."}catch{$("ids-copy-status").textContent="Clipboard unavailable."}});
 for(const b of all("[data-ids-playbook]"))b.addEventListener("click",()=>{$("ids-scenario").value=b.dataset.idsPlaybook;single();jump()});
 $("ids-single-jump").addEventListener("click",()=>{single();jump()});$("ids-batch-jump").addEventListener("click",()=>{batch();jump()});render();
})();

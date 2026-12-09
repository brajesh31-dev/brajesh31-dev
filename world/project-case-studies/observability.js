/* Deterministic, local illustrative traces. No network requests. */
(() => {
 const page=document.querySelector(".ob-page");if(!page)return;
 const $=id=>document.getElementById(id);
 const scenarios={
 normal:{duration:840,tokens:612,errors:0,outcome:"OK",rows:[["Workflow execution",0,840,"Orchestrator","OK","Workflow"],["Route request",0,60,"Router","OK","Routing"],["Agent execution",60,580,"Agent A","OK","Agent"],["Tool invocation",190,240,"Tool","OK","Tool"],["Agent response",640,140,"Agent A","OK","Agent"],["Finalize",780,60,"Orchestrator","OK","Workflow"]],events:[[0,"Workflow started"],[60,"Routing decision recorded"],[190,"Tool invocation started"],[430,"Tool invocation completed"],[840,"Workflow completed"]]},
 error:{duration:620,tokens:280,errors:1,outcome:"ERROR",rows:[["Workflow execution",0,620,"Orchestrator","ERROR","Workflow"],["Route request",0,70,"Router","OK","Routing"],["Agent execution",70,500,"Agent A","ERROR","Agent"],["Tool invocation",180,310,"Tool","ERROR","Tool"],["Error attribution",490,80,"Agent A","OK","Diagnostic"],["Finalize",570,50,"Orchestrator","OK","Workflow"]],events:[[0,"Workflow started"],[70,"Agent selected"],[180,"Tool invocation started"],[490,"Simulated tool failure recorded"],[620,"Workflow terminated with error"]]},
 loop:{duration:1260,tokens:980,errors:0,outcome:"STOPPED",rows:[["Workflow execution",0,1260,"Orchestrator","STOPPED","Workflow"],["Route request",0,60,"Router","OK","Routing"],["Agent iteration 1",60,350,"Agent A","OK","Agent"],["Agent iteration 2",410,400,"Agent A","OK","Agent"],["Guardrail check",810,350,"Guardrail","STOPPED","Control"],["Finalize",1160,100,"Orchestrator","OK","Workflow"]],events:[[0,"Workflow started"],[410,"Repeated agent execution"],[810,"Loop guardrail evaluated"],[1160,"Illustrative execution limit reached"],[1260,"Workflow stopped by guardrail"]]}
 };
 const pad=n=>String(n).padStart(2,"0");
 const put=(id,value)=>{$(id).textContent=String(value)};
 const el=(tag,cls,value)=>{const node=document.createElement(tag);if(cls)node.className=cls;if(value!==undefined)node.textContent=String(value);return node};
 let current=scenarios.normal;
 function inspect(index){
  const row=current.rows[index];if(!row)return;
  const [name,start,duration,component,status,kind]=row;
  page.querySelectorAll(".ob-trace").forEach((b,i)=>b.setAttribute("aria-pressed",String(i===index)));
  put("ob-span-name",name);put("ob-component",component);put("ob-duration",duration+" ms");put("ob-span-status",status);$("ob-span-status").dataset.status=status;put("ob-kind",kind);
  put("ob-span-detail","Illustrative "+kind.toLowerCase()+" span associated with "+component+". Select another span to inspect its timing and outcome.");
  put("ob-json",JSON.stringify({trace_id:"demo-04",span_id:"demo-span-"+pad(index+1),name,component,start_ms:start,duration_ms:duration,status,kind,simulated:true},null,2));
 }
 function render(){
  put("ob-latency",current.duration+" ms");put("ob-tokens",current.tokens);put("ob-spans",pad(current.rows.length));put("ob-errors",pad(current.errors));$("ob-errors").dataset.status=current.errors?"ERROR":"OK";
  const waterfall=$("ob-waterfall");waterfall.replaceChildren();
  current.rows.forEach(([name,start,duration,component,status],index)=>{
   const b=el("button","ob-trace");b.type="button";b.setAttribute("aria-pressed","false");b.setAttribute("aria-label",name+", "+duration+" milliseconds, "+status);
   const track=el("span","ob-track"),bar=el("span","ob-bar");bar.style.left=start/current.duration*100+"%";bar.style.width=duration/current.duration*100+"%";bar.dataset.status=status;track.append(bar);track.setAttribute("aria-hidden","true");
   b.append(el("span","",name),track,el("span","",duration+" ms"));b.addEventListener("click",()=>inspect(index));waterfall.append(b);
  });
  $("ob-scale").replaceChildren(...[0,Math.round(current.duration/2),current.duration].map(n=>el("span","",n+" ms")));
  $("ob-events").replaceChildren(...current.events.map(([t,event])=>{const item=el("div","ob-event");item.append(el("span","", "+"+t+" ms"),el("span","",event));return item}));
  put("ob-state",current.outcome==="ERROR"?"● Simulated failure":current.outcome==="STOPPED"?"● Guardrail stop":"● Simulation complete");$("ob-state").dataset.status=current.outcome;inspect(0);
 }
 $("ob-run").addEventListener("click",()=>{current=scenarios[$("ob-scenario").value]||scenarios.normal;render()});render();
})();

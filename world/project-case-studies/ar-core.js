/* Local AR interaction demonstration; never requests media, login or uploads. */
(() => {
 const page=document.querySelector(".ar-page");if(!page)return;
 const $=id=>document.getElementById(id),put=(id,v)=>{$(id).textContent=String(v)};
 const lenses=[
 ["◇","Spatial cube","A geometric object overlay in a simulated spatial scene.",'<path d="M200 68L282 116V212L200 260 118 212V116Z" fill="#277ca0" fill-opacity=".65" stroke="#a7e6f4" stroke-width="2"/><path d="M200 68v192M118 116l164 96M282 116l-164 96" stroke="#a7e6f4" fill="none"/>'],
 ["◎","Orbit rings","A series of conceptual rings around a spatial anchor.",'<g fill="none" stroke="#81dedf" stroke-width="3"><ellipse cx="200" cy="165" rx="110" ry="49" transform="rotate(-30 200 165)"/><ellipse cx="200" cy="165" rx="110" ry="49" transform="rotate(35 200 165)"/><circle cx="200" cy="165" r="68"/></g><circle cx="200" cy="165" r="37" fill="#56aabc"/>'],
 ["✦","Prism field","An abstract triangular light composition.",'<g fill="#a18cf0" fill-opacity=".35" stroke="#c6b9ff" stroke-width="2"><path d="M200 62L290 240H110Z"/><path d="M200 100L255 216H145Z"/><path d="M110 240L200 165 290 240Z"/></g>'],
 ["◈","Hologram","A conceptual layered holographic graphic.",'<g fill="none" stroke="#88f1d5" stroke-width="2"><path d="M200 65l90 100-90 100-90-100Z"/><path d="M200 100l60 65-60 65-60-65Z"/><path d="M200 135l30 30-30 30-30-30Z"/></g>'],
 ["▥","Grid effect","A layered digital grid overlay.",'<g fill="#36aeb5" fill-opacity=".22" stroke="#9ae4ef"><rect x="120" y="85" width="160" height="160"/><path d="M160 85v160m40-160v160m40-160v160M120 125h160m-160 40h160m-160 40h160"/></g>'],
 ["✳","Particle halo","An illustrative collection of spatial particles.",'<g fill="#b4e8ff">'+Array.from({length:18},(_,i)=>'<circle cx="'+(200+Math.cos(i*Math.PI/9)*95)+'" cy="'+(165+Math.sin(i*Math.PI/9)*95)+'" r="'+(3+i%4)+'"/>').join("")+'</g><circle cx="200" cy="165" r="48" fill="none" stroke="#b4e8ff" stroke-width="2"/>']
 ];
 let lens=0,camera=false,video=false,captures=0,flipped=false;
 function drawLens(){
  const a=lenses[lens],overlay=$("ar-overlay");overlay.innerHTML=a[3];overlay.setAttribute("opacity",camera?"1":".35");overlay.setAttribute("transform",flipped?"translate(400 0) scale(-1 1)":"");
  put("ar-lens-title",a[1]);put("ar-lens-desc",a[2]);put("ar-lens-id","Demo "+String(lens+1).padStart(2,"0"));
  page.querySelectorAll("[data-ar-lens]").forEach(b=>b.setAttribute("aria-pressed",String(Number(b.dataset.arLens)===lens)));
 }
 page.querySelectorAll("[data-ar-lens]").forEach(b=>b.addEventListener("click",()=>{lens=Number(b.dataset.arLens);drawLens()}));
 $("ar-camera").addEventListener("click",()=>{camera=!camera;put("ar-camera",camera?"Disable simulated camera":"Enable simulated camera");$("ar-camera").setAttribute("aria-pressed",String(camera));put("ar-camera-state",camera?"SIMULATED CAMERA ON":"SIMULATED CAMERA OFF");put("ar-permission",camera?"Simulated grant":"Not simulated");put("ar-capture-status",camera?"Ready for sample capture.":"Simulated camera disabled.");drawLens()});
 $("ar-mode").addEventListener("click",()=>{video=!video;put("ar-mode","Mode: "+(video?"Video":"Image"));$("ar-mode").setAttribute("aria-pressed",String(video));put("ar-mode-state",video?"Video":"Image")});
 $("ar-capture").addEventListener("click",()=>{if(!camera){put("ar-capture-status","Enable simulated camera access first.");return}captures++;put("ar-captures",captures);put("ar-capture-status",(video?"Video":"Image")+" capture simulated with "+lenses[lens][1]+". No media recorded.")});
 $("ar-flip").addEventListener("click",()=>{flipped=!flipped;$("ar-flip").setAttribute("aria-pressed",String(flipped));drawLens()});drawLens();
 const groups=[["Spatial objects",[0,1,2]],["Visual effects",[3,4,5]],["Interactive scenes",[0,3,5]]];let group=0;const enabled=groups.map(g=>g[1].map(()=>true));
 const el=(tag,cls,value)=>{const n=document.createElement(tag);if(cls)n.className=cls;if(value!==undefined)n.textContent=String(value);return n};
 function renderAdmin(focusIndex=-1){
  put("ar-group-name",groups[group][0]);put("ar-group-count",String(groups[group][1].length).padStart(2,"0")+" lenses");const rows=$("ar-admin-rows");rows.replaceChildren();
  groups[group][1].forEach((n,i)=>{
   const row=el("div","ar-admin-row"),thumb=el("span","ar-thumb",lenses[n][0]),box=el("div"),b=el("button","case-button",enabled[group][i]?"Disable":"Enable");
   thumb.setAttribute("aria-hidden","true");box.append(el("strong","",lenses[n][1]),el("small","",enabled[group][i]?"Enabled · sample lens":"Disabled · sample lens"));
   b.type="button";b.setAttribute("aria-label",(enabled[group][i]?"Disable ":"Enable ")+lenses[n][1]);
   b.addEventListener("click",()=>{enabled[group][i]=!enabled[group][i];put("ar-admin-status",lenses[n][1]+" "+(enabled[group][i]?"enabled":"disabled")+" in this local demonstration.");renderAdmin(i)});
   row.append(thumb,box,b);rows.append(row);if(i===focusIndex)b.focus();
  });
 }
 page.querySelectorAll("[data-ar-group]").forEach(b=>b.addEventListener("click",()=>{group=Number(b.dataset.arGroup);page.querySelectorAll("[data-ar-group]").forEach(x=>x.setAttribute("aria-pressed",String(x===b)));renderAdmin()}));renderAdmin();
 let chunks=0,interval=null;
 function drawChunks(){const bar=$("ar-chunks");bar.setAttribute("aria-valuenow",String(chunks));Array.from(bar.children).forEach((s,i)=>s.dataset.complete=String(i<chunks))}
 function reset(){clearInterval(interval);interval=null;chunks=0;drawChunks();$("ar-upload").disabled=false;put("ar-upload-status","Ready. Eight illustrative chunks; no file transfer.")}
 $("ar-reset").addEventListener("click",reset);
 $("ar-upload").addEventListener("click",()=>{if(interval!==null)return;chunks=0;drawChunks();$("ar-upload").disabled=true;put("ar-upload-status","Simulating 0 / 8 chunks.");interval=setInterval(()=>{chunks++;drawChunks();put("ar-upload-status","Simulated progress: "+chunks+" / 8 chunks.");if(chunks>=8){clearInterval(interval);interval=null;$("ar-upload").disabled=false;put("ar-upload-status","Simulation complete — 8 / 8 illustrative chunks. Nothing was uploaded.")}},180)});
 window.addEventListener("pagehide",()=>{if(interval!==null)reset()});
})();

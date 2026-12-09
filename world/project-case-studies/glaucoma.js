/* Local demonstration interactions: no medical image processing or model inference. */
(()=>{
 const page=document.querySelector(".glaucoma-case");
 if(!page)return;
 const folds=[...page.querySelectorAll("[data-gl-fold]")];
 for(const b of folds)b.addEventListener("click",()=>{const n=Number(b.dataset.glFold)+1;for(const f of folds)f.setAttribute("aria-pressed",String(f===b));page.querySelector("#gl-foldnote").textContent="Round "+n+": subset "+n+" is held out for validation. The other four subsets are used for training."});
 const opts=[...page.querySelectorAll("[data-gl-opt]")];
 for(const b of opts)b.addEventListener("click",()=>{for(const o of opts)o.setAttribute("aria-pressed",String(o===b));page.querySelector(".gl-plot").dataset.opt=b.dataset.glOpt;page.querySelector("#gl-opt-title").textContent=b.textContent;page.querySelector("#gl-opt-text").textContent=b.dataset.description});
 const opacity=page.querySelector("#gl-opacity"),value=page.querySelector("#gl-opacity-value"),heat=page.querySelector("#gl-heat-group");
 const update=()=>{heat.setAttribute("opacity",String(Number(opacity.value)/100));value.textContent=opacity.value+"%"};
 opacity.addEventListener("input",update);update();
})();

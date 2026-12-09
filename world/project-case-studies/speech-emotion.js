/* Synthetic educational visualizations; no microphone, files, or model inference. */
(() => {
 const page=document.querySelector(".sed-page");if(!page)return;
 const $=id=>document.getElementById(id),put=(id,value)=>{$(id).textContent=String(value)};
 const ns="http://www.w3.org/2000/svg";
 function svg(tag,attrs){const s=document.createElementNS(ns,tag);for(const [k,v] of Object.entries(attrs))s.setAttribute(k,String(v));return s}
 function el(tag,cls,value){const n=document.createElement(tag);if(cls)n.className=cls;if(value!==undefined)n.textContent=String(value);return n}
 const samples=[{label:"Neutral",duration:3,frames:128,scores:[82,8,6,4],amp:40},{label:"Happy",duration:3.6,frames:152,scores:[9,86,3,2],amp:56},{label:"Sad",duration:4.2,frames:178,scores:[10,4,81,5],amp:28},{label:"Angry",duration:2.8,frames:118,scores:[4,7,5,84],amp:62}];
 const labels=["Neutral","Happy","Sad","Angry"];
 function render(index){
  const s=samples[index]||samples[0],conf=Math.max(...s.scores);
  put("sed-duration",s.duration.toFixed(1)+" s");put("sed-frames",s.frames);put("sed-confidence",conf+"%");put("sed-label",s.label);put("sed-score",conf+"% sample confidence");put("sed-mid",(s.duration/2).toFixed(1)+" s");put("sed-end",s.duration.toFixed(1)+" s");
  let d="";for(let i=0;i<=400;i++){const e=.2+.8*Math.abs(Math.sin(i*.023+index)),a=Math.sin(i*.59+index)+.35*Math.sin(i*1.51)+.17*Math.cos(i*2.35),y=75+a*s.amp*e*.65;d+=(i?"L":"M")+i+" "+y.toFixed(2)+" "}$("sed-wave").setAttribute("d",d);
  const heat=$("sed-heat"),fragment=document.createDocumentFragment();
  for(let r=0;r<40;r++)for(let c=0;c<64;c++){const v=(Math.sin(c*.21+r*.18+index*1.3)+Math.cos(c*.08-r*.35)+2)/4;fragment.append(svg("rect",{x:c*6.25,y:r*5,width:6.3,height:5.1,fill:"hsl("+(250-v*65)+" "+(45+v*35)+"% "+(13+v*62)+"%)"}))}
  heat.replaceChildren(fragment);
  const probs=$("sed-probabilities");probs.replaceChildren();
  labels.forEach((label,i)=>{const row=el("div","sed-prob-row"),track=el("div","sed-prob-track"),bar=el("div","sed-prob-fill");bar.style.width=s.scores[i]+"%";track.setAttribute("aria-hidden","true");track.append(bar);row.append(el("span","",label),track,el("span","",s.scores[i]+"%"));probs.append(row)});
  const events=["Synthetic sample selected","Illustrative waveform prepared","40-coefficient example feature map generated","Fixed-length preprocessing represented","Predefined sample prediction displayed"];
  $("sed-events").replaceChildren(...events.map((event,i)=>{const row=el("div","sed-event");row.append(el("span","","STEP 0"+(i+1)),el("span","",event));return row}));
  put("sed-state","● Sample demonstration complete");
 }
 $("sed-run").addEventListener("click",()=>render(Number($("sed-sample").value)));render(0);
 function drawLength(){
  const n=Number($("sed-length-slider").value),target=128;
  put("sed-input-length",n);put("sed-input-shape","40 × "+n);
  put("sed-shape-state",n<target?"Padding required":n>target?"Truncation required":"Target length matched");
  put("sed-shape-desc",n<target?"Add "+(target-n)+" illustrative padding frames to reach 128.":n>target?"Remove "+(n-target)+" illustrative excess frames to reach 128.":"The illustrative input already has 128 frames.");
  const input=$("sed-input-seq"),output=$("sed-output-seq");input.replaceChildren();output.replaceChildren();
  for(let i=0;i<28;i++){const a=el("span");a.dataset.kind=i<n/8?(i>=target/8?"excess":"real"):"empty";input.append(a)}
  for(let i=0;i<16;i++){const a=el("span");a.dataset.kind=i<n/8?"real":"padding";output.append(a)}
 }
 $("sed-length-slider").addEventListener("input",drawLength);drawLength();
})();

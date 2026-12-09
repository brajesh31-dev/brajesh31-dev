/* Interactive conceptual XR presentation. No live site embedding or media claims. */
(() => {
 const page=document.querySelector(".ax-page");if(!page)return;
 const $=id=>document.getElementById(id),put=(id,value)=>{$(id).textContent=value};
 const routes=[
 ["Home","Experience a world beyond ordinary.","Discover the idea of immersive digital experiences through an illustrative studio landing page."],
 ["Services","Immersive ideas. Creative solutions.","A conceptual overview of the studio services page."],
 ["Work","Creativity in motion.","An illustrative project exhibition and creative work presentation."],
 ["Industries","New possibilities across industries.","Explore the idea of organizing XR experiences by industry."],
 ["Case studies","From concept to experience.","An illustrative case-study layout explaining project context and approach."],
 ["Contact","Start the next experience.","A conceptual entry point for professional inquiries and collaboration."]
 ];
 let device="desktop",route=0,slide=0;
 const select=(selector,selected)=>page.querySelectorAll(selector).forEach(b=>b.setAttribute("aria-pressed",String(b===selected)));
 const caption=()=>put("ax-device-label",device[0].toUpperCase()+device.slice(1)+" preview · "+routes[route][0]+" page concept · Animated route transitions");
 page.querySelectorAll("[data-ax-device]").forEach(b=>b.addEventListener("click",()=>{device=b.dataset.axDevice;$("ax-browser").dataset.device=device;select("[data-ax-device]",b);caption()}));
 page.querySelectorAll("[data-ax-route]").forEach(b=>b.addEventListener("click",()=>{route=Number(b.dataset.axRoute);const r=routes[route];select("[data-ax-route]",b);put("ax-address","Illustrative page / "+r[0]);put("ax-route-label","Concept / "+r[0]);put("ax-route-title",r[1]);put("ax-route-desc",r[2]);const body=$("ax-mockbody");body.classList.remove("ax-enter");void body.offsetWidth;body.classList.add("ax-enter");caption()}));
 const slides=[
 ["Spatial experience","Illustrative visual content for an immersive media presentation.",'<g fill="none" stroke="#ad91fa" stroke-width="2"><ellipse cx="200" cy="120" rx="120" ry="55" transform="rotate(-25 200 120)"/><ellipse cx="200" cy="120" rx="120" ry="55" transform="rotate(30 200 120)"/><circle cx="200" cy="120" r="82"/></g><circle cx="200" cy="120" r="48" fill="#8864dc"/><circle cx="200" cy="120" r="23" fill="#c8b2ff"/>'],
 ["Augmented interaction","Conceptual spatial interface and overlay presentation.",'<g fill="#282341" stroke="#ba9aff" stroke-width="2"><rect x="95" y="42" width="210" height="156"/><rect x="115" y="63" width="170" height="114" fill="#54418a"/></g><path d="M200 77l47 28v54l-47 28-47-28v-54Z" fill="#a483f5" stroke="#d4c1ff"/><g fill="none" stroke="#d4c1ff"><path d="M200 77v110M153 105l94 54M247 105l-94 54"/></g>'],
 ["Immersive storytelling","Conceptual media frame demonstrating a different visual composition.",'<g fill="none" stroke="#a98af9" stroke-width="2"><path d="M40 200L200 38 360 200Z"/><path d="M80 200L200 78 320 200Z"/><path d="M120 200L200 118 280 200Z"/></g><circle cx="200" cy="122" r="30" fill="#d0baff"/><path d="M0 200H400" stroke="#9275db"/>']
 ];
 function draw(){const [title,description,svg]=slides[slide];put("ax-slide-num","Frame 0"+(slide+1)+" / 03");put("ax-slide-title",title);put("ax-slide-desc",description);$("ax-frame").innerHTML=svg;page.querySelectorAll("[data-ax-slide]").forEach(b=>b.setAttribute("aria-pressed",String(Number(b.dataset.axSlide)===slide)))}
 page.querySelectorAll("[data-ax-slide]").forEach(b=>b.addEventListener("click",()=>{slide=Number(b.dataset.axSlide);draw()}));
 $("ax-prev").addEventListener("click",()=>{slide=(slide+slides.length-1)%slides.length;draw()});
 $("ax-next").addEventListener("click",()=>{slide=(slide+1)%slides.length;draw()});draw();
})();

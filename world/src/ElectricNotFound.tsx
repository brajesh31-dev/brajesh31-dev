import {useEffect,useMemo,useRef} from "react";
import {notFoundPage} from "../site-information/not-found";
import {wireNotFound} from "../site-information/not-found-controls.js";
import "../site-information/not-found.css";
export function ElectricNotFound({paused,hash}:{paused:boolean;hash:string}){
 const root=useRef<HTMLElement>(null);
 const html=useMemo(()=>({__html:notFoundPage(new URL(import.meta.env.BASE_URL,window.location.origin).href)}),[]);
 useEffect(()=>{
  const page=root.current?.querySelector<HTMLElement>(".nf-page");
  if(!page)return;
  const release=wireNotFound(page,hash);
  const previous=document.title;
  document.title="Page not found · Brajesh Kumar";
  const robots=document.createElement("meta");robots.name="robots";robots.content="noindex, follow";document.head.append(robots);
  return()=>{release();document.title=previous;robots.remove()};
 },[hash,html]);
 return <main id="main-content" ref={root} className={paused?"nf-paused":""} dangerouslySetInnerHTML={html}/>;
}

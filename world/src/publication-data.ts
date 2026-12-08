import {publications} from "./knowledge-data";
// Venue and year are transcribed from the original cover artwork, not verified bibliographic records.
const coverMetadata=[["IEEE Access","IEEE","2025","Cloud & Machine Learning","Scaling machine learning workflows using cloud technologies and DevOps.","☁"],["IEEE ICECMSN","IEEE","2026","AI & Software Delivery","Intelligent automation in continuous software delivery pipelines.","⇄"],["Elsevier","Elsevier","2026","Network Security & IoMT","Secure communication protocols for multimedia things.","◇"],["IEEE ICECMSN","IEEE","2026","Renewable Energy & Forecasting","Machine learning for solar output forecasting and PV performance.","☀"],["IEEE AIDE","IEEE","2025","Computational Chemistry","Random Forest and SVM applied to chemical reaction prediction.","⬡"]] as const;
export const publicationVolumes=publications.map(([title,topic],index)=>{
 const [venue,publisher,year,subject,description,symbol]=coverMetadata[index];
 return {index,title,topic,venue,publisher,year,subject,description,symbol,asset:"volume-"+(index+1)+".svg"};
});
export const publicationAnchor=(index:number)=>"pl-volume-"+index;
export const publicationRepository="https://github.com/brajesh31-dev/brajesh31-dev";
export const publicationAssetPath="assets/publication-library/";

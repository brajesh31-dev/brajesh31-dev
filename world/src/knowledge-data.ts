// Journal cards are derived from the same README block maintained by the Medium workflow.
import readme from "../../README.md?raw";
import researchSignals from "../../profile-system/data/public/research-signals.json";

export const researchMetrics=researchSignals.metrics;
const block=readme.match(/<!-- BLOG-POST-LIST:START -->([\s\S]*?)<!-- BLOG-POST-LIST:END -->/)?.[1]??"";
const decode=(value:string)=>value.replace(/&quot;/g,'"').replace(/&#39;|&apos;/g,"'").replace(/&lt;/g,"<").replace(/&gt;/g,">").replace(/&amp;/g,"&");
export const journalArticles=[...block.matchAll(/<a\s+href="([^"]+)"[^>]*>\s*<img\s+src="\.\/(profile-system\/generated\/engineering-journal\/article-\d+\.svg)"[^>]*\balt="([^"]+)"[^>]*\/?>\s*<\/a>/g)].flatMap(match=>{
  const title=decode(match[3]),url=decode(match[1]);
  try{const parsed=new URL(url);if(parsed.protocol!=="https:"||!(parsed.hostname==="medium.com"||parsed.hostname.endsWith(".medium.com")))return [];}catch{return [];}
  const category=/\bmcp\b/i.test(title)?"AI systems":/api|email/i.test(title)?"Backend architecture":/cron|uber/i.test(title)?"Distributed systems":"Technical writing";
  return [{title,url,category,art:match[2]}];
});
export const researchModules=[
 ["Transformer — English to Hindi","Supplied corpus specification: 1.36 million sentence pairs.",["Encoder-decoder","Attention","Translation"]],
 ["Custom GPT and BPE","Supplied specification: a 12-million-parameter GPT with custom BPE tokenizer.",["Tokenization","Autoregressive modeling"]],
 ["Whisper","Audio front-end and English/Hindi WER and CER evaluation.",["Speech recognition","WER","CER"]],
 ["Conformer and RNN-T","Streaming ASR, transducer loss and beam search.",["Streaming ASR","Beam search"]],
 ["LLM optimization","LLM.int8, GPTQ, FlashAttention, Qwen2.5-0.5B and Triton.",["Quantization","Efficient inference"]],
 ["Language model alignment","LoRA, DPO and GRPO for Hindi alignment.",["Fine-tuning","Alignment"]],
 ["Speculative decoding","Speculative decoding with reference to Leviathan et al. (2023), Algorithm 1.",["Draft model","Verification"]],
] as const;
export const publications=[
 ["A comprehensive review on scaling machine learning workflows using cloud technologies and DevOps","ML / Cloud / DevOps"],
 ["AI-Driven DevOps for intelligent automation in continuous software delivery pipelines","AI / Continuous delivery"],
 ["Secure communication protocols for multimedia things in IoMT","Security / IoMT"],
 ["Scalable machine learning solutions for solar energy output forecasting and PV performance improvement","ML / Renewable energy"],
 ["Inorganic chemical reaction predictor using Random Forest and SVM","Machine learning / Chemistry"],
] as const;
export const researchFrontiers=[
 ["Retrieval-Augmented Generation","Ground model responses in retrieved knowledge."],
 ["Mixture of Experts","Explore sparse expert routing and model efficiency."],
 ["Vision Transformers","Study transformer-based visual representations."],
 ["Diffusion Models","Explore generative modeling architectures."],
 ["PagedAttention & KV cache","Investigate memory-efficient language model serving."],
] as const;

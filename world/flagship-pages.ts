import type { Plugin } from "vite";
import collection from "../profile-system/data/public/flagship-projects.json";

const base = "https://brajesh31-dev.github.io/brajesh31-dev/";
const gallery = base + "flagship-projects/";
const escape = (value: string) => value.replace(/[&<>"']/g, character =>
  ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[character] ?? character));
const htmlLink = (url: string, label: string) => `<a href="${escape(url)}">${escape(label)}</a>`;
const jsonLd = (value: object) => JSON.stringify(value).replace(/</g, "\\u003c");

const style = `color-scheme:dark light;--bg:#0d1117;--fg:#e6edf3;--panel:#161b22;--accent:#58a6ff;background:var(--bg);color:var(--fg);font:16px/1.6 system-ui`;
const css = `:root{${style}} @media(prefers-color-scheme:light){:root{--bg:#f6f8fa;--fg:#1f2328;--panel:#fff;--accent:#0756a0}} main{max-width:56rem;margin:0 auto;padding:2rem 1.25rem 4rem} h1{line-height:1.15} a{color:var(--accent)} section,article{background:var(--panel);padding:1rem 1.25rem;margin-block:1rem;border:1px solid #77818b45;border-radius:.65rem} img{display:block;max-width:100%;height:auto;margin-block:1.25rem} small{letter-spacing:.09em;text-transform:uppercase} nav{display:flex;gap:1rem;flex-wrap:wrap} li{margin-bottom:.35rem}`;

function page(title: string, description: string, url: string, schema: object, main: string) {
  return `<!doctype html>
<html lang="en"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${escape(title)}</title>
<meta name="description" content="${escape(description)}">
<link rel="canonical" href="${escape(url)}">
<meta property="og:type" content="website">
<meta property="og:title" content="${escape(title)}">
<meta property="og:description" content="${escape(description)}">
<meta property="og:url" content="${escape(url)}">
<meta name="twitter:card" content="summary">
<script type="application/ld+json">${jsonLd(schema)}</script>
<style>${css}</style>
</head><body><main>
<nav aria-label="Project navigation">${htmlLink(base + "#projects", "Developer Universe Projects")} ${htmlLink(gallery, "Flagship Projects")}</nav>
${main}
</main></body></html>\n`;
}

export function flagshipPages(): Plugin {
  return {
    name: "flagship-public-pages",
    generateBundle() {
      // The profile workflow owns this dataset. Static HTML and React both
      // consume it so that tags, project links and copy cannot diverge.
      const person = { "@type": "Person", "@id": collection.portfolio + "#brajesh-kumar",
        name: collection.owner, url: collection.portfolio, sameAs: [collection.github] };
      const records = collection.projects.map(project => ({
        "@type": "CreativeWork", name: project.name, description: project.description,
        about: project.category, url: gallery + project.id + "/",
      }));
      const items = collection.projects.map(project => `<article>
<small>${escape(project.category)}</small><h2>${htmlLink(gallery + project.id + "/", project.name)}</h2>
<p>${escape(project.description)}</p></article>`).join("\n");
      this.emitFile({ type: "asset", fileName: "flagship-projects/index.html",
        source: page("Flagship Projects · Brajesh Kumar", collection.introduction, gallery,
          { "@context": "https://schema.org", "@type": "CollectionPage", name: "Flagship Projects",
            about: person, mainEntity: { "@type": "ItemList", itemListElement: records.map((item, index) =>
              ({ "@type": "ListItem", position: index + 1, item })) } },
          `<h1>Flagship Projects</h1><p>${escape(collection.introduction)}</p>${items}`) });
      for (const project of collection.projects) {
        const url = gallery + project.id + "/";
        const list = (items: string[]) => `<ul>${items.map(item => `<li>${escape(item)}</li>`).join("")}</ul>`;
        this.emitFile({ type: "asset", fileName: `flagship-projects/${project.id}/index.html`,
          source: page(project.seoTitle, project.seoDescription, url,
            { "@context": "https://schema.org", "@graph": [person,
              { "@type": "WebPage", url, mainEntity: { "@type": "CreativeWork", name: project.name,
                description: project.description, about: project.category }, about: { "@id": person["@id"] } }] },
            `<small>${escape(project.category)}</small><h1>${escape(project.name)}</h1><p>${escape(project.description)}</p>
<img alt="${escape(project.name)} conceptual technical illustration" src="${escape(project.artwork)}" width="620" height="352">
<section><h2>Documented contribution</h2><p>${escape(project.contribution)}</p></section>
<section><h2>Technologies</h2>${list(project.technologies)}<h2>Highlights</h2>${list(project.highlights)}</section>
<p>${htmlLink(project.destination, "Explore Project")} · ${htmlLink(project.atlas, "README Project Atlas")} · ${htmlLink(collection.portfolio, "Portfolio")}</p>`) });
      }
      const urls = [base, gallery, ...records.map(record => record.url)];
      this.emitFile({ type: "asset", fileName: "sitemap.xml",
        source: `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">${urls.map(url => `<url><loc>${escape(url)}</loc></url>`).join("")}</urlset>\n` });
      this.emitFile({ type: "asset", fileName: "data/flagship-projects.json", source: JSON.stringify(collection) + "\n" });
    },
  };
}

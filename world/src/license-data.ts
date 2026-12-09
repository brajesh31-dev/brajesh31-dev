import licenseText from "../../LICENSE?raw";
import manifest from "../../profile-system/ASSET_MANIFEST.json";
import packages from "../package.json";
export const repository="https://github.com/brajesh31-dev/brajesh31-dev";
export const source=(path:string)=>repository+"/blob/main/"+path;
export const license=source("LICENSE");
export const iconNotice=source("profile-system/resources/icons/platforms/SIMPLE-ICONS-LICENSE.md");
export const assetManifest=source("profile-system/ASSET_MANIFEST.json");
export const fullLicense=licenseText;
export const assetCount=manifest.assets.length;
export const copyright=licenseText.match(/^Copyright[^\n]+/m)?.[0]??"See the canonical license";
export const dependencyNames=Object.keys({...packages.dependencies,...packages.devDependencies});
export const materialTypes=["Original covered code or documentation","Image, GIF or artwork under assets/","Simple Icons platform SVG","Generated contribution visual","External badge or linked service","Personal photograph"] as const;
export const guidance=[
 ["MIT — within stated scope","Use, modification and redistribution are permitted for original material covered by MIT. Preserve the copyright and permission notices in copies or substantial portions.",license],
 ["Verify asset-specific rights","The repository license excludes assets/ unless a separate notice grants rights. Establish provenance and permission before copying.",license],
 ["Separate CC0 notice","The repository contains a Simple Icons CC0 notice. Verify its applicability to the particular icon; trademark rights are not waived by CC0.",iconNotice],
 ["Generator and data rights apply","A generated file is not automatically MIT-licensed. Review the generator, incorporated materials and underlying data rights.",license],
 ["Provider terms apply","External badges, images, feeds and linked services are outside the repository MIT grant. Consult the relevant provider.",license],
 ["Permission and personal rights","The repository license does not waive privacy, publicity or personality rights in photographs. Obtain appropriate rights before reuse.",license]
] as const;
export const categories=["All","Original work","Separate notice","Generated","External","Review required"] as const;
export const records=[
 ["Original documentation and configuration","Original work","MIT / Defined scope","LICENSE","The recorded copyright holder is Brajesh Kumar. Keep the copyright and permission notices when redistributing covered material.",license],
 ["Original profile text","Original work","Author attribution / Scope applies","README.md","Original text remains attributable to its author. Embedded external material retains provider terms.",license],
 ["Simple Icons platform icons","Separate notice","CC0 1.0 notice","profile-system/resources/icons/platforms/","Verify the notice applies to the icon and review trademark restrictions.",iconNotice],
 ["Repository visual assets","Review required","No blanket MIT grant","assets/","Images, logos, badges and animations are not automatically covered. Check separate permission and provenance.",license],
 ["Generated profile artwork","Generated","Verify generator and source rights","profile-system/generated/","The asset manifest records technical metadata, not a universal license.",assetManifest],
 ["3D contribution graphics","Generated","Verify upstream terms","profile-3d-contrib/","The repository does not claim ownership of the generator or every incorporated element.",license],
 ["Contribution snake graphics","Generated","Third-party generator terms","output/","Check the action license and applicable data and mark rights.",license],
 ["Thoughtworks GIF","Review required","Provenance not established","thoughtworks-gif_dribbble.gif","The canonical license explicitly does not establish redistribution permission for this image.",license],
 ["External badges and feeds","External","Provider terms","Linked services","Linked resources are outside the repository MIT grant.",license],
 ["Website software dependencies","External","Dependency-specific licenses","world/package.json","Declared packages retain their own upstream terms. Review the actual distribution and notices.",source("world/package.json")],
 ["Personal photographs","Review required","Personal and image rights","Portrait and profile material","Copyright, privacy and publicity rights must be considered independently.",license]
] as const;
export const checklist=[
 ["Identify the material","Confirm which files are being reused."],
 ["Verify license scope","Check the canonical license and separate notices."],
 ["Preserve required notices","Keep applicable copyright and permission text."],
 ["Review external dependencies","Check upstream materials and licenses."],
 ["Respect personal and trademark rights","Verify separate permissions where applicable."],
 ["Document provenance","Keep source links and records of applicable rights."]
] as const;
export const formats=["Markdown","Plain text","HTML"] as const;
export type Format=typeof formats[number];
const htmlEscape=(s:string)=>s.replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]??c));
const mdEscape=(s:string)=>s.replace(/[\\`*_{}\[\]()#+.!<>|]/g,"\\$&");
export function attribution(name:string,format:Format){
 const project=name.trim()||"My project";
 if(format==="HTML")return "<p>"+htmlEscape(project)+' references original covered material from <a href="'+repository+'">Developer Universe</a>, authored by Brajesh Kumar.</p>\n<p>License: <a href="'+license+'">MIT — stated scope</a>. Preserve the full required notices.</p>';
 if(format==="Markdown")return "### Source attribution\n\n"+mdEscape(project)+" references original covered material from [Developer Universe]("+repository+"), authored by Brajesh Kumar (@brajesh31-dev).\n\nLicense: [MIT — stated scope]("+license+"). Preserve the full required notices.";
 return project+" references original covered material from Developer Universe.\nAuthor: Brajesh Kumar (@brajesh31-dev)\nSource: "+repository+"\nLicense: "+license+"\nPreserve the full required notices.";
}

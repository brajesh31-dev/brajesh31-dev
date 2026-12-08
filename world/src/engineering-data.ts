// Page 12: canonical engineering documentation and public evidence links.
export const engineeringRepo="https://github.com/brajesh31-dev/brajesh31-dev";
export const engineeringDocs=engineeringRepo+"/blob/main/profile-system/documentation/engineering/";
export const engineeringArt="profile-system/generated/engineering/";
export const disciplines=[
 ["How I design","Requirements, modularity, scalability and architecture.","design","how-i-design/dark/architecture.svg","System Design Blueprint","how-i-design.md","ARCHITECTURE"],
 ["How I ship","Continuous integration, release delivery and verification.","delivery","how-i-ship/dark/pipeline.svg","Enterprise GitOps Delivery Pipeline","how-i-ship.md","DELIVERY"],
 ["How I secure","Defense in depth, prevention and incident response.","security","how-i-secure/dark/security.svg","Defense-in-Depth Security Architecture","how-i-secure.md","SECURITY"],
 ["How I innovate","Research, prototyping and iterative evaluation.","innovation","how-i-innovate/dark/innovation.svg","Research and Innovation Lab","how-i-innovate.md","RESEARCH"],
 ["How I make decisions","Evidence-driven trade-offs and purposeful design.","decisions","how-i-make-decisions/dark/decision-framework.svg","Engineering Decision Framework","how-i-make-decisions.md","TRADE-OFFS"],
] as const;
export const designPrinciples=[["Modularity","Reusable components"],["Scalability","Growth-ready design"],["Security","Controlled boundaries"],["Maintainability","Clear system structure"]] as const;
export const deliveryStages=[
 ["Continuous Integration","Gate changes before merging: secret scanning, unit tests, code quality, dependency checks and policy-as-code.",["Gitleaks","pytest / Jest","SonarQube","Trivy","Kyverno"]],
 ["Release & GitOps","Build and release artifacts. Git acts as the desired-state source in the illustrative pull-based delivery model.",["Immutable digests","GitOps","Release artifacts"]],
 ["Verify & Self-Heal","Observe deployed systems, verify intended state and support recovery when deviations occur.",["Verification","Monitoring","Recovery"]],
] as const;
export const securityPrinciples=[["Secure coding","Input validation · safe defaults"],["Secret detection","Credentials · secret scanning"],["Dependency security","SCA · vulnerability management"],["Supply-chain integrity","SBOM · signing · provenance"],["Identity & access","Least privilege · authorization"],["Infrastructure security","Isolation · policy controls"],["Security monitoring","Logs · alerts · detection"],["Incident response","Containment · recovery · RCA"]] as const;
export const innovationSteps=[["Identify","Real-world problem"],["Investigate","Existing solutions"],["Research","Emerging technologies"],["Prototype","Proof of concept"],["Experiment","Alternative approaches"],["Evaluate","Results & evidence"],["Refine","Iterative improvements"],["Apply","Practical applications"]] as const;
export const decisionCriteria=[["Performance","Speed & efficiency"],["Scalability","Growth & capacity"],["Reliability","Stability & resilience"],["Security","Risk & protection"],["Maintainability","Long-term development"],["Complexity","Simplicity & clarity"],["Cost","Resource efficiency"],["User Experience","Practical usability"]] as const;
export const evidence=[
 ["Automation","automation","Delivery","Public GitHub Actions history.",engineeringRepo+"/actions"],
 ["Validation","validation","Quality","Repository validation suites and scope checks.",engineeringRepo+"/tree/main/profile-system/validation"],
 ["Open Source","open-source","Community","Public owned repositories.","https://github.com/brajesh31-dev?tab=repositories"],
 ["Deployment","deployment","Delivery","Public GitHub Pages deployment.","#home"],
 ["Releases","releases","Delivery","Public release documentation.",engineeringDocs+"public-releases.md"],
 ["Packages","packages","Community","Registry-verified npm package records.",engineeringDocs+"published-packages.md"],
 ["Documentation","documentation","Quality","Public architecture and maintenance documentation.",engineeringRepo+"/tree/main/profile-system/documentation/engineering"],
 ["Research","research","Research","Public project evidence. Publication and benchmark claims require independent sources.",engineeringDocs+"research-evidence.md"],
] as const;
export const engineeringDocuments=[
 ["Engineering overview","What I work on and how I build","README.md"],
 ["System design","Architecture and design principles","how-i-design.md"],
 ["Software delivery","Delivery and release framework","how-i-ship.md"],
 ["GitOps interpretation","Context for the illustrative pipeline","gitops-interpretation.md"],
 ["Security engineering","Defense-in-depth principles","how-i-secure.md"],
 ["Research & innovation","Experimental engineering approach","how-i-innovate.md"],
 ["Engineering decisions","Context and trade-offs","how-i-make-decisions.md"],
 ["Public proof of work","Engineering in Practice evidence","engineering-in-practice.md"],
] as const;

import flagship from "../../profile-system/data/public/flagship-projects.json";

export type Project = {
  id: string;
  title: string;
  description: string;
  url: string;
  category: string;
  technologies: string[];
  highlights: string[];
};

export const projects: Project[] = flagship.projects.map(project => ({
  id: project.id,
  title: project.name,
  description: project.description,
  url: project.destination,
  category: project.category,
  technologies: project.technologies,
  highlights: project.highlights,
}));

export const technologies = [
  ["Python", "Languages", ["AI / ML", "Backend", "Automation"]],
  ["TypeScript", "Languages", ["Frontend", "Full-Stack"]],
  ["React", "Frontend", ["TypeScript", "Vite"]],
  ["Flask", "Backend", ["Python", "APIs"]],
  ["PyTorch", "AI / ML", ["Python", "Deep Learning"]],
  ["OpenTelemetry", "DevOps", ["Observability", "Agents"]],
  ["Docker", "Cloud & DevOps", ["Automation", "Deployment"]],
  ["GitHub Actions", "Developer Tools", ["CI/CD", "Automation"]],
  ["MongoDB", "Databases", ["Node.js", "Full-Stack"]],
  ["MySQL", "Databases", ["PHP", "REST APIs"]],
  ["LangGraph", "Generative AI", ["Agents", "Python"]],
  ["XR / AR", "Emerging", ["Web", "Spatial computing"]],
] as const;

export const locations: [string, string, string, ViewTarget][] = [
  ["AI Research Lab", "Models, agents, vision and intelligent automation", "AI / ML", "projects"],
  ["Full-Stack HQ", "Products, APIs, databases and dependable delivery", "Full-Stack", "projects"],
  ["Cloud & DevOps City", "Containers, CI/CD, observability and deployment", "Cloud", "control"],
  ["Open Source Forest", "Community, collaboration and contribution trails", "Community", "contributions"],
  ["Project Harbor", "Ten flagship systems anchored in real repositories", "Projects", "projects"],
  ["Community Village", "Writing, social links and collaboration", "Community", "knowledge"],
  ["Data Observatory", "Languages, repositories and transparent analytics", "Analytics", "analytics"],
  ["Tools Workshop", "Developer experience, automation and terminal workflows", "Tools", "control"],
  ["Security Fortress", "Defensive engineering and self-healing systems", "Security", "projects"],
  ["Innovation Island", "Experiments and future ideas, clearly marked as plans", "Future lab", "journey"],
] ;

type ViewTarget = "world" | "projects" | "control" | "contributions" | "knowledge" | "analytics" | "journey";

export const journey: [string, string, string[]][] = [
  ["Learning foundations", "Build fundamentals and keep learning in public.", ["Python", "JavaScript", "Git"]],
  ["Programming & problem solving", "Turn problems into structured, testable solutions.", ["APIs", "Algorithms", "SQL"]],
  ["Full-stack engineering", "Ship interfaces, services, authentication and data flows.", ["React", "Flask", "PHP", "MySQL"]],
  ["AI & machine learning", "Explore vision, audio, models and practical inference.", ["PyTorch", "TensorFlow", "scikit-learn"]],
  ["Project development", "Move from concept through architecture, build and deployment.", ["Docker", "Vite", "REST APIs"]],
  ["Open source", "Contribute to shared tools, communities and public projects.", ["GitHub", "Actions", "GSSoC"]],
  ["Developer community", "Connect people, platforms and learning experiences.", ["XR", "Ambassador Portal", "Writing"]],
  ["Product engineering", "Balance useful design, reliable systems and iteration.", ["Observability", "Automation", "UX"]],
  ["Research & innovation", "Prototype emerging ideas without overstating outcomes.", ["Agents", "XR", "Security"]],
  ["Future exploration", "A planning lane, not a claim about completed work.", ["New experiments", "Open questions"]],
];

export const achievements = [
  ["Certifications", "AWS certifications and GitHub Copilot badge", "https://github.com/brajesh31-dev"],
  ["Open source", "GSSoC badges and Holopin achievement wall", "https://holopin.io/@brajesh31"],
  ["Technical", "Custom badges, Postman, Snowflake and Git Explorer", "https://github.com/brajesh31-dev"],
  ["Community", "Collaboration and ambassador initiatives", "https://bharatxr.co/"],
  ["Events", "Hack-Web3Conf 2024 participation badge", "https://github.com/brajesh31-dev"],
];

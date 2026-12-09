import wakaConfig from "../../profile-system/config/integrations/wakatime.json";
export const contactLinks: [string,string,string][] = [
 ["Portfolio","↗","https://brajesh31.com"],["GitHub","GH","https://github.com/brajesh31-dev"],["LinkedIn","in","https://www.linkedin.com/in/brajesh31/"],
 ["YouTube","▶","https://www.youtube.com/@lifebetweencommit"],["X","𝕏","https://x.com/lord_Brajesh"],["Medium","M","https://medium.com/@brajesh31"],
 ["AI Atlas","A","https://getaiatlas.com/u/brajesh31-dev"],["Instagram","◎","https://www.instagram.com/_brajesh31/"],["WakaTime","W",wakaConfig.profileUrl]
];
export const professionalContact="https://brajesh31.com/#contact";
export const collaborationTopics=[
 ["Open-source collaboration","⌘","Developer libraries, reusable components, tooling, documentation and community-driven engineering.","Let's contribute"],
 ["AI & research","✳","Intelligent agents, machine learning, model architectures and practical AI research.","Discuss research"],
 ["Engineering opportunities","▥","Software engineering roles, internships and meaningful technical challenges.","Explore opportunities"],
 ["Hackathons & innovation","⚡","Interdisciplinary teams, ambitious prototypes and collaborative problem-solving.","Build a team"],
 ["Speaking & communities","◉","Technical sessions, developer events, workshops and emerging technology.","Discuss an event"],
 ["Project collaboration","↗","Explore a software product, engineering experiment or creative digital experience.","Share an idea"]
] as const;

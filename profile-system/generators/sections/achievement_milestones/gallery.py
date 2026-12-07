"""Original badge artwork only; use verified local copies when available."""
from html import escape
from pathlib import Path
from urllib.parse import unquote
BADGES=[
  {
    "source": "assets/Adventurer%20Badge.png",
    "alt": "Adventurer badge",
    "local": "assets/Adventurer%20Badge.png"
  },
  {
    "source": "assets/Champion%20Badge.png",
    "alt": "Champion badge",
    "local": "assets/Champion%20Badge.png"
  },
  {
    "source": "assets/Conqurer%20Badge.png",
    "alt": "Conqurer badge",
    "local": "assets/Conqurer%20Badge.png"
  },
  {
    "source": "assets/Explorer%20Badge.png",
    "alt": "Explorer badge",
    "local": "assets/Explorer%20Badge.png"
  },
  {
    "source": "assets/Innovator%20Bage.png",
    "alt": "Innovator badge",
    "local": "assets/Innovator%20Bage.png"
  },
  {
    "source": "assets/Postman%20Badge.png",
    "alt": "Postman badge",
    "local": "assets/Postman%20Badge.png"
  },
  {
    "source": "assets/Summit%20Seeker%20Badge.png",
    "alt": "Summit Seeker badge",
    "local": "assets/Summit%20Seeker%20Badge.png"
  },
  {
    "source": "assets/Trailblazer%20Badge.png",
    "alt": "Trailblazer badge",
    "local": "assets/Trailblazer%20Badge.png"
  },
  {
    "source": "assets/Hands-on%20collab.png",
    "alt": "Hands-on Collab badge",
    "local": "assets/Hands-on%20collab.png"
  },
  {
    "source": "assets/Hand-on%20Snowflake.png",
    "alt": "Hands-on Snowflake badge",
    "local": "assets/Hand-on%20Snowflake.png"
  },
  {
    "source": "assets/8.png",
    "alt": "Dragon badge",
    "local": "assets/8.png"
  },
  {
    "source": "assets/assertion-XkuMujUWTASFmoCJW7fpVw.png",
    "alt": "Assertion badge",
    "local": "assets/assertion-XkuMujUWTASFmoCJW7fpVw.png"
  },
  {
    "source": "assets/Git%20Explorer.png",
    "alt": "Git Explorer badge",
    "local": "assets/Git%20Explorer.png"
  },
  {
    "source": "assets/Hack-Web3Conf%202024%20Badge%20(2).png",
    "alt": "Hack-Web3Conf 2024 badge",
    "local": "assets/Hack-Web3Conf%202024%20Badge%20(2).png"
  },
  {
    "source": "https://images.credly.com/size/680x680/images/00634f82-b07f-4bbd-a6bb-53de397fc3a6/image.png",
    "alt": "AWS Certified Cloud Practitioner — GitHub profile",
    "local": "assets/achievement-museum/aws-cloud-practitioner.png"
  },
  {
    "source": "https://images.credly.com/size/680x680/images/0e284c3f-5164-4b21-8660-0d84737941bc/image.png",
    "alt": "AWS Certified Solutions Architect - Associate — GitHub profile",
    "local": "assets/achievement-museum/aws-solutions-architect-associate.png"
  },
  {
    "source": "https://images.credly.com/size/680x680/images/b9feab85-1a43-4f6c-99a5-631b88d5461b/image.png",
    "alt": "AWS Certified Developer - Associate — GitHub profile",
    "local": "assets/achievement-museum/aws-developer-associate.png"
  },
  {
    "source": "https://images.credly.com/size/680x680/images/f0d3fbb9-bfa7-4017-9989-7bde8eaf42b1/image.png",
    "alt": "AWS Certified SysOps Administrator - Associate — GitHub profile",
    "local": "assets/achievement-museum/aws-sysops-administrator-associate.png"
  },
  {
    "source": "https://images.credly.com/size/680x680/images/2d84e428-9078-49b6-a804-13c15383d0de/image.png",
    "alt": "AWS Certified Solutions Architect - Professional — GitHub profile",
    "local": "assets/achievement-museum/aws-solutions-architect-professional.png"
  },
  {
    "source": "assets/github-copilot.png",
    "alt": "GitHub Copilot badge",
    "local": "assets/github-copilot.png"
  },
  {
    "source": "https://github.com/user-attachments/assets/187cf391-9424-4383-997b-2acfc108ec8b",
    "alt": "GSSoC badge 1",
    "local": "assets/achievement-museum/gssoc-01.png"
  },
  {
    "source": "https://github.com/user-attachments/assets/2a31b2c3-7ca9-4df7-bc65-50770cf31890",
    "alt": "GSSoC badge 2",
    "local": "assets/achievement-museum/gssoc-02.png"
  },
  {
    "source": "https://github.com/user-attachments/assets/b5b72892-9ca1-4cee-b07b-ef34b5db205b",
    "alt": "GSSoC badge 3",
    "local": "assets/achievement-museum/gssoc-03.png"
  },
  {
    "source": "https://github.com/user-attachments/assets/46aaaf87-14eb-4d89-8375-66dae77503bf",
    "alt": "GSSoC badge 4",
    "local": "assets/achievement-museum/gssoc-04.png"
  },
  {
    "source": "https://github.com/user-attachments/assets/433e6aed-9ce4-4cf7-bf26-23c5497fae5f",
    "alt": "GSSoC badge 5",
    "local": "assets/achievement-museum/gssoc-05.png"
  },
  {
    "source": "https://github.com/user-attachments/assets/879bfb83-d3c5-40da-a4e2-234197cd2697",
    "alt": "GSSoC badge 6",
    "local": "assets/achievement-museum/gssoc-06.png"
  },
  {
    "source": "https://github.com/user-attachments/assets/6d57b5bf-41ac-4ee7-b69a-7f3d8a45e5d6",
    "alt": "GSSoC badge 7",
    "local": "assets/achievement-museum/gssoc-07.png"
  },
  {
    "source": "https://github.com/user-attachments/assets/19ce29d9-547c-4d3d-a2ef-3260b74ac55b",
    "alt": "GSSoC badge 8",
    "local": "assets/achievement-museum/gssoc-08.png"
  },
  {
    "source": "https://github.com/user-attachments/assets/fe182042-9a8d-4fef-9a66-6978a2377503",
    "alt": "GSSoC badge 9",
    "local": "assets/achievement-museum/gssoc-09.png"
  },
  {
    "source": "https://github.com/user-attachments/assets/ac9c0633-b751-4c3e-80d6-b205427d6146",
    "alt": "GSSoC badge 10",
    "local": "assets/achievement-museum/gssoc-10.png"
  },
  {
    "source": "https://github.com/user-attachments/assets/c017ee12-3947-4ff9-9234-7628ba95d960",
    "alt": "GSSoC badge 11",
    "local": "assets/achievement-museum/gssoc-11.png"
  },
  {
    "source": "https://github.com/user-attachments/assets/d40b4d04-017e-4f39-881e-bbef16f5a097",
    "alt": "GSSoC badge 12",
    "local": "assets/achievement-museum/gssoc-12.png"
  }
]
HOLOPIN="<a href=\"https://holopin.io/@brajesh31\">\n          <img src=\"https://holopin.me/brajesh31\" alt=\"Brajesh Kumar Holopin achievement badges\" width=\"100%\" />\n        </a>"

def available(root,badge):
    return (root/unquote(badge["local"])).is_file()
def rendered_source(root,badge):
    return "./"+badge["local"] if available(root,badge) else badge["source"]
def render(root):
    parts=["## 🏛️ Achievement Museum"]
    def row(indices,width):
        return '<p align="center">\n  '+''.join(f'<img src="{escape(rendered_source(root,BADGES[i]),quote=True)}" alt="{escape(BADGES[i]["alt"],quote=True)}" width="{width}%" />' for i in indices)+'\n</p>'
    parts.extend(("### 🎖️ Technical & Community Achievements",row(range(7),14),row(range(7,14),14),
                  "### ☁️ Cloud & Certification Badge Gallery",row(range(14,20),15),
                  "### 🌱 Open Source — GSSoC",row(range(20,26),15),row(range(26,32),15),
                  "### 📌 Holopin Badge Wall",'<p align="center">\n  '+HOLOPIN+'\n</p>'))
    return "\n\n".join(parts)

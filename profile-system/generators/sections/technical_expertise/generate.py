"""Render both checked-in E13 SVG themes; Python standard library only."""
from pathlib import Path

TEMPLATE = "<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"840\" height=\"452\" viewBox=\"0 0 840 452\" role=\"img\" aria-labelledby=\"title desc\">\n<title id=\"title\">Brajesh Kumar — Technical Expertise</title>\n<desc id=\"desc\">Six technology domains from the existing profile: languages and web, frontend, backend and data, AI and intelligent systems, cloud and delivery, and developer tooling. This is a qualitative overview, not a proficiency score.</desc>\n<defs><linearGradient id=\"base\" x1=\"0\" y1=\"0\" x2=\"1\" y2=\"1\"><stop stop-color=\"@BG@\"/><stop offset=\"1\" stop-color=\"@BG2@\"/></linearGradient></defs>\n<style>.signal{stroke-dasharray:10 22;animation:travel 7s linear infinite}.light{animation:pulse 2.5s ease-in-out infinite}@keyframes travel{to{stroke-dashoffset:-128}}@keyframes pulse{50%{opacity:.35}}@media(prefers-reduced-motion:reduce){.signal,.light{animation:none}}</style>\n<rect x=\"1\" y=\"1\" width=\"838\" height=\"450\" rx=\"13\" fill=\"url(#base)\" stroke=\"@BORDER@\" stroke-width=\"2\"/>\n<g font-family=\"Arial, Helvetica, sans-serif\">\n<text x=\"26\" y=\"28\" fill=\"@A0@\" font-family=\"monospace\" font-size=\"10\" font-weight=\"700\" letter-spacing=\"2\">ENGINEERING STACK / BK</text>\n<text x=\"26\" y=\"57\" fill=\"@TEXT@\" font-size=\"27\" font-weight=\"700\">Technical Expertise</text>\n<text x=\"26\" y=\"78\" fill=\"@MUTED@\" font-size=\"13\">Languages, frameworks and tools across the software lifecycle.</text>\n<g transform=\"translate(685 24)\"><rect width=\"129\" height=\"30\" rx=\"6\" fill=\"@CHIP@\" stroke=\"@BORDER@\"/><circle cx=\"15\" cy=\"15\" r=\"4\" fill=\"@A0@\" class=\"light\"/><text x=\"27\" y=\"19\" font-size=\"10\" fill=\"@TEXT@\" font-family=\"monospace\">6 DOMAINS</text></g>\n<path d=\"M26 93H814\" fill=\"none\" stroke=\"@BORDER@\" stroke-width=\"2\"/><path class=\"signal\" d=\"M26 93H814\" fill=\"none\" stroke=\"@A0@\" stroke-width=\"2\"/>\n<g transform=\"translate(26 108)\"><rect width=\"386\" height=\"90\" rx=\"9\" fill=\"@PANEL@\" stroke=\"@BORDER@\"/><rect x=\"0\" y=\"12\" width=\"3\" height=\"66\" rx=\"1.5\" fill=\"@A0@\"/><rect x=\"14\" y=\"14\" width=\"46\" height=\"46\" rx=\"8\" fill=\"@CHIP@\" stroke=\"@A0@\"/><text x=\"37\" y=\"42\" fill=\"@A0@\" text-anchor=\"middle\" font-size=\"13\" font-weight=\"700\" font-family=\"monospace\">&lt;&gt;</text><text x=\"74\" y=\"24\" fill=\"@TEXT@\" font-size=\"15\" font-weight=\"700\">LANGUAGES &amp; WEB</text><text x=\"74\" y=\"44\" fill=\"@MUTED@\" font-size=\"11.5\">C / C++ / Java / JavaScript / TypeScript</text><text x=\"74\" y=\"62\" fill=\"@MUTED@\" font-size=\"11.5\">Python / Go / Dart / HTML / CSS</text><text x=\"370\" y=\"78\" text-anchor=\"end\" fill=\"@A0@\" font-size=\"9\" font-family=\"monospace\">01</text></g>\n<g transform=\"translate(428 108)\"><rect width=\"386\" height=\"90\" rx=\"9\" fill=\"@PANEL@\" stroke=\"@BORDER@\"/><rect x=\"0\" y=\"12\" width=\"3\" height=\"66\" rx=\"1.5\" fill=\"@A1@\"/><rect x=\"14\" y=\"14\" width=\"46\" height=\"46\" rx=\"8\" fill=\"@CHIP@\" stroke=\"@A1@\"/><text x=\"37\" y=\"42\" fill=\"@A1@\" text-anchor=\"middle\" font-size=\"13\" font-weight=\"700\" font-family=\"monospace\">UI</text><text x=\"74\" y=\"24\" fill=\"@TEXT@\" font-size=\"15\" font-weight=\"700\">FRONTEND ENGINEERING</text><text x=\"74\" y=\"44\" fill=\"@MUTED@\" font-size=\"11.5\">React / Vite / Tailwind / Bootstrap / MUI</text><text x=\"74\" y=\"62\" fill=\"@MUTED@\" font-size=\"11.5\">Motion / charts / routing / maps / UI</text><text x=\"370\" y=\"78\" text-anchor=\"end\" fill=\"@A1@\" font-size=\"9\" font-family=\"monospace\">02</text></g>\n<g transform=\"translate(26 212)\"><rect width=\"386\" height=\"90\" rx=\"9\" fill=\"@PANEL@\" stroke=\"@BORDER@\"/><rect x=\"0\" y=\"12\" width=\"3\" height=\"66\" rx=\"1.5\" fill=\"@A2@\"/><rect x=\"14\" y=\"14\" width=\"46\" height=\"46\" rx=\"8\" fill=\"@CHIP@\" stroke=\"@A2@\"/><text x=\"37\" y=\"42\" fill=\"@A2@\" text-anchor=\"middle\" font-size=\"13\" font-weight=\"700\" font-family=\"monospace\">API</text><text x=\"74\" y=\"24\" fill=\"@TEXT@\" font-size=\"15\" font-weight=\"700\">BACKEND &amp; DATA</text><text x=\"74\" y=\"44\" fill=\"@MUTED@\" font-size=\"11.5\">Node.js / Express / FastAPI / Nodemailer</text><text x=\"74\" y=\"62\" fill=\"@MUTED@\" font-size=\"11.5\">MySQL / MongoDB / Mongoose / phpMyAdmin</text><text x=\"370\" y=\"78\" text-anchor=\"end\" fill=\"@A2@\" font-size=\"9\" font-family=\"monospace\">03</text></g>\n<g transform=\"translate(428 212)\"><rect width=\"386\" height=\"90\" rx=\"9\" fill=\"@PANEL@\" stroke=\"@BORDER@\"/><rect x=\"0\" y=\"12\" width=\"3\" height=\"66\" rx=\"1.5\" fill=\"@A0@\"/><rect x=\"14\" y=\"14\" width=\"46\" height=\"46\" rx=\"8\" fill=\"@CHIP@\" stroke=\"@A0@\"/><text x=\"37\" y=\"42\" fill=\"@A0@\" text-anchor=\"middle\" font-size=\"13\" font-weight=\"700\" font-family=\"monospace\">AI</text><text x=\"74\" y=\"24\" fill=\"@TEXT@\" font-size=\"15\" font-weight=\"700\">AI &amp; INTELLIGENT SYSTEMS</text><text x=\"74\" y=\"44\" fill=\"@MUTED@\" font-size=\"11.5\">PyTorch / TensorFlow / scikit-learn / OpenCV</text><text x=\"74\" y=\"62\" fill=\"@MUTED@\" font-size=\"11.5\">Gemini / LangChain / LangGraph / data tools</text><text x=\"370\" y=\"78\" text-anchor=\"end\" fill=\"@A0@\" font-size=\"9\" font-family=\"monospace\">04</text></g>\n<g transform=\"translate(26 316)\"><rect width=\"386\" height=\"90\" rx=\"9\" fill=\"@PANEL@\" stroke=\"@BORDER@\"/><rect x=\"0\" y=\"12\" width=\"3\" height=\"66\" rx=\"1.5\" fill=\"@A1@\"/><rect x=\"14\" y=\"14\" width=\"46\" height=\"46\" rx=\"8\" fill=\"@CHIP@\" stroke=\"@A1@\"/><text x=\"37\" y=\"42\" fill=\"@A1@\" text-anchor=\"middle\" font-size=\"13\" font-weight=\"700\" font-family=\"monospace\">OPS</text><text x=\"74\" y=\"24\" fill=\"@TEXT@\" font-size=\"15\" font-weight=\"700\">CLOUD &amp; DELIVERY</text><text x=\"74\" y=\"44\" fill=\"@MUTED@\" font-size=\"11.5\">AWS / Azure / Vercel / Hostinger</text><text x=\"74\" y=\"62\" fill=\"@MUTED@\" font-size=\"11.5\">Docker / Jenkins / Linux / GitHub Actions</text><text x=\"370\" y=\"78\" text-anchor=\"end\" fill=\"@A1@\" font-size=\"9\" font-family=\"monospace\">05</text></g>\n<g transform=\"translate(428 316)\"><rect width=\"386\" height=\"90\" rx=\"9\" fill=\"@PANEL@\" stroke=\"@BORDER@\"/><rect x=\"0\" y=\"12\" width=\"3\" height=\"66\" rx=\"1.5\" fill=\"@A2@\"/><rect x=\"14\" y=\"14\" width=\"46\" height=\"46\" rx=\"8\" fill=\"@CHIP@\" stroke=\"@A2@\"/><text x=\"37\" y=\"42\" fill=\"@A2@\" text-anchor=\"middle\" font-size=\"13\" font-weight=\"700\" font-family=\"monospace\">DEV</text><text x=\"74\" y=\"24\" fill=\"@TEXT@\" font-size=\"15\" font-weight=\"700\">DEVELOPER TOOLING</text><text x=\"74\" y=\"44\" fill=\"@MUTED@\" font-size=\"11.5\">Git / IDEs / npm / Webpack / Postman</text><text x=\"74\" y=\"62\" fill=\"@MUTED@\" font-size=\"11.5\">Testing / observability / auth / payments</text><text x=\"370\" y=\"78\" text-anchor=\"end\" fill=\"@A2@\" font-size=\"9\" font-family=\"monospace\">06</text></g>\n<path d=\"M26 422H814\" stroke=\"@BORDER@\"/><text x=\"26\" y=\"439\" font-family=\"monospace\" font-size=\"10\" fill=\"@MUTED@\">BRAJESH KUMAR / BRAJESH31-DEV</text><text x=\"814\" y=\"439\" text-anchor=\"end\" font-size=\"10\" fill=\"@MUTED@\">Technology inventory · not a proficiency ranking</text>\n</g></svg>\n"
THEMES = {
  "dark": {
    "BG": "#0d1117",
    "BG2": "#121d2b",
    "PANEL": "#141e2b",
    "BORDER": "#303f52",
    "CHIP": "#101925",
    "TEXT": "#e6edf3",
    "MUTED": "#a8b7c9",
    "A0": "#58d9ef",
    "A1": "#bc8cff",
    "A2": "#7ee787"
  },
  "light": {
    "BG": "#f8fafc",
    "BG2": "#e9f0f7",
    "PANEL": "#ffffff",
    "BORDER": "#c8d4e0",
    "CHIP": "#f2f6fa",
    "TEXT": "#142538",
    "MUTED": "#43566d",
    "A0": "#006b85",
    "A1": "#7347ad",
    "A2": "#14763b"
  }
}

def render(theme):
    svg = TEMPLATE
    for token, value in THEMES[theme].items():
        svg = svg.replace("@" + token + "@", value)
    return svg

def main():
    root = Path(__file__).resolve().parents[3]
    for theme in THEMES:
        target = root / "generated" / "technical-expertise" / "engineering-stack" / theme / "visual.svg"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(render(theme).encode("utf-8"))

if __name__ == "__main__":
    main()

"""Package the review site as a single local HTML file. Run build.py first."""

import base64, json, re, sys
from pathlib import Path

root = Path(__file__).resolve().parent / "dist"
target = Path(sys.argv[1])


def inline(name, kind):
    return (
        "data:"
        + kind
        + ";base64,"
        + base64.b64encode((root / "assets" / name).read_bytes()).decode()
    )


def rewrite(text, slug):
    def convert(match):
        value = match[1]
        if value.startswith("#"):
            return f'href="#/{slug}{value}"'
        if value.startswith(("./", "../")) and "index.html" in value:
            value = value.split("/", 1)[1].replace("index.html", "").replace("/", "")
            return f'href="#/{value}"'
        return match[0]

    return re.sub(r'href="([^"]+)"', convert, text)


home = (root / "index.html").read_text()
pages = {}
for page in sorted(root.rglob("index.html")):
    slug = page.parent.name if page.parent != root else ""
    raw = page.read_text()
    title = raw.split("<title>")[1].split("</title>")[0]
    body = raw.split('<main id="main">')[1].split("</main>")[0]
    pages[slug] = [title, rewrite(body, slug).replace("../assets/", "./assets/")]
style = (root / "assets/site.css").read_text()
for name, mime in [("dm.woff2", "font/woff2"), ("portraits.webp", "image/webp"), ("areas.webp", "image/webp")]:
    style = style.replace("url(" + name + ")", "url(" + inline(name, mime) + ")")
source = (root / "assets/site.js").read_text()
ui, search = source.split("const search =", 1)
search = ("const search =" + search).replace(
    "window.addEventListener('pageshow', update);", "update();"
)
script = (
    ui
    + "\nconst pages = "
    + json.dumps(pages).replace("</", "<\\/")
    + ";\n"
    + """
function render() {
  const [slug, anchor] = location.hash.slice(2).split('#');
  const [title, html] = Object.hasOwn(pages,slug) ? pages[slug] : pages[''];
  document.title = title.replaceAll('&amp;', '&');
  const main = document.querySelector('main');
  main.innerHTML = html;
  drop.open = false;
  setMenu(false);
  """
    + search
    + """
  const node = document.getElementById(anchor);
  if(node) node.scrollIntoView({behavior:'instant'});
  else window.scrollTo({top:0,behavior:'instant'});
}
window.addEventListener('hashchange',render);
render();
"""
)
shell = rewrite(
    home.split('<main id="main">')[0]
    + '<main id="main"></main>'
    + home.split("</main>")[1],
    "",
)
shell = (
    shell.split('<link rel="canonical"')[0]
    + "<style>"
    + style
    + "</style></head>"
    + shell.split("</head>")[1]
)
shell = shell.replace("</body>", "<script>" + script + "</script></body>")
for name in ("logo.png", "coast.webp", "trail.webp", "training.webp", "icon-32.png", "icon-180.png", "icon-192.png"):
    shell = shell.replace(
        "./assets/" + name, inline(name, "image/" + name.split(".")[1])
    )
shell = shell.replace(
    "</html>",
    "<!-- DM Sans license\n" + (root / "assets/OFL.txt").read_text() + "\n--></html>",
)
target.write_text(shell)

"""Package dist into a new directory. Only --launch creates an indexable site."""
import argparse
import csv
import json
from pathlib import Path
import re
import shutil
from urllib.parse import urljoin
from seo import SITE

base = Path(__file__).resolve().parent
root = base / "dist"
cli = argparse.ArgumentParser(description=__doc__)
cli.add_argument("target", type=Path)
cli.add_argument("--launch", action="store_true")
cli.add_argument("--staging", action="store_true", help="Test routes and launch HTML without mail delivery or indexing")
args = cli.parse_args()
if args.staging and not args.launch:
    cli.error("--staging requires --launch")
target = args.target.resolve()
if not (root / ".idexa-build").is_file() or target.exists() or target.is_relative_to(root):
    raise SystemExit("Run build.py and verify.py, then specify a new directory outside dist.")
if args.launch and (target.parent / "api").exists():
    raise SystemExit("Choose a new release folder with room for sibling site/ and api/ directories.")
shutil.copytree(root, target, ignore=shutil.ignore_patterns(".idexa-build", ".DS_Store"))
launch = base / "launch"
if args.launch:
    for script in ("contact.js", "measurement.js"):
        shutil.copyfile(launch / script, target / "assets" / script)
    with (target / "assets/site.css").open("a") as css:
        for name in ("contact.css", "choices.css"):
            css.write("\n" + (launch / name).read_text())
pages = {"/" + p.relative_to(target).as_posix().removesuffix("index.html"): p
         for p in sorted(target.rglob("index.html"))}
redirects = {
    "/index/": "/", "/strength/": "/performance-vitality/",
    "/privacy-policy/": "/terms/#PrivacyPolicy", "/terms-and-conditions/": "/terms/#Terms",
    "/medical-disclaimer/": "/disclaimer/", "/contact/": "/contact-us/",
    "/favicon.ico": "/assets/icon-32.png",
    "/wp-sitemap.xml": "/sitemap.xml", "/sitemap_index.xml": "/sitemap.xml",
    "/wp-sitemap-posts-page-1.xml": "/sitemap.xml",
    "/wp-sitemap-posts-portfolio-1.xml": "/sitemap.xml",
    "/wp-sitemap-taxonomies-project-type-1.xml": "/sitemap.xml",
    "/wp-sitemap-users-1.xml": "/sitemap.xml",
}
for size in (32, 180, 192):
    redirects[f"/wp-content/uploads/2025/07/cropped-Idexa360fav-dark-{size}x{size}.png"] = f"/assets/icon-{size}.png"

ids = {}
with (base / "wordpress.csv").open() as fp:
    for row in csv.DictReader(fp):
        src, dest = row["source"], row["destination"]
        if dest == "404":
            assert src not in pages and src not in redirects
            continue
        assert dest in pages, row
        if src != dest:
            redirects[src] = dest
        if row["post_id"]:
            ids[row["post_id"]] = dest

# Fragments never reach the server and SWA route matching ignores query strings.
# Use fixed maps for legacy WordPress links, preserving campaign parameters.
legacy = """function resolveLegacyLink() {
  const url = new URL(location.href);
  const params = url.searchParams;
  const ids = ID_MAP;
  const tabs = {
    '#tab-weight-loss':'/weight-loss/', '#tab-longevity':'/longevity/',
    '#tab-mens-health':'/mens-health/', '#tab-strength':'/performance-vitality/',
    '#tab-performance-vitality':'/performance-vitality/'
  };
  let dest;
  if (url.pathname === '/') {
    for (const key of ['page_id', 'p']) {
      const id = params.get(key);
      if (Object.hasOwn(ids, id)) {
        dest = ids[id];
        // Remove just the WordPress routing argument. Avoid URLSearchParams
        // re-encoding the rest of the query (ad signatures and duplicate keys).
        url.search = url.search.slice(1).split('&').filter(part =>
          !new URLSearchParams(part).has(key)).join('&');
        break;
      }
    }
  }
  if ((dest || url.pathname) === '/all-treatments/' && Object.hasOwn(tabs, url.hash)) {
    dest = tabs[url.hash];
    url.hash = '';
  }
  if (dest) {
    window.idexaRedirecting = true;
    url.pathname = dest;
    location.replace(url.href);
  }
}
window.addEventListener('hashchange', resolveLegacyLink);
resolveLegacyLink();""".replace("ID_MAP", json.dumps(ids))
for route, page in pages.items():
    def web_link(match):
        value = urljoin(route, match[2])
        return f'{match[1]}="{value.replace("/index.html", "/")}"'

    html = re.sub(r'(href|src)="(\.\.?/[^"]*)"', web_link, page.read_text())
    assert "noindex,nofollow" in html and "Design preview" in html
    if args.launch:
        html = re.sub(r'<div class="preview-note">.*?</div>', '', html)
        html = html.replace('noindex,nofollow', 'index,follow,max-image-preview:large')
    if route in ("/", "/all-treatments/"):
        # Let the navigation DOM exist before WebKit runs deferred scripts during a redirect.
        html = html.replace("</body>", f"<script>{legacy}</script></body>")
    if args.launch:
        if route == "/contact-us/":
            assert "<!--contact-form-->" in html
            html = html.replace("<!--contact-form-->", (launch / "contact.html").read_text())
            html = html.replace("</body>", '<script defer src="/assets/contact.js"></script></body>')
        html = html.replace('</div></div></footer>', '<button hidden type="button" id="cookie-settings">Cookie settings</button></div></div></footer>')
        assert 'id="cookie-settings"' in html
        html = html.replace("</body>", (launch / "choices.html").read_text()
                            + '<script defer src="/assets/measurement.js"></script></body>')
    for link in re.findall(r'(?:href|src)="(/[^"#]*)', html):
        assert link in pages or (target / link[1:]).is_file(), (page, link)
    page.write_text(html)

headers = {
    "X-Content-Type-Options": "nosniff",
    "Referrer-Policy": "no-referrer",
    "X-Frame-Options": "SAMEORIGIN",
    "Permissions-Policy": "geolocation=(), microphone=(), camera=()",
}
if args.launch:
    urls = "\n".join(f"  <url><loc>{SITE}{path[1:]}</loc></url>" for path in pages)
    (target / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + urls + '\n</urlset>\n')
    (target / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n")
else:
    headers["X-Robots-Tag"] = "noindex, nofollow"
    redirects = {a:b for a,b in redirects.items() if b != "/sitemap.xml"}

(target / "404.html").write_text("""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Page not found | IDEXA360</title><meta name="robots" content="noindex">
<link rel="stylesheet" href="/assets/site.css"></head>
<body><main class="wrap inside"><a class="logo" href="/"><img alt="IDEXA360 home" src="/assets/logo.png"></a>
<h1>Page not found</h1><p class="lead">Try the treatment directory or get in touch with our team.</p>
<a class="btn" href="/all-treatments/">Browse treatments</a> <a href="/contact-us/">Contact us</a></main></body></html>""")
routes = []
functions = {}
for src, dest in redirects.items():
    assert src not in pages and dest.split("#")[0] not in redirects
    assert dest.split("#")[0] in pages or (target / dest[1:]).is_file()
    if args.launch:
        # Azure drops the query on a static redirect. Route to a fixed API target instead.
        key = "r" + str(len(routes))
        functions[key] = dest
        routes.append({"route": src, "rewrite": "/api/move/" + key})
    else:
        routes.append({"route": src, "redirect": dest, "statusCode": 301})
if args.launch:
    api = target.parent / "api"
    for filename in ("host.json", "package.json", "move/function.json", "move/index.js",
                     "contact/function.json", "contact/index.js", "contact/delivery.js"):
        output = api / filename
        output.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(base / "api" / filename, output)
    (api / "mode.json").write_text(json.dumps({"send": not args.staging}))
    if args.staging:
        headers["X-Robots-Tag"] = "noindex, nofollow"
    (api / "redirects.json").write_text(json.dumps(functions, indent=2) + "\n")
config = {
    "trailingSlash": "auto", "routes": routes,
    **({"platform": {"apiRuntime": "node:22"}} if args.launch else {}),
    "responseOverrides": {"404": {"rewrite": "/404.html", "statusCode": 404}},
    "globalHeaders": headers,
}
(target / "staticwebapp.config.json").write_text(json.dumps(config, indent=2) + "\n")
print(len(pages), "canonical pages,", len(routes), "redirect rules,", len(ids), "legacy IDs")

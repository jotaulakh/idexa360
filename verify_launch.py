"""Check the Azure package offline, or compare it against a deployed origin with --origin."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, urljoin
from xml.etree import ElementTree
import argparse
import csv
import json
import subprocess
import tempfile
from seo import SITE

cli = argparse.ArgumentParser(description=__doc__)
cli.add_argument("directory", type=Path)
cli.add_argument("--origin")
cli.add_argument("--staging", action="store_true")
args = cli.parse_args()
site = args.directory
config = json.loads((site/"staticwebapp.config.json").read_text())
assert ("X-Robots-Tag" in config["globalHeaders"]) == args.staging
api = site.parent / "api"
assert json.loads((api/"mode.json").read_text())["send"] == (not args.staging)
sitemap = [el.text for el in ElementTree.parse(site/"sitemap.xml").findall(".//{*}loc")]
assert "Sitemap: " + SITE + "sitemap.xml" in (site/"robots.txt").read_text()
paths = {"/" + p.relative_to(site).as_posix().removesuffix("index.html"):p for p in site.rglob("index.html")}
assert sorted(sitemap) == sorted(SITE + path[1:] for path in paths)


class Check(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self.ids, self.canonicals, self.descriptions = [], set(), [], []
        self.title = ""
        self.title_open = False

    def handle_starttag(self, tag, pairs):
        a = dict(pairs)
        if tag == "title":
            self.title_open = True
        if a.get("id"):
            self.ids.add(a["id"])
        if tag == "a":
            self.links.append(a["href"])
        if tag == "link" and a.get("rel") == "canonical":
            self.canonicals.append(a["href"])
        if a.get("name") == "description":
            self.descriptions.append(a["content"])

    def handle_endtag(self, tag):
        if tag == "title":
            self.title_open = False

    def handle_data(self, data):
        if self.title_open:
            self.title += data


pages = {}
for path, file in paths.items():
    text = file.read_text()
    parser = Check()
    parser.feed(text)
    assert parser.canonicals == [SITE + path[1:]], path
    assert parser.title and len(parser.descriptions) == 1 and parser.descriptions[0], path
    assert "noindex" not in text and "Design preview" not in text and 'name="robots" content="index,follow' in text
    graph = json.loads(text.split('type="application/ld+json">')[1].split("</script>")[0])
    assert graph["@graph"][-1]["url"] == parser.canonicals[0]
    pages[path] = parser
for values in ([p.title for p in pages.values()], [p.descriptions[0] for p in pages.values()]):
    assert len(set(values)) == len(values), Counter(values).most_common(2)
for path, page in pages.items():
    for link in page.links:
        url = urlsplit(urljoin(SITE + path[1:], link))
        if url.hostname == "idexa360.com":
            assert url.path in pages and (not url.fragment or url.fragment in pages[url.path].ids), (path, link)

targets = json.loads((api / "redirects.json").read_text())
redirects = {r["route"]: targets[r["rewrite"].removeprefix("/api/move/")] for r in config["routes"]}
assert len(redirects) == len(targets)
assert all(dest.startswith("/") and not dest.startswith("//") for dest in redirects.values())
missing = {"/deliberately-missing-page/"}
with Path(__file__).with_name("wordpress.csv").open() as fp:
    for row in csv.DictReader(fp):
        path, dest = row["source"], row["destination"]
        if dest == "404":
            missing.add(path)
        elif dest == path:
            assert path in pages
        else:
            assert redirects[path] == dest and dest in pages
print(len(pages), "unique pages, index directives, structured data, internal links and sitemap OK")
if not args.origin:
    raise SystemExit(0)

origin = args.origin.rstrip("/")
assert origin.startswith("https://")
files = {**paths, **{"/" + f.relative_to(site).as_posix(): f for f in (site/"assets").iterdir()},
         "/robots.txt": site/"robots.txt", "/sitemap.xml": site/"sitemap.xml"}


query = "?utm_source=test&utm_medium=email&utm_campaign=a%2Bb%20c&gclid=A%2FB&fbclid=ab%3D&ref=1&ref=2&empty=&custom=%26foo%3Dbar"
# Azure normalizes extensionless routes and the missing trailing slash on pages.
aliases = {r.rstrip("/"): d for r, d in redirects.items() if r.endswith("/")}
aliases.update({p.rstrip("/"):p for p in pages if p != "/"})
all_routes = {**redirects, **aliases}

def check(path):
    route, sep, args_in = path.partition("?")
    with tempfile.TemporaryDirectory() as d:
        out = Path(d)/"response"
        info = subprocess.check_output([
            "curl", "-sS", "--compressed", "--max-time", "20", "--retry", "2", "-o", str(out),
            "-w", "%{http_code}|%{redirect_url}|%header{x-robots-tag}", origin + path], text=True)
        code, url, robots = info.split("|")
        if route in all_routes:
            dest, fragment, anchor = all_routes[route].partition("#")
            passed = code == "301" and url == origin + dest + sep + args_in + fragment + anchor
        elif path in missing:
            passed = code == "404" and b"Page not found" in out.read_bytes()
        else:
            passed = code == "200" and (("noindex" in robots) == args.staging) and out.read_bytes() == files[path].read_bytes()
        if not passed:
            return path, info
        return None


checks = [*files, *redirects, *sorted(missing), *(r + query for r in all_routes)]
with ThreadPoolExecutor(max_workers=5) as workers:
    errors = list(filter(None, workers.map(check, checks)))
print(len(checks)-len(errors), "of", len(checks), "deployed URL checks passed")
for error in errors:
    print(*error)
raise SystemExit(bool(errors))

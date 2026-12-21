"""Dependency-free smoke tests for the generated site. Run after build.py."""

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
from catalog import categories, items
from care import guides, headlines, sources
from html import escape

root = Path(__file__).resolve().parent / "dist"


class Check(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.links = []
        self.headings = 0
        self.main = 0

    def handle_starttag(self, name, pairs):
        a = dict(pairs)
        assert name != "form"
        self.headings += name == "h1"
        self.main += name == "main"
        if "id" in a:
            assert a["id"] not in self.ids, a["id"]
            self.ids.add(a["id"])
        if name == "img":
            assert "alt" in a
        for attr in ("href", "src"):
            if attr in a:
                self.links.append(a[attr])


docs = {}
for path in root.rglob("*.html"):
    doc = path.read_text()
    assert "noindex,nofollow" in doc and "no-referrer" in doc
    assert "@@" not in doc
    check = Check()
    check.feed(doc)
    assert check.headings == check.main == 1, path
    docs[path] = check
n = 0
for path, info in docs.items():
    for link in info.links:
        url = urlsplit(link)
        if url.scheme:
            assert url.scheme in ("https", "tel", "mailto")
            if url.scheme == "https":
                assert url.hostname in (
                    "idexa360.com",
                    "signup.idexa360.com",
                    "app.idexa360.com",
                    "www.fda.gov",
                    "www.niddk.nih.gov",
                    "doi.org",
                    "www.ausport.gov.au",
                    "www.endocrine.org",
                    "www.cancer.gov",
                    "medlineplus.gov",
                    "dailymed.nlm.nih.gov",
                    "www.aad.org",
                )
            continue
        to = (path.parent / url.path).resolve() if url.path else path
        assert to.is_relative_to(root) and to.is_file(), (path, to)
        if url.fragment:
            assert url.fragment in docs[to].ids, (path, link)
        n += 1
home = (root / "index.html").read_text()
featured = home.split('<section class="hero"', 1)[1].split("</section>", 1)[0]
assert featured.count('aria-roledescription="slide"') == 4
assert featured.count('aria-hidden="true" inert') == 3
assert featured.count('aria-current="true"') == 1
for slug in ("testosterone-replacement-therapy-trt", "weight-loss", "hair-loss", "longevity"):
    assert f'href="./{slug}/index.html"' in featured
assert home.count('class="tile"') == len(categories)
for index, slug in enumerate(categories):
    assert f'class="tile" href="./{slug}/index.html"><span class="portrait p{index}"' in home
for asset in ("portraits.webp", "areas.webp", "training.webp"):
    assert (root / "assets" / asset).stat().st_size > 0
for step in ("Create your account", "Complete Medical History", "Speak with Your Provider", "Receive Your Medication"):
    assert f"<strong>{step}</strong>" in home
for group in ("weight-loss", "all-treatments"):
    listing = (root / group / "index.html").read_text()
    for name, label in (("Semaglutide", "GLP-1"), ("Tirzepatide", "GIP / GLP-1")):
        assert f"{name}<small>Weight management · {label}</small>" in listing
trt = (root / "testosterone-replacement-therapy-trt" / "index.html").read_text()
assert "$275/month" in trt and "Labs and prescribed medication are included." in trt
assert trt.count("<li><b>") == 5 and "See what your labs measure" in trt
assert set(headlines) == set(categories)
for slug, title in headlines.items():
    assert f"<h1>{escape(title)}</h1>" in (root / slug / "index.html").read_text()
assert set(guides) == {item["slug"] for item in items}
for field in ("lead", "question", "explanation", "visit"):
    assert len({getattr(g, field) for g in guides.values()}) == len(items)
for item in items:
    assert all(g in categories for g in item["groups"])
    page = (root / item["slug"] / "index.html").read_text()
    guide = guides[item["slug"]]
    assert all(escape(text) in page for text in guide[:-1])
    assert guide.references and all(
        sources[k][1] in page for k in guide.references.split()
    )
    assert "licensed clinician" in page and "What to ask at your visit" not in page
    for label, amount, unit in item["prices"]:
        assert f"${amount}{unit}" in page or f"${amount:.2f}{unit}" in page
    for group in item["groups"] + ["all-treatments"]:
        assert (
            f'../{item["slug"]}/index.html' in (root / group / "index.html").read_text()
        )
assert len(docs) == len(items) + len(categories) + 7
print(f"{len(docs)} pages, {n} relative references, {len(items)} listings checked")

"""Run with Python 3.10+. All links also work from the unzipped preview."""

from pathlib import Path
from html import escape as esc
import shutil
from seo import metadata
from catalog import categories, items, aliases
from care import guides, headlines, sources

BASE = Path(__file__).resolve().parent
OUT = BASE / "dist"
if OUT.exists():
    if OUT.is_symlink() or not (OUT / ".idexa-build").is_file():
        raise SystemExit(
            "Move existing dist aside before building. It is not a generated IDEXA360 directory."
        )
    shutil.rmtree(OUT)
OUT.mkdir()
(OUT / ".idexa-build").write_text("Generated preview. Edit source files only.")
shutil.copytree(BASE / "assets", OUT / "assets", dirs_exist_ok=True)
JOIN = "https://signup.idexa360.com/pages/authentication/register-v1"
LOGIN = "https://app.idexa360.com/pages/authentication/login-v1"


def icon(key):
    paths = {
        "arrow": "M4 12h16m-7-7 7 7-7 7",
        "up": "M5 19 19 5M6 5h13v13",
        "down": "M5 5l14 14M6 19h13V6",
        "chevron": "m6 9 6 6 6-6",
        "menu": "M3 6h18M3 12h18M3 18h18",
        "close": "M5 5l14 14M19 5 5 19",
        "search": "M17 10a7 7 0 1 1-14 0 7 7 0 1 1 14 0M15 15l6 6",
    }
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{paths[key]}"/></svg>'


def href(slug=""):
    return "@@" + (slug + "/" if slug else "") + "index.html"


def link(label, slug, cls=""):
    return f'<a class="{cls}" href="{href(slug)}">{esc(label)}</a>'


def cta(txt="Get started", url=JOIN, cls="", arrow="up"):
    return f'<a class="btn {cls}" href="{url}" rel="noreferrer">{txt}{icon(arrow)}</a>'


def logo():
    return f'<a class="logo" href="{href()}"><img src="@@assets/logo.png" alt="IDEXA360 home" width="1811" height="370"></a>'


def menu():
    tx = link("All treatments", "all-treatments") + "".join(
        link(v[0], k) for k, v in categories.items()
    )
    primary = (
        f'<a href="{href()}#how">How it works</a>'
        + link("About", "about-us")
        + f'<a href="{href()}#faq">FAQ</a>'
    )
    login = f'<a href="{LOGIN}" rel="noreferrer">Patient login</a>'
    return f"""<a class="skip" href="#main">Skip to content</a>
<div class="preview-note"><b>Design preview</b> · Prices and availability are pending review.</div>
<header><div class="wrap head">{logo()}
<nav aria-label="Main"><details class="drop"><summary>Treatments {icon('chevron')}</summary><div>{tx}</div></details>{primary}</nav>
<div class="end">{login}{cta()}<button id="open" aria-expanded="false" aria-controls="mobile" aria-label="Menu">{icon("menu")}{icon("close")}</button></div>
</div><nav hidden id="mobile" aria-label="Mobile">{tx}{primary}{link('Contact us','contact-us')}{login}</nav></header>"""


notice = """<p class="notice">A licensed provider determines whether treatment is appropriate. Availability varies by state. Some options involve compounded drugs. <a href="https://www.fda.gov/drugs/human-drug-compounding/compounding-and-fda-questions-and-answers" rel="noreferrer">The FDA does not approve compounded drugs</a> or review them for safety, effectiveness or quality before marketing.</p>"""


published_notice = (BASE / "legal/notice.html").read_text(encoding="utf-8").replace("<p>", '<p class="notice">')


def footer():
    return f"""<footer><div class="wrap"><div class="foot">{logo()}
<div>{link('All treatments','all-treatments')}{''.join(link(v[0],k) for k,v in categories.items())}</div>
<div><a href="{href()}#how">How it works</a>{link('About us','about-us')}<a href="{href()}#faq">FAQ</a>{link('Contact us','contact-us')}<a href="{LOGIN}" rel="noreferrer">Patient login</a></div>
{cta('Get started',JOIN,'lime')}</div>
{published_notice}{notice}<div class="fine"><span>© IDEXA360</span><a href="{href('terms')}#PrivacyPolicy">Privacy</a><a href="{href('terms')}#Terms">Terms</a><a href="{href('terms')}#Userpolicy">Bill of rights</a><a href="{href('terms')}#Sitepolicy">Site policy</a><a href="{href('terms')}#Texas-policy">Texas policy</a><a href="{href('disclaimer')}">Medical disclaimer</a></div></div></footer>"""


pages = set()


def page(slug, title, body, desc):
    assert slug not in pages
    pages.add(slug)
    out = OUT / slug
    out.mkdir(exist_ok=True)
    doc = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
{metadata(slug, title, desc)}
<meta name="robots" content="noindex,nofollow"><meta name="referrer" content="no-referrer">
<link rel="preload" as="font" type="font/woff2" href="@@assets/dm.woff2" crossorigin>
<link rel="stylesheet" href="@@assets/site.css"><script defer src="@@assets/site.js"></script></head>
<body>{menu()}<main id="main">{body}</main>{footer()}</body></html>"""
    (out / "index.html").write_text(
        doc.replace("@@", "../" if slug else "./"), encoding="utf-8"
    )


def how():
    steps = [
        (
            "Create your account",
            "Create your secure account and select an available consultation.",
            "Sign up",
            JOIN,
        ),
        (
            "Complete Medical History",
            "Fill out your medical history form before your appointment so your provider can personalize your treatment plan.",
            "Patient login",
            LOGIN,
        ),
        (
            "Speak with Your Provider",
            "Join your virtual visit to talk about your goals and go over treatment options with your provider.",
            "About care",
            href("about-us"),
        ),
        (
            "Receive Your Medication",
            "If medically appropriate, a patient-specific prescription may be issued and fulfilled by a licensed pharmacy.",
            "View FAQ",
            href() + "#faq",
        ),
    ]
    rows = "".join(
        f'<li><a href="{url}" rel="noreferrer"><b>0{i}</b><span><strong>{name}</strong>{copy}</span><span class="sr">{dest}</span>{icon("arrow")}</a></li>'
        for i, (name, copy, dest, url) in enumerate(steps, 1)
    )
    return f"""<section id="how"><div class="wrap steps"><img src="@@assets/trail.webp" width="799" height="1024" loading="lazy" alt="Hikers climbing a forest trail"><div><h2>Your first visit</h2><ol>{rows}</ol></div></div></section>"""


def faq():
    data = [
        (
            "Who provides my care?",
            "IDEXA360 connects you with a licensed U.S. medical professional for a one-on-one virtual visit. Your clinician reviews your history, explains the tradeoffs and recommends care based on your needs.",
        ),
        (
            "Do I need to choose a treatment first?",
            "No. Start with what you’ve noticed, even if you’re unsure what’s causing it. Your clinician can help you decide whether testing, a change to your routine, medication or an in-person evaluation makes sense.",
        ),
        (
            "What treatments can I discuss?",
            f'Browse {link("treatments and prices","all-treatments")} by area of care. Your options depend on where you live and the outcome of your consultation.',
        ),
        (
            "How do I schedule my first visit?",
            f'<a href="{JOIN}" rel="noreferrer">Create an account</a>, choose an available appointment and complete your health history before your visit.',
        ),
        (
            "What will I pay?",
            "Some listings show a monthly starting price. Others show a package price. Confirm the total, including any visit and lab fees, with the care team before you commit.",
        ),
        (
            "Can I use insurance?",
            "IDEXA360 doesn’t bill insurance directly for consultations or compounded medication. Check with your plan about reimbursement.",
        ),
        (
            "How do I request a refill?",
            f'<a href="{LOGIN}" rel="noreferrer">Sign in</a> and select “Follow up Visit or Refill” in My Account to see your next steps.',
        ),
    ]
    return (
        '<section class="wrap questions" id="faq"><h2>Questions,<br> answered.</h2><div>'
        + "".join(
            f'<details><summary>{q}{icon("chevron")}</summary><p>{a}</p></details>'
            for q, a in data
        )
        + "</div></section>"
    )


def topics():
    labels = {"performance-vitality": "Performance"}
    tiles = "".join(
        f'<a class="tile" href="{href(key)}"><span class="portrait p{i}"></span><strong>{esc(labels.get(key, name))}</strong><span class="circle">{icon("arrow")}</span></a>'
        for i, (key, (name, _)) in enumerate(categories.items())
    )
    return f"""<section class="wrap areas" id="care" aria-roledescription="carousel" aria-labelledby="care-title">
<div class="sectionhead"><h2 id="care-title">What brings you here?</h2><a class="line" href="{href('all-treatments')}">All treatments {icon('up')}</a></div>
<div class="tiles" id="care-cards">{tiles}</div>
<div class="rail-tools" hidden>
  <button type="button" class="motion" aria-controls="care-cards" aria-label="Pause slideshow"></button>
  <div class="progress"><span></span></div>
  <span class="position"></span>
  <button type="button" class="previous" aria-label="Previous category" aria-controls="care-cards">{icon('arrow')}</button>
  <button type="button" class="next" aria-label="Next category" aria-controls="care-cards">{icon('arrow')}</button>
</div></section>"""


def featured_care():
    # Each campaign links to its own care page. Keep the heading on two lines.
    slides = [
        ("Testosterone", "Men’s health", "Let’s talk", "testosterone.",
         "Review your symptoms and lab results with a licensed clinician to see if TRT is right for you.",
         "Explore TRT", "testosterone-replacement-therapy-trt", "training"),
        ("Weight care", "Weight management", "Your goals.", "Your pace.",
         "Meet online with a licensed clinician to explore weight care options that fit your daily routine.",
         "Explore weight care", "weight-loss", "coast"),
        ("Hair health", "Hair health", "A plan for", "thinning hair.",
         "Talk with a licensed clinician about what’s changed and which treatments may suit you.",
         "Explore hair care", "hair-loss", "hair"),
        ("Healthy aging", "Healthy aging", "Keep doing", "what you love.",
         "From weekend hikes to everyday walks, tell your clinician how you want to stay active as you age.",
         "Explore healthy aging", "longevity", "trail"),
    ]
    panels, selectors = [], []
    for index, (name, label, first, second, message, action, slug, photo) in enumerate(slides):
        count = f"{index + 1} of {len(slides)}"
        state = 'aria-hidden="true" inert' if index else 'aria-hidden="false"'
        priority = 'fetchpriority="high"' if not index else 'fetchpriority="low"'
        image = "" if photo == "hair" else f'<img src="@@assets/{photo}.webp" {priority} alt="">'
        panels.append(f"""<div class="feature {photo}" role="group" aria-roledescription="slide" aria-label="{count}" {state}>
  <div class="feature-art" aria-hidden="true">{image}</div>
  <div class="feature-copy">
    <span class="feature-label">{esc(label)}</span>
    <h2>{esc(first)}<br>{esc(second)}</h2>
    <p>{esc(message)}</p>
    {cta(esc(action), href(slug), "lime")}
  </div>
</div>""")
        selectors.append(f"""<button type="button" aria-label="Show {esc(name.lower())}" aria-current="{str(index == 0).lower()}">
  <span>{esc(name)}</span><i></i></button>""")
    return f"""<section class="hero" aria-roledescription="carousel" aria-labelledby="featured-title">
<h1 class="sr" id="featured-title">Personalized medical care from IDEXA360</h1>
<div class="features" aria-live="off">{"".join(panels)}</div>
<div class="feature-controls" hidden>
  <button type="button" class="motion" aria-label="Pause featured care"></button>
  <div class="feature-picker">{"".join(selectors)}</div>
  <button type="button" class="previous" aria-label="Previous feature">{icon("arrow")}</button>
  <button type="button" class="next" aria-label="Next feature">{icon("arrow")}</button>
</div>
</section>"""


intro = "Meet online with a licensed medical professional who listens to your goals and builds a care plan with you."
page(
    "",
    "Personalized medical wellness",
    featured_care()
    + topics()
    + how()
    + faq(),
    intro,
)


def cost(number, unit):
    return "$" + (str(number) if type(number) == int else f"{number:.2f}") + unit


def row(item):
    prices = item["prices"]
    label, n, u = prices[0]
    prefix = (
        "From "
        if len(prices) > 1 or "starting" in label.lower() or "from" in label
        else ""
    )
    tags = (
        " ".join(categories[k][0] + " " + k for k in item["groups"])
        + " "
        + aliases.get(item["slug"], "")
    )
    if "womens-health" in item["groups"]:
        tags += " birth control contraception"
    if "longevity" in item["groups"]:
        tags += " anti-aging"
    if "weight-loss" in item["groups"]:
        tags += " weight loss"
    if "dermatology" in item["groups"]:
        tags += " dermatology"
    if "hair-loss" in item["groups"]:
        tags += (
            " oral capsule capsules" if item["form"] == "Capsules" else " topical scalp"
        )
    subtitle = label if not prefix else categories[item["groups"][0]][0]
    if item["slug"] == "semaglutide":
        subtitle = "Weight management · GLP-1"
    elif item["slug"] == "tirzepatide":
        subtitle = "Weight management · GIP / GLP-1"
    elif item["slug"] == "testosterone-replacement-therapy-trt":
        subtitle = "Labs and prescribed medication included"
    if item["form"]:
        subtitle = (
            "Oral · " + label
            if item["form"] == "Capsules"
            else "Topical · 30 mL or 60 mL"
        )
    return f"""<li data-tags="{esc(tags)}"><a class="entry" href="{href(item['slug'])}"><span>{esc(item['name'])}<small>{esc(subtitle)}</small></span>
<span class="price">{prefix}{cost(n,u)}</span>{icon("arrow")}</a></li>"""


def listing(group=""):
    title, copy = (
        categories[group]
        if group
        else (
            "All treatments",
            "Start with a goal or search by name. See what each option may help with, compare prices and bring your questions to a licensed clinician.",
        )
    )
    filtered = [i for i in items if not group or group in i["groups"]]
    if not group:
        filtered.sort(key=lambda i: i["name"].lower())
    tabs = "".join(
        link(t, k, "selected" if (group or "all-treatments") == k else "")
        for k, t in [("all-treatments", "All")]
        + [(k, v[0]) for k, v in categories.items()]
    )
    tabs = tabs.replace('class="selected"', 'class="selected" aria-current="page"')
    return f"""<section class="wrap directory"><h1>{esc(headlines.get(group,title))}</h1><p class="lead">{copy}</p>
<nav class="filters" aria-label="Treatment categories">{tabs}</nav>
<div class="tools"><label>{icon("search")}<input type="search" id="search" aria-label="Search treatments" placeholder="Search treatments" autocomplete="off"></label><span role="status" id="count">{len(filtered)} treatments</span></div>
<ul id="results">{''.join(row(i) for i in filtered)}</ul><p id="none" hidden>No matches. <button id="clear">Clear search</button> or {link('browse all treatments','all-treatments')}.</p>
<p class="note">Prices may vary by plan and availability. Confirm your total with your provider. A consultation does not guarantee a prescription.</p></section>"""


page(
    "all-treatments",
    "All treatments and prices",
    listing(),
    "Explore treatment categories and compare starting and package prices for online care.",
)
for group, (title, desc) in categories.items():
    page(group, title, listing(group), desc)
page(
    "goals",
    "Explore care",
    '<div class="wrap goals"><h1>Explore care</h1></div>' + topics() + how(),
    intro,
)
ingredients = {
    "stella-plus": "GHK-Cu, estriol, tretinoin and niacinamide",
    "cashmere": "Caffeine, GHK-Cu, tretinoin and niacinamide",
    "vitality": "Estriol, tretinoin and niacinamide",
    "vitality-plus": "Estriol, finasteride, tretinoin and niacinamide",
}


def testosterone_steps():
    return f"""<section id="trt-steps" aria-labelledby="trt-heading"><div class="wrap steps">
<img src="@@assets/training.webp" width="909" height="1281" alt="An athlete lifting a medicine ball overhead" loading="lazy">
<div><h2 id="trt-heading">How testosterone care works</h2>
<ol>
<li><b>01</b><div><strong>Get started</strong>Create your account, complete your health intake and submit payment.</div></li>
<li><b>02</b><div><strong>Complete your labs</strong>Our team helps schedule your blood draw. Your lab work goes beyond testosterone, giving your provider a broader picture of your health.
<details><summary>See what your labs measure {icon("chevron")}</summary>
<ul>
<li>Hormones, including total, free and bioavailable testosterone, SHBG, estradiol, LH, FSH and prolactin</li>
<li>Blood counts, hemoglobin, hematocrit and platelets</li>
<li>Cholesterol, triglycerides, glucose and A1c</li>
<li>Thyroid hormones, TSH and thyroid peroxidase antibodies</li>
<li>Liver enzymes, bilirubin and protein levels</li>
<li>Kidney function and electrolytes</li>
<li>Prostate markers, including total and free PSA</li>
</ul></details></div></li>
<li><b>03</b><div><strong>Meet your provider</strong>Review your health information and lab results with a provider to determine whether testosterone therapy is right for you.</div></li>
<li><b>04</b><div><strong>Receive your treatment</strong>If prescribed, your medication is filled by the pharmacy and shipped directly to your home.</div></li>
<li><b>05</b><div><strong>Stay on track</strong>Complete monthly check-ins so your provider can review your progress. Follow-up labs and consultations take place at three months, then every three months after that.</div></li>
</ol></div></div></section>"""


def detail(i):
    primary = i["groups"][0]
    testosterone = i["slug"] == "testosterone-replacement-therapy-trt"
    included = '<p class="included"><strong>Labs and prescribed medication are included.</strong> <a href="#trt-steps">See how it works</a></p>' if testosterone else ""
    guide = guides[i["slug"]]
    research = {
        "sermorelin-therapy": "Sermorelin and growth hormone release · 1993 study · PubMed ID 8329825",
        "mic-b12": "Mayo Clinic · Vitamin B-12 injections for weight loss · March 2025",
        "gac-3": "NIH Office of Dietary Supplements · Dietary Supplements for Exercise and Athletic Performance",
    }
    citation = research.get(i["slug"])
    refs = (f'<p class="note">{esc(citation)}</p>' if citation else "") + "".join(
        f'<a href="{sources[key][1]}" rel="noreferrer">{esc(sources[key][0])}{icon("up")}</a>'
        for key in guide.references.split()
    )
    formulation = ingredients.get(i["slug"])
    context = (
        f'<p class="note"><strong>Listed ingredients</strong><br>{formulation}</p>'
        if formulation
        else ""
    )
    if i["strengths"]:
        context = f'<p class="note">Available strengths include {i["strengths"]}. Your clinician determines the appropriate strength.</p>'
    if primary == "hair-loss":
        context = (
            '<p class="note">Oral capsules</p>'
            if i["form"] == "Capsules"
            else '<p class="note">Topical scalp treatment</p>'
        )
    if primary == "weight-loss":
        context = '<p class="note">The option shown here is compounded and is not FDA-approved. Results from approved products do not establish how well this formulation works. A clinician can explain when an approved medicine cannot meet your medical needs.</p>'
    if primary == "dermatology":
        context += '<p class="note">Discuss pregnancy or plans to become pregnant with your clinician before considering a product with tretinoin.</p>'
    if primary == "womens-health":
        context = '<p class="note">Hormonal birth control does not protect against sexually transmitted infections.</p>'
    rows = "".join(
        f"<div><dt>{label}</dt><dd>{cost(n,u)}</dd></div>"
        for label, n, u in i["prices"]
    )
    availability = '<p class="note"><strong>Testosterone treatments are currently available in Maryland and Virginia only.</strong></p>' if testosterone else ""
    visit_heading = "What to expect at your visit" if testosterone else "At your visit"
    return f"""<section class="wrap inside treatment"><div>{link('All treatments','all-treatments')} / {link(categories[primary][0],primary)}</div>
<h1>{esc(i['name'])}</h1><p class="lead">{esc(guide.lead)}</p>{availability}
<div class="detail"><div class="guide"><h2>{esc(guide.question)}</h2>
<p>{esc(guide.explanation)}</p>{context}
<h2>{visit_heading}</h2><p>{esc(guide.visit)}</p>
<details class="reading"><summary>Medical sources {icon("chevron")}</summary>{refs}</details>
</div><aside><h2>Pricing</h2><dl>{rows}</dl>{included}<p>Meet online with a licensed clinician to review your options and confirm costs. A visit doesn’t guarantee a prescription.</p>{cta('Schedule a visit')}</aside></div></section>{testosterone_steps() if testosterone else ""}"""


for i in items:
    page(i["slug"], i["name"], detail(i), guides[i["slug"]].lead)
page(
    "about-us",
    "About us",
    """<section class="wrap inside"><h1>The whole picture starts with you.</h1><p class="lead">At IDEXA360, we start with a question you won’t find on a lab report. What would a better day look like for you?</p>
<p class="story">Maybe you want to get through an afternoon without feeling drained. Maybe you’d like to talk about hair loss or intimacy without feeling rushed. Bring that story to a licensed U.S. clinician from the privacy of home.</p>
<p class="story">You bring the details of daily life. Your clinician brings a medical perspective, explains what the evidence means for you and helps you decide what’s worth trying. Sometimes the best next step is a test or an in-person exam.</p>"""
    + link("Contact our team", "contact-us", "line")
    + "</section>"
    + how()
    + faq(),
    "How consultations, prescriptions and follow-up visits work at IDEXA360.",
)
page(
    "contact-us",
    "Contact us",
    f"""<section class="wrap inside"><h1>Contact us</h1><p class="lead">For questions about appointments, pricing or account access, reach our support team in Boerne, Texas.</p>
<div class="detail"><!--contact-form--><aside><h2>General support</h2><p><a href="tel:+17035651441">703-565-1441</a></p><p><a href="mailto:support@idexa360.com">support@idexa360.com</a></p><p class="note">Please keep personal medical details out of email.</p>
<h2>Already a patient?</h2><p>Use your account for medical questions, follow-up appointments and refill requests.</p>{cta('Patient login',LOGIN)}</aside></div></section>""",
    "Reach the IDEXA360 team for appointment, pricing or account questions.",
)
for slug, title, desc in (
    ("terms", "Terms, Privacy Policy and Patient Notices",
     "Read IDEXA360’s terms, privacy policy, bill of rights, telehealth and communication consent, site policy and Texas complaint notice."),
    ("disclaimer", "Medical Disclaimer and Safety Information",
     "Read IDEXA360’s safety and risk information about compounded tirzepatide, including questions to discuss with your medical provider."),
):
    content = (BASE / "legal" / (slug + ".html")).read_text(encoding="utf-8")
    page(slug, title, f'<article class="wrap legal">{content}</article>', desc)

print(len(pages), "pages,", len(items), "treatment listings")

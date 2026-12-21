"""Metadata shared by preview and Azure. Canonicals always use the public domain."""
from html import escape
import json
import os

SITE = os.environ.get("IDEXA_SITE_URL", "https://idexa360.com/").rstrip("/") + "/"
TITLES = {
    "": "Online Care for Weight Loss, Strength and Healthy Aging",
    "weight-loss": "Weight Loss and GLP-1 Treatment Options",
    "performance-vitality": "Performance, Strength and Vitality",
    "longevity": "Longevity and Healthy Aging",
    "hair-loss": "Hair Loss Treatment Options",
    "dermatology": "Online Dermatology and Skin Care",
    "testosterone-replacement-therapy-trt": "Testosterone Replacement Therapy (TRT)",
    "goals": "Explore Care by Health Goal",
}
DESCRIPTIONS = {
    "": "Meet with a licensed clinician online to discuss weight loss, strength, hair health and healthy aging. Explore IDEXA360 care options and pricing.",
    "weight-loss": "Compare weight management options, including semaglutide and tirzepatide. Discuss your goals, medical history and treatment costs with a licensed clinician.",
    "longevity": "Explore IDEXA360’s healthy aging options, compare prices and prepare questions about your activity, energy and long-term goals.",
    "performance-vitality": "Discuss changes in strength, energy and recovery with a licensed clinician. Review care options, pricing and questions for your visit.",
    "mens-health": "Explore men’s health care, including testosterone and sexual health consultations. Compare options and prepare for a confidential online visit.",
    "womens-health": "Compare birth control pills, patches and rings, review costs and talk through your preferences with a licensed clinician online.",
    "hair-loss": "Explore topical and oral options for thinning hair. Compare prices and learn what to discuss with a clinician about changes in your hair.",
    "dermatology": "Review skin care options and pricing. Talk with a licensed medical professional online about your skin, daily routine and treatment goals.",
    "goals": "Browse care options by health goal and learn how to prepare for your first online visit with an IDEXA360 clinician.",
}


def metadata(slug, title, description):
    title = TITLES.get(slug, title) + " | IDEXA360"
    description = DESCRIPTIONS.get(slug, description)
    url = SITE + (slug + "/" if slug else "")
    image = SITE + "assets/coast.webp"
    org = {"@id": SITE + "#organization", "@type": "Organization",
           "name": "IDEXA360", "url": SITE, "logo": SITE + "assets/logo.png"}
    website = {"@id": SITE + "#website", "@type": "WebSite", "name": "IDEXA360",
               "url": SITE, "publisher": {"@id": org["@id"]}}
    page = {"@type": "WebPage", "@id": url + "#page", "name": title,
            "description": description, "url": url, "inLanguage": "en-US",
            "isPartOf": {"@id": website["@id"]}}
    schema = json.dumps({"@context": "https://schema.org", "@graph": [org, website, page]},
                        ensure_ascii=False).replace("<", "\\u003c")
    return f"""<title>{escape(title)}</title><meta name="description" content="{escape(description)}">
<link rel="canonical" href="{url}">
<meta property="og:site_name" content="IDEXA360"><meta property="og:type" content="website">
<meta property="og:url" content="{url}"><meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(description)}"><meta property="og:image" content="{image}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" sizes="32x32" href="@@assets/icon-32.png">
<link rel="icon" sizes="192x192" href="@@assets/icon-192.png">
<link rel="apple-touch-icon" href="@@assets/icon-180.png">
<script type="application/ld+json">{schema}</script>"""

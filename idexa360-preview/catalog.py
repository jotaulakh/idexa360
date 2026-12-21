"""Public display data only. Price and unit stay together. Sheet references are documented in REVIEW.md."""

from care import introductions

categories = {
    k: (v, introductions[k])
    for k, v in {
        "weight-loss": "Weight management",
        "performance-vitality": "Performance & vitality",
        "longevity": "Healthy aging",
        "mens-health": "Men’s health",
        "womens-health": "Women’s health",
        "dermatology": "Skin care",
        "hair-loss": "Hair loss",
    }.items()
}
W, P, L, M, F, D, H = categories
# Route, name, categories, [package, price, price unit].
items = []


def add(slug, title, groups, *prices, form="", strengths=""):
    items.append(
        dict(
            slug=slug,
            name=title,
            groups=groups.split(),
            form=form,
            strengths=strengths,
            prices=list(prices),
        )
    )


def start(amount):
    return ("Monthly starting price", amount, "/month")


def pack(label, price):
    return (label, price, "")


add(
    "semaglutide",
    "Semaglutide",
    W,
    start(99),
)
add(
    "tirzepatide",
    "Tirzepatide",
    W,
    start(149),
)
add(
    "sermorelin-therapy",
    "Sermorelin",
    P + " " + M,
    start(99),
)
add(
    "nad-therapy",
    "NAD+ therapy",
    P + " " + L,
    ("NAD+ therapy, from", 98, "/month"),
    ("NAD+ nasal spray, from", 179, "/month"),
)
add(
    "glutathione-therapy",
    "Glutathione",
    L + " " + P,
    start(78),
)
add(
    "b12",
    "Vitamin B12",
    L + " " + P,
    pack("Starting price", 20),
)
add(
    "gac-3",
    "GAC therapy",
    P,
    start(98),
)
add(
    "testosterone-replacement-therapy-trt",
    "Testosterone replacement therapy",
    M + " " + P,
    ("Testosterone cypionate, from", 275, "/month"),
)
for name in ("MIC", "MIC/B12", "MIC/B-Complex"):
    add(
        name.lower().replace("/", "-"),
        name,
        L,
        pack("10 mL", 79.99),
    )
for name, slug, price in (
    ("Stella+", "stella-plus", 239.99),
    ("Cashmere", "cashmere", 239.99),
    ("Vitality", "vitality", 119.99),
    ("Vitality+", "vitality-plus", 119.99),
):
    add(
        slug,
        name,
        D,
        pack("30 g", price),
    )
for name, strengths in (
    ("Sildenafil", "20 mg and 100 mg"),
    ("Tadalafil", "5 mg, 10 mg and 20 mg"),
):
    add(
        name.lower(),
        name,
        M,
        pack("36 tablets · 3-month supply", 109.99),
        strengths=strengths,
    )
for slug, name, form, cost in [
    ("zafemy", "Zafemy", "3 patches", 84.99),
    ("norethindrone", "Norethindrone", "28 tablets", 39.99),
    ("sprintec", "Sprintec", "28 tablets", 44.99),
    ("combination-pill", "Combination birth control pill", "28 tablets", 39.99),
    ("contraceptive-ring", "Birth control ring", "1 ring", 109.99),
]:
    add(
        slug,
        name,
        F,
        pack(form, cost),
    )
for slug, name, form in [
    ("biotin-finasteride-minoxidil", "Biotin / finasteride / minoxidil", "Capsules"),
    ("minoxidil-biotin-finasteride", "Minoxidil / biotin / finasteride", "Topical"),
    ("minoxidil-dutasteride-biotin", "Minoxidil / dutasteride / biotin", "Capsules"),
    ("minoxidil-finasteride", "Minoxidil / finasteride", "Topical"),
    (
        "minoxidil-finasteride-tretinoin",
        "Minoxidil / finasteride / tretinoin with vitamin E and fluocinolone",
        "Topical",
    ),
    (
        "minoxidil-spironolactone-biotin",
        "Minoxidil / spironolactone / biotin",
        "Capsules",
    ),
]:
    prices = (
        [pack("30 capsules", 84.99)]
        if form == "Capsules"
        else [pack("30 mL", 99.99), pack("60 mL", 164.99)]
    )
    add(slug, name, H, *prices, form=form)

# Additional terms used in the directory. No search text is sent to a server.
aliases = {
    "semaglutide": "GLP-1",
    "tirzepatide": "GLP-1 GIP",
    "sermorelin-therapy": "peptide peptides",
    "nad-therapy": "nasal spray NAD+",
    "sildenafil": "ED erectile dysfunction",
    "tadalafil": "ED erectile dysfunction",
    "testosterone-replacement-therapy-trt": "TRT",
    "stella-plus": "GHK-Cu peptide peptides",
    "cashmere": "GHK-Cu peptide peptides",
    "mic-b12": "vitamin B12",
}

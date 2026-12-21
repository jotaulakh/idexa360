"""Patient education for the design preview. Source links are for individual ingredients
or background, never endorsements of a particular combination. Pending clinical review.
"""

from typing import NamedTuple

# Short navigation labels stay in catalog.py.
headlines = {
    "hair-loss": "A Personalized Approach to Hair Health",
    "weight-loss": "Weight Care That Fits Your Life",
    "performance-vitality": "When Recovery Takes Longer",
    "longevity": "Stay Active as You Age",
    "mens-health": "A Private Conversation About Men’s Health",
    "womens-health": "Birth Control on Your Terms",
    "dermatology": "A Skin Care Routine You Can Keep",
}

introductions = {
    "hair-loss": "A wider part? More hair in the shower? A licensed clinician can help you understand why your hair is changing and weigh scalp treatments, oral options or an in-person exam.",
    "weight-loss": "Tell us when managing your weight feels hardest. A licensed clinician can help you understand how appetite, medications and daily habits fit together, then weigh the benefits and risks of treatment with you.",
    "performance-vitality": "When the same workout starts taking more out of you, it’s worth asking why. Talk through sleep, nutrition and changes in your training with a licensed clinician before choosing a treatment.",
    "longevity": "Maybe you want more energy for a weekend hike or simply for the end of a workday. Start with what’s changed. Your clinician can help you decide what to investigate and which options have evidence behind them.",
    "mens-health": "Changes in your sex drive and difficulty getting an erection can have different causes. Talk one-on-one with a licensed medical professional about what you’re experiencing and the options that fit your health.",
    "womens-health": "Prefer a daily pill, a weekly patch or a ring? A licensed clinician can help you compare how each method prevents pregnancy, what to expect from your cycle and whether estrogen is a safe choice for you.",
    "dermatology": "Bring the details that matter to you, from the fine lines you’ve noticed to the products that make your skin sting. Your clinician can help you build a routine around your goals and your skin’s tolerance.",
}

sources = {
    "bvit": (
        "MedlinePlus guide to B vitamins",
        "https://medlineplus.gov/bvitamins.html",
    ),
    "weight": (
        "NIDDK guide to weight management medications",
        "https://www.niddk.nih.gov/health-information/weight-management/prescription-medications-treat-overweight-obesity",
    ),
    "glp": (
        "FDA guidance on compounded GLP-1 drugs",
        "https://www.fda.gov/drugs/drug-alerts-and-statements/fdas-concerns-unapproved-glp-1-drugs-used-weight-loss",
    ),
    "gh": (
        "National Cancer Institute on growth hormone",
        "https://www.cancer.gov/publications/dictionaries/cancer-terms/def/growth-hormone",
    ),
    "nad": (
        "Review of NAD+ and healthy aging research",
        "https://doi.org/10.1016/j.arr.2026.103057",
    ),
    "nadfda": (
        "FDA safety notice on injectable NAD+",
        "https://www.fda.gov/drugs/human-drug-compounding/fda-reminds-compounders-use-ingredients-suitable-sterile-compounding",
    ),
    "gsh": (
        "FDA safety notice on injectable glutathione",
        "https://www.fda.gov/drugs/human-drug-compounding/fda-reminds-compounders-not-use-dietary-supplement-grade-glutathione-injectables",
    ),
    "b12": (
        "MedlinePlus on B12 deficiency and anemia",
        "https://medlineplus.gov/ency/article/000574.htm",
    ),
    "sport": (
        "Australian Institute of Sport guide to supplement evidence",
        "https://www.ausport.gov.au/ais/nutrition/supplements/athlete-resources",
    ),
    "trt": (
        "Endocrine Society guide to low testosterone",
        "https://www.endocrine.org/patient-engagement/endocrine-library/hypogonadism",
    ),
    "skin": (
        "MedlinePlus guide to topical tretinoin",
        "https://medlineplus.gov/druginfo/meds/a682437.html",
    ),
    "sildenafil": (
        "MedlinePlus guide to sildenafil",
        "https://medlineplus.gov/druginfo/meds/a699015.html",
    ),
    "tadalafil": (
        "MedlinePlus guide to tadalafil",
        "https://medlineplus.gov/druginfo/meds/a604008.html",
    ),
    "ed": (
        "MedlinePlus on comparing ED medications",
        "https://medlineplus.gov/ency/patientinstructions/000396.htm",
    ),
    "patch": (
        "Zafemy prescribing information",
        "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=77230a20-4269-4abf-ae2a-ac5ccafef565",
    ),
    "sprintec": (
        "Sprintec prescribing information",
        "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=1cfc748b-2b54-6a6c-e063-6294a90a2930",
    ),
    "pill": (
        "MedlinePlus guide to combination pills",
        "https://medlineplus.gov/ency/patientinstructions/000655.htm",
    ),
    "mini": (
        "MedlinePlus guide to norethindrone birth control",
        "https://medlineplus.gov/druginfo/meds/a602008.html",
    ),
    "ring": (
        "MedlinePlus guide to contraceptive rings",
        "https://medlineplus.gov/druginfo/meds/a604032.html",
    ),
    "hair": (
        "American Academy of Dermatology on male pattern hair loss",
        "https://www.aad.org/public/diseases/hair-loss/treatment/male-pattern-hair-loss-treatment",
    ),
    "womenshair": (
        "American Academy of Dermatology on female pattern hair loss",
        "https://www.aad.org/public/diseases/hair-loss/types/female-pattern",
    ),
    "fin": (
        "FDA safety alert on topical finasteride",
        "https://www.fda.gov/drugs/human-drug-compounding/fda-alerts-health-care-providers-compounders-and-consumers-potential-risks-associated-compounded",
    ),
    "oral": (
        "MedlinePlus guide to oral minoxidil",
        "https://medlineplus.gov/druginfo/meds/a682608.html",
    ),
}


class Guide(NamedTuple):
    lead: str
    question: str
    explanation: str
    visit: str
    references: str


guides = {
    "semaglutide": Guide(
        "If you rarely feel satisfied after a meal, understanding how hunger works can help you decide whether medication belongs in your weight care plan.",
        "How can it help with appetite?",
        "Semaglutide acts like GLP-1, a hormone that signals fullness. In approved weight management medicines, it can help some people feel full sooner and lose weight alongside changes in eating and activity. Nausea, constipation and vomiting can occur.",
        "Talk through your appetite, past weight changes and digestive health. Your clinician can compare approved options, review serious risks such as pancreatitis and explain how you’d track progress beyond the scale.",
        "weight glp",
    ),
    "tirzepatide": Guide(
        "When hunger returns soon after you eat, it can be hard to keep a routine going. A conversation about tirzepatide starts with how appetite affects your day.",
        "What makes tirzepatide different?",
        "Tirzepatide acts on two hormone pathways, GIP and GLP-1. Approved weight management products containing it can reduce appetite and support weight loss alongside nutrition and physical activity. Side effects include nausea, diarrhea and constipation.",
        "Your clinician can compare options based on your health history and medicines, including diabetes treatments and oral birth control. Discuss digestive symptoms, serious risks such as pancreatitis and a plan for follow-up.",
        "weight glp",
    ),
    "sermorelin-therapy": Guide(
        "If it’s taking longer to recover between workouts, start by looking at what’s changed before attributing it to hormones.",
        "What does sermorelin do?",
        "Sermorelin is a peptide that signals the pituitary gland to release growth hormone. A change in hormone levels alone doesn’t tell you whether you’ll sleep better, build muscle or recover faster. Evidence for those benefits in healthy adults is limited.",
        "Bring an example of a workout that feels harder than it used to. Your clinician can explore sleep, training load and symptoms that may call for lab work or a specialist evaluation.",
        "gh",
    ),
    "nad-therapy": Guide(
        "NAD+ plays a role in how your cells use energy. If you’re feeling worn out, the first step is understanding what’s behind that change.",
        "Will I feel more energetic?",
        "Research hasn’t established that NAD+ therapy or a nasal spray reliably relieves fatigue or slows aging. The form matters. Results from studies of oral supplements may not apply to a spray or injection.",
        "Describe when your energy dips and how long it’s been happening. Your clinician can discuss possible causes and the risks of each option. The FDA has received reports of severe chills and vomiting after injectable NAD+.",
        "nad nadfda",
    ),
    "glutathione-therapy": Guide(
        "Your body makes glutathione to help protect cells from oxidative stress. What that means for your day-to-day health depends on why you’re considering treatment.",
        "What about recovery and healthy aging?",
        "Glutathione’s role as an antioxidant is well understood. Evidence that extra glutathione improves workout recovery or slows aging in healthy people is limited.",
        "Tell your clinician what you hope to notice, such as less fatigue after activity. Compare the evidence for each form and ask about safety. The FDA has reported serious reactions linked to contaminated compounded injections.",
        "gsh",
    ),
    "b12": Guide(
        "When a vitamin B12 deficiency leaves you tired or weak, correcting it can help you regain energy for everyday activities.",
        "Could low B12 explain my fatigue?",
        "Your body needs B12 to make red blood cells and keep nerves healthy. Low levels can cause fatigue and tingling. Getting extra B12 when your levels are already adequate is unlikely to improve energy or endurance.",
        "Discuss your diet, digestive history and medications such as metformin. Your clinician can explain when blood work is useful and whether a supplement or an injection would better address the cause.",
        "b12",
    ),
    "gac-3": Guide(
        "Training for an event or working back up to your usual routine? Look at what the ingredients in GAC can realistically offer your recovery.",
        "What’s in the blend?",
        "GAC combines glutamine, arginine and carnitine. These nutrients play different roles in muscle metabolism and blood flow. Studies of individual supplements offer limited support for faster recovery and don’t establish the benefit of this blend.",
        "Walk your clinician through a typical training week, including rest days and supplements. Together you can identify gaps in nutrition or recovery and consider whether the blend adds anything useful.",
        "sport",
    ),
    "testosterone-replacement-therapy-trt": Guide(
        "Low sex drive or fewer spontaneous erections can prompt a conversation about testosterone. Symptoms and blood tests together help identify who may benefit.",
        "What can treatment change?",
        "For men with confirmed testosterone deficiency, replacement therapy may improve sexual desire and help maintain muscle and bone health. Fatigue alone has many possible causes. Treatment can reduce sperm production.",
        "Your provider will discuss your symptoms, review your testosterone levels, and talk through your health goals and future family plans. If treatment is right for you, your provider will explain your options and how your progress and safety will be monitored.",
        "trt",
    ),
    "mic": Guide(
        "If you’re considering MIC for weight management, start with the outcome you care about and a clear explanation of the ingredients.",
        "Does MIC help with weight loss?",
        "MIC blends are often described as supporting fat metabolism. That description alone doesn’t establish that a blend will help you lose weight or maintain a change over time.",
        "Your clinician can confirm the exact formula and compare it with approaches that have stronger evidence for weight loss. Discuss your appetite, medications and what has helped in the past.",
        "weight",
    ),
    "mic-b12": Guide(
        "MIC/B12 adds vitamin B12 to the MIC blend. The benefit of extra B12 depends in part on whether you’re getting and absorbing enough already.",
        "Does adding B12 make a difference?",
        "Treating a B12 deficiency can relieve related fatigue. There’s little evidence that B12 injections lead to weight loss or boost energy in people who already have adequate levels.",
        "Review your diet, medications and any recent blood work with your clinician. If low B12 is a concern, compare the blend with treating the deficiency directly.",
        "b12 weight",
    ),
    "mic-b-complex": Guide(
        "If you already take a multivitamin, it’s worth checking how a B-complex blend fits with the nutrients you get each day.",
        "What does B-complex add?",
        "Several B vitamins help your body use energy from food. The ingredients vary by formulation, and more vitamins don’t necessarily translate to more energy or weight loss.",
        "Bring the labels of your supplements to the visit. Your clinician can check for overlapping ingredients, review the amounts in this blend and discuss whether your symptoms suggest a specific deficiency.",
        "bvit",
    ),
    "stella-plus": Guide(
        "When fine lines become more noticeable, the right starting point is a routine your skin can tolerate consistently.",
        "What can I expect for fine lines?",
        "Tretinoin, one of the ingredients in Stella+, can soften the appearance of fine wrinkles over time. It can also cause dryness and peeling. The added benefit of this exact combination over tretinoin alone is uncertain.",
        "Discuss past reactions to retinoids, sun exposure and any hormone-sensitive conditions. Your clinician can review whether a formula containing estriol and a copper peptide fits your skin and medical history.",
        "skin",
    ),
    "cashmere": Guide(
        "If you’re curious about copper peptides and retinoids, Cashmere brings both into one formula alongside caffeine and niacinamide.",
        "How might my skin change?",
        "Topical tretinoin can reduce the appearance of fine lines. Evidence for tretinoin alone can’t predict how much caffeine or a copper peptide adds. Irritation is possible, particularly if your routine already includes a retinoid.",
        "Show your clinician the cleansers, exfoliants and serums you use. They can help identify ingredients that may irritate your skin and compare this blend with a simpler routine.",
        "skin",
    ),
    "vitality": Guide(
        "If your skin feels more sensitive than it used to, finding a comfortable way to address fine lines starts with the products you already use.",
        "What role does tretinoin play?",
        "Tretinoin may soften fine wrinkles with continued use. Redness, dryness and sensitivity to sunlight can affect how well you tolerate it. Vitality also contains niacinamide and estriol, a form of estrogen.",
        "Talk through dry patches, sun protection and any history of hormone-sensitive conditions. Your clinician can explain when to consider an option without estriol.",
        "skin",
    ),
    "vitality-plus": Guide(
        "Comparing Vitality and Vitality+? Both contain tretinoin, estriol and niacinamide. The difference is the addition of finasteride.",
        "Does the extra ingredient help?",
        "Tretinoin can improve the appearance of fine lines. There’s no clear evidence that adding finasteride improves that result. Finasteride applied to skin can enter the bloodstream and cause side effects.",
        "Your clinician can explain why finasteride might be considered and compare alternatives. Discuss pregnancy plans and accidental transfer to others. The FDA has not approved a topical finasteride product.",
        "skin fin",
    ),
    "sildenafil": Guide(
        "If you can get an erection but struggle to maintain it, sildenafil may help. You can discuss what’s happening in a private visit with a licensed clinician.",
        "How does sildenafil help?",
        "During sexual stimulation, sildenafil increases blood flow to the penis. This can make it easier to get and keep an erection. It works for a shorter period than tadalafil and doesn’t increase sexual desire.",
        "Discuss how often symptoms occur, heart health and medications. Combining sildenafil with nitrates such as nitroglycerin can cause a dangerous drop in blood pressure. Headaches and flushing can occur.",
        "sildenafil ed",
    ),
    "tadalafil": Guide(
        "If planning intimacy around medication feels stressful, tadalafil offers a longer window of flexibility for some people with erectile dysfunction.",
        "What does a longer window mean?",
        "Tadalafil can help you respond to sexual stimulation for up to 36 hours after a dose. An erection should still subside after sex. Seek emergency care if it lasts four hours or more.",
        "Your clinician can discuss timing, back pain or headaches, and whether your heart health and medicines make tadalafil a safe choice. Never combine it with nitrates such as nitroglycerin.",
        "tadalafil ed",
    ),
    "zafemy": Guide(
        "Prefer a weekly reminder to a daily pill? Zafemy is a birth control patch that delivers two hormones through your skin to help prevent pregnancy.",
        "How does a patch fit into my week?",
        "You change the patch weekly for three weeks, followed by a patch-free week. It avoids a daily pill, but can irritate the skin. It may be less effective at 198 pounds or more.",
        "Your clinician will review clot risk, weight, blood pressure and smoking. Zafemy must not be used if your BMI is 30 or higher, or if you smoke and are over 35.",
        "patch",
    ),
    "norethindrone": Guide(
        "Looking for a birth control pill without estrogen? The norethindrone mini-pill uses progestin alone to help prevent pregnancy.",
        "What’s different about the mini-pill?",
        "Norethindrone thickens cervical mucus to help keep sperm from reaching an egg. It may suit people who need to avoid estrogen. Taking it at the same time each day matters, and bleeding can be irregular.",
        "Bring up shift work, travel or anything that makes a consistent schedule difficult. Your clinician can check for medication interactions and explain when you’d need backup contraception.",
        "mini",
    ),
    "sprintec": Guide(
        "Sprintec is a daily birth control pill that combines norgestimate and ethinyl estradiol to help prevent pregnancy.",
        "What might change about my cycle?",
        "Sprintec works mainly by preventing ovulation. A scheduled pill pack can make bleeding more predictable for some people. Spotting and nausea can occur, especially early on.",
        "Discuss how you’ve felt on previous pills. Your clinician will review blood pressure, migraines, smoking and blood clot risk. Estrogen-containing pills can raise the risk of serious clots.",
        "sprintec pill",
    ),
    "combination-pill": Guide(
        "A combination pill may fit if you want pregnancy prevention that’s easy to carry with you and you’re comfortable taking a tablet every day.",
        "How do I compare pills?",
        "Combination pills use estrogen and progestin to prevent ovulation. Depending on the formulation, periods may become lighter or more predictable. Different pills can also affect spotting and nausea.",
        "Confirm the exact pill and pack schedule with your clinician. Discuss prior side effects, migraines with aura, smoking and blood pressure. Estrogen can increase the risk of blood clots.",
        "pill",
    ),
    "contraceptive-ring": Guide(
        "A vaginal ring gives you an alternative to remembering a daily pill or wearing a patch on your skin.",
        "How does a ring prevent pregnancy?",
        "A flexible ring releases estrogen and progestin to help prevent ovulation. It stays in place for weeks at a time. The replacement schedule varies by product, and irritation or spotting can occur.",
        "Your clinician can explain placement, timing and what to do if the ring slips out. Review migraines, smoking and clot history together because estrogen can increase the risk of blood clots.",
        "ring",
    ),
    "biotin-finasteride-minoxidil": Guide(
        "If a scalp treatment is hard to fit into your morning routine, a capsule may sound appealing. The first step is confirming the type of hair loss you have.",
        "Could a capsule slow thinning?",
        "Oral finasteride can slow male pattern hair loss. Oral minoxidil is used off-label for hair loss and can affect blood pressure and heart rate. The benefit of adding biotin to this combination is uncertain.",
        "Your clinician can review your hairline, blood pressure, heart history and possible sexual side effects from finasteride. Discuss pregnancy risks and mention biotin before lab tests because it can affect some results.",
        "hair oral",
    ),
    "minoxidil-biotin-finasteride": Guide(
        "This scalp treatment combines minoxidil and finasteride with biotin. It’s an option to discuss if you’re noticing gradual thinning at the crown or hairline.",
        "Can a scalp treatment help preserve hair?",
        "Topical minoxidil can slow some types of pattern hair loss and help some people regrow hair. The added benefit of biotin in this blend is uncertain. Topical finasteride can enter the bloodstream and cause side effects.",
        "Your clinician can compare the blend with minoxidil alone and review scalp sensitivity, possible sexual side effects and how to avoid transferring finasteride to others, especially anyone who is pregnant.",
        "hair fin",
    ),
    "minoxidil-dutasteride-biotin": Guide(
        "If your part is widening, an evaluation can help distinguish female pattern hair loss from temporary shedding. This capsule is listed for women.",
        "What’s the goal of this combination?",
        "The aim is to slow thinning and encourage growth. Dutasteride reduces a hormone involved in pattern hair loss. Both dutasteride and oral minoxidil are used off-label for this purpose. Evidence for this exact blend is limited.",
        "Dutasteride can harm a developing fetus. Discuss pregnancy potential and prevention with your clinician. Oral minoxidil can affect heart rate and blood pressure, so a review of heart health is important.",
        "womenshair oral",
    ),
    "minoxidil-finasteride": Guide(
        "For gradual thinning at the crown, keeping the hair you have can matter as much as regrowth. A clinician can help you set a realistic goal for both.",
        "How do the two ingredients differ?",
        "Topical minoxidil can support regrowth in some people with pattern hair loss. Finasteride targets a hormone involved in thinning. The FDA has not approved topical finasteride, and applying it to your scalp can still cause side effects elsewhere.",
        "Your clinician can compare this blend with minoxidil alone, review sexual or mood-related side effects and explain how to prevent transfer to others. Discuss pregnancy risks and how to compare progress photos over several months.",
        "hair fin",
    ),
    "minoxidil-finasteride-tretinoin": Guide(
        "If you’ve tried a simpler scalp treatment, start with what changed, how long you used it and whether it irritated your skin.",
        "Would more ingredients help?",
        "Topical minoxidil can help with pattern hair loss. The added benefit of this five-ingredient formula is uncertain. Tretinoin may irritate the scalp, and finasteride can enter the bloodstream even when applied to skin.",
        "Your clinician can explain why a steroid such as fluocinolone might be considered, how long it would be appropriate and whether a simpler option fits better. Review pregnancy risks and accidental transfer of finasteride.",
        "hair fin",
    ),
    "minoxidil-spironolactone-biotin": Guide(
        "For women noticing gradual thinning across the top of the scalp, a clinician can help determine whether hormones may be playing a role.",
        "When might spironolactone help?",
        "Spironolactone can slow thinning in some women with female pattern hair loss. Both spironolactone and oral minoxidil are used off-label for hair loss. The response to this specific combination varies.",
        "Discuss pregnancy plans and how your blood pressure, heart and kidney health affect your options. Spironolactone can raise potassium, so your clinician may recommend blood tests. Mention biotin before testing because it can affect some lab results.",
        "womenshair oral",
    ),
}

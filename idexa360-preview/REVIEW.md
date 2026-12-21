# IDEXA360 preview · December 15, 2026

## December 18 update

The launch review confirmed pricing review and go-live direction. WordPress legal pages were migrated as published, including the note about omitted terms. See [launch status and remaining checks](LAUNCH.md). The following is the original preview checklist.

## Original review requests

1. **Catalog scope.** The shared Excel view went from row 1 to row 26. Confirm whether rows 2–25 contain any changes for this launch and whether MIC, MIC/B12 and MIC/B-Complex should remain listed. Confirm that each highlighted item is ready for public display. These are preview prices only.
2. **Two product names.** Confirm the full name of the $39.99, 28-tablet combination pill in row 41 and the exact brand of the $109.99 contraceptive ring in row 42. The preview uses descriptive labels for both. Have the clinical team verify every formulation, eligibility restriction, package, strength and price before release. The site gives no dosing directions.
3. **Fees and availability.** Confirm which other prices include consultations, labs or shipping, where each service is available, and the B12 starting price unit. The current site shows $20 without a time period. Confirm current starting prices for existing products, including the nasal spray found on the homepage. Verify that the signup portal can actually handle the new categories.
4. **Release review.** Confirm clinical copy, patient notices and the approved legal source. The [existing terms page](https://idexa360.com/terms/) contains a note in place of part of the terms. Keep that route and /disclaimer/ available on WordPress until complete approved copies are migrated. Validate the original policy fragments. Confirm the support address and patient support workflow before retiring the existing contact form.

## Price sources

The December 15 website feedback confirms that the $275/month testosterone starting price includes labs and prescribed medication. The five steps, lab categories and training photograph are based on the [existing testosterone page](https://idexa360.com/testosterone-replacement-therapy-trt/). The three additional care category portraits are generated illustrations.

The December 11 IDEXA-Health Products and Prices workbook supplied the following visible rows. Where several package choices share a name, they appear together.

| Source | Preview treatment grouping |
| --- | --- |
| 26–28 | Three MIC options at $79.99 for 10 mL |
| 29–32 | Four dermatology products at $119.99 or $239.99 for 30 g |
| 33–37 | Two men's health listings at $109.99 for the listed three-month supply |
| 38–42 | Five birth control listings with explicit pack sizes |
| 43–51 | Six hair loss listings with capsule or topical packages |

The [homepage](https://idexa360.com/), [directory](https://idexa360.com/all-treatments/), and individual WordPress pages supplied eight existing listings, portal destinations, the support contacts and care process. [FDA information on compounding](https://www.fda.gov/drugs/human-drug-compounding/compounding-and-fda-questions-and-answers) informs the disclosure. This review does not establish clinical suitability or regulatory approval.

## Release boundaries

- The GitHub Pages design preview is public with noindex set. Its source and review notes remain in a private repository. Production WordPress, DNS, the chatbot, clinical systems, analytics and automations are unchanged.
- The patient login and sign-up links open the existing external sites. Both returned HTTP 200. No account creation, appointment, medical intake, purchase or real patient data was tested.
- The preview has no form submission, cookies, third-party scripts or chat. Searches stay on the page. Confirm the approved live contact flow and privacy requirements before adding any tracking or form.
- Before replacing WordPress, preserve legacy URL routing, review the map of redirects, restore approved indexing and the sitemap, and verify patient handoffs on staging. Never publish this whole preview over the current domain without keeping the legal pages accessible.

## Clinical review of the updated pages

Please have a licensed medical reviewer check each guide in care.py against the exact product offered, including contraindications, pregnancy considerations and state availability. Links provide background on ingredients or the class of treatment. They do not imply endorsement of IDEXA360 formulations. Confirm all potential benefits, risks, compounded and off-label descriptions before moving to the main site. Confirm how patients book and follow up with licensed clinicians.

Additional references used for the preview include the [NIH B12 fact sheet](https://ods.od.nih.gov/factsheets/VitaminB12-Consumer/), [NIH exercise supplement review](https://ods.od.nih.gov/factsheets/ExerciseAndAthleticPerformance-HealthProfessional/), [Mayo Clinic discussion of B12 and weight loss](https://www.mayoclinic.org/healthy-lifestyle/weight-loss/expert-answers/vitamin-b12-injections/faq-20058145), and [sermorelin release study](https://pubmed.ncbi.nlm.nih.gov/8329825/).

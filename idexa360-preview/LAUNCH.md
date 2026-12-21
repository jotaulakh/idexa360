# IDEXA360 launch and verification

## Environments

[Public domain](https://idexa360.com/) is canonical. The [Azure deployment](https://red-cliff-01fa5af0f.8.azurestaticapps.net/) is served by idexa360-web in idexa360-web-rg, East US 2. [GitHub Pages](https://robertjackson-engage.github.io/idexa360-preview/) is a separate design preview built from gh-pages. Changes to main do not deploy either site automatically.

Use Python 3.10 or later and Node 22. Build from a clean checkout. Keep the source, launch docs, validation tokens and deployment credentials outside the hosted directory. In a shell with curl 8.7 or newer, run the following to reproduce the release and compare to the deployed site.

```sh
set -e
python3 build.py
python3 verify.py
node --check assets/site.js
node --test tests/contact.cjs
out="$(mktemp -d)"
python3 package_azure.py "$out/site" --launch
python3 verify_launch.py "$out/site"
python3 verify_launch.py "$out/site" --origin https://red-cliff-01fa5af0f.8.azurestaticapps.net
```

Run the last command after deploying, once Azure finishes distributing the build. When the custom domain is primary, use https://idexa360.com as the origin. For an offline design review, use dist or portable.py. For an Azure review package omit --launch. Only the launch build removes both indexing blocks and the review banner, and generates robots.txt and sitemap.xml. Never deploy raw dist as production.

For an authorized redeploy, confirm the active subscription and the app hostname before using the Static Web Apps CLI. Keep shell tracing off and use an environment variable for the deployment key.

```sh
(
  set -e
  set +x
  app=idexa360-web
  group=idexa360-web-rg
  host="$(az staticwebapp show -n "$app" -g "$group" --query defaultHostname -o tsv)"
  test "$host" = red-cliff-01fa5af0f.8.azurestaticapps.net
  SWA_CLI_DEPLOYMENT_TOKEN="$(az staticwebapp secrets list -n "$app" -g "$group" --query properties.apiKey -o tsv)"
  test -n "$SWA_CLI_DEPLOYMENT_TOKEN"
  export SWA_CLI_DEPLOYMENT_TOKEN
  cd "$out"
  swa deploy ./site --api-location ./api --api-language node --api-version 22 --env production --no-use-keychain
)
```

For the isolated Azure test environment add --staging to both the --launch package command and each verify_launch.py command. Use --env migration for deployment and its own hostname for verification. Staging blocks delivery and sends a noindex header. Deploy the matching site and api directories together every time. The generated api/mode.json and api/redirects.json belong to that release.

## Migration decisions

- [WordPress map](wordpress.csv) covers the 31 entries from the four public sitemaps on December 18. Keep 19 page paths, permanently redirect the alternate landing page and four relevant archives, and serve real 404 responses for seven unrelated theme and author archives. Unknown paths also return 404. Add any additional campaign or Search Console URLs to the map or the redirect dictionary in package_azure.py.
- Test /wp-sitemap.xml, /strength/, /terms/#Texas-policy, /?page_id=3#PrivacyPolicy and /all-treatments/#tab-strength. Legacy paths use Azure rewrites to a function that returns a 301 to an allowlisted local path. Preserve the entire incoming query, including duplicate keys, before any destination fragment. Avoid replacing this with Azure static redirects, which lost queries in testing. WordPress page_id and p links and old treatment tabs use a fixed JavaScript mapping. Only the recognized routing parameter and consumed tab are removed. Test campaign links on both hosts after DNS changes.
- The two legal pages and medical footer notice in legal/ were copied from WordPress. Compare their text with the approved originals before updating. The published Terms section ends with a note describing omitted clauses. Obtain the complete approved language separately. Do not generate missing terms. The consent text is informational.
## Measurement and contact

- The launch scripts run on idexa360.com and www.idexa360.com. No optional tag runs until the visitor opts in. Cookie settings in the footer lets visitors change their choices. Global Privacy Control disables both choices. The existing GA opt-out disables Analytics.
- GTM-5ZVH34VK configures GA4 G-7VEM4CTEK3 once. Avoid a separate GA config. Only campaign fields and click identifiers are included in the Analytics page URL. Signup links emit signup_click or Click_Button_ScheduleConsultation on detail pages. Verify the signup property and conversion events separately with the portal owner. Keep personal or medical data out of campaign names and IDs.
- GTM-THLZPKR4 contains the Meta pixel and loads only with marketing consent on the home, About and Goals pages with permitted URL fields. Neither container runs on Contact, Terms or Disclaimer. Recheck published container contents before adding any new tags. Use an isolated browser with collection requests intercepted to verify no requests before consent, one GA page view per permitted load, and no contact fields in tracking.
- The contact page posts to /api/contact. The Azure function forwards just the four original fields and fixed form identifiers to WordPress Contact Form 7 form 2728 on page 2716. The WordPress mail configuration controls recipients. The function checks for mail_sent and never retries automatically. The Azure preview host disables the send button.
- **Keep WordPress, its mail transport and its certificate active after cutover.** The function connects directly to 208.109.77.171 using TLS for idexa360.com. Arrange renewal independently of the public A record or move the backend to a dedicated hostname with a valid certificate before retiring that address. Update api/contact/delivery.js and retest if the origin changes.
- Monitor GET /api/contact for HTTP 200 and ok true. It checks the live form schema without sending mail. This check cannot verify inbox delivery. After cutover, coordinate one approved non-sensitive test and confirm actual receipt with the recipient. Check GA Realtime and both consent paths on the public domain.

## Cutover

1. Keep GoDaddy nameservers and email, app and signup records intact. Obtain the current validation values from Azure for the apex and www. Wait for both domains and certificates to validate. See [Azure migration instructions](https://learn.microsoft.com/en-us/azure/static-web-apps/custom-domain#zero-downtime-migration).
2. At the agreed window change only the website A and www CNAME using the live production app values. Select idexa360.com as the Azure default domain after routing is in place. Check HTTP, HTTPS, both hosts, deep paths, queries and certificate validity. Ensure www reaches the matching apex path.
3. Rerun verify_launch.py on the public origin. Check navigation on mobile, treatment details, phone, email, signup and login. Verify robots and sitemap on the canonical domain. Submit /sitemap.xml to the verified Search Console property and inspect representative pages, crawl errors, indexed URLs, impressions and clicks against the pre-move baseline.
4. Keep WordPress operational for the form and rollback. For a failed switch restore the prior A @ to 208.109.77.171 and CNAME www to idexa360.com. Allow for DNS caches and recheck both hosts. Do not change any portal records.

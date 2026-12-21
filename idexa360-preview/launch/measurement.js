(() => {
  if (window.idexaRedirecting) return;
  if (!['https://idexa360.com', 'https://www.idexa360.com'].includes(location.origin)) return;
  const property = 'G-7VEM4CTEK3';
  const key = 'idexa360.choices.v1';
  const panel = document.querySelector('.choices');
  const settings = document.getElementById('cookie-settings');
  const analytics = panel.querySelector('[name=analytics]');
  const marketing = panel.querySelector('[name=marketing]');
  const disabled = 'ga-disable-' + property;
  const gpc = navigator.globalPrivacyControl === true;
  const optOut = document.cookie.split(/;\s*/).includes(disabled + '=true') || window[disabled] === true;
  let saved;
  try { saved = JSON.parse(localStorage.getItem(key)); } catch { /* Optional storage. */ }
  analytics.disabled = optOut || gpc;
  marketing.disabled = gpc;
  analytics.checked = !analytics.disabled && saved?.analytics === true;
  marketing.checked = !marketing.disabled && saved?.marketing === true;
  const privatePage = ['/contact-us/','/terms/','/disclaimer/'].includes(location.pathname);
  const general = ['/','/about-us/','/goals/'].includes(location.pathname);
  const permitted = !privatePage && !gpc;
  settings.hidden = false;
  settings.addEventListener('click', () => {
    panel.hidden = false;
    panel.querySelector('button').focus();
  });
  // Only load integrations after a choice, never on forms or patient/legal notices.
  let loaded = false;
  function start() {
    if (loaded || !permitted) return;
    const measure = analytics.checked && !analytics.disabled;
    const parameters = [...new URLSearchParams(location.search)];
    const attribution = ([name, value]) =>
      /^(utm_[a-z0-9_]+|gclid|dclid|gbraid|wbraid|msclkid|fbclid|srsltid|_gl)$/i.test(name) &&
      !value.includes('@');
    // Meta reads the actual URL. Skip it when the URL carries arbitrary fields.
    const ads = general && marketing.checked && !marketing.disabled &&
      parameters.every(attribution) && ['', '#main', '#care', '#how', '#faq'].includes(location.hash);
    if (!measure && !ads) return;
    loaded = true;
    function load(id, layerName) {
      const layer = window[layerName] = window[layerName] || [];
      layer.push({'gtm.start':Date.now(), event:'gtm.js'});
      const tag = document.createElement('script');
      tag.async = true;
      tag.src = 'https://www.googletagmanager.com/gtm.js?id=' + id +
        (layerName === 'dataLayer' ? '' : '&l=' + layerName);
      document.head.appendChild(tag);
    }
    if (measure) {
      window.dataLayer = window.dataLayer || [];
      const gtag = window.gtag = function () { window.dataLayer.push(arguments); };
      gtag('consent', 'default', {analytics_storage:'granted', ad_storage:'denied',
        ad_user_data:'denied', ad_personalization:'denied'});
      const page = new URL(location.origin + location.pathname);
      // Keep attribution without copying arbitrary URL fields into GA.
      for (const [name,value] of parameters.filter(attribution)) {
        page.searchParams.append(name, value);
      }
      gtag('set', {page_location:page.href, page_referrer:'', allow_google_signals:false,
        allow_ad_personalization_signals:false, linker:{domains:['signup.idexa360.com']}});
      // This published container already configures G-7VEM4CTEK3. A second
      // gtag('config') would count the same page twice.
      load('GTM-5ZVH34VK', 'dataLayer');
      document.addEventListener('click', event => {
        const link = event.target.closest('a[href^="https://signup.idexa360.com/"]');
        if (!link) return;
        const name = link.closest('.detail') ? 'Click_Button_ScheduleConsultation' : 'signup_click';
        gtag('event', name, {send_to:property, destination:'signup'});
      });
    }
    // The second container runs a Meta pixel. Keep its startup event isolated.
    if (ads) load('GTM-THLZPKR4', 'idexaMarketing');
  }
  function save() {
    const choice = {analytics:analytics.checked && !analytics.disabled,
      marketing:marketing.checked && !marketing.disabled};
    try { localStorage.setItem(key, JSON.stringify(choice)); } catch { /* This page only. */ }
    panel.hidden = true;
    if (loaded) {
      window[disabled] = true;
      location.reload();
    } else start();
  }
  panel.querySelector('[data-save]').addEventListener('click', save);
  panel.querySelector('[data-decline]').addEventListener('click', () => {
    analytics.checked = marketing.checked = false;
    save();
  });
  window.gaOptout = () => {
    document.cookie = disabled + '=true; Max-Age=31536000; Path=/; Secure; SameSite=Lax';
    analytics.checked = false;
    save();
  };
  if (!saved && permitted && !optOut) panel.hidden = false;
  else start();
})();

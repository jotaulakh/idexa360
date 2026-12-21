(() => {
  const form = document.getElementById('contact');
  const submit = form.querySelector('[type=submit]');
  const status = form.querySelector('[role=status]');
  if (!['https://idexa360.com', 'https://www.idexa360.com'].includes(location.origin)) {
    status.textContent = 'Preview only. Messages can be sent on idexa360.com.';
    return;
  }
  submit.disabled = false;
  form.addEventListener('submit', async event => {
    event.preventDefault();
    if (submit.disabled) return;
    const values = Object.fromEntries(new FormData(form));
    for (const input of form.querySelectorAll('[required]')) {
      if (!input.value.trim()) {
        input.focus();
        status.textContent = 'Please complete the required fields.';
        return;
      }
    }
    submit.disabled = true;
    form.setAttribute('aria-busy', 'true');
    status.textContent = 'Sending…';
    const controller = new AbortController();
    const timeout = setTimeout(() => controller.abort(), 22000);
    try {
      const response = await fetch('/api/contact', {
        method:'POST', credentials:'omit', referrerPolicy:'origin', redirect:'error', signal:controller.signal,
        headers:{'Content-Type':'application/json', 'X-Idexa-Form':'contact'},
        body:JSON.stringify(values)
      });
      if (response.status === 400) {
        status.textContent = 'Check your name, email address and subject, then try again.';
      } else if (response.status === 429) {
        status.textContent = 'Please wait a minute before trying again, or call our team.';
      } else if (response.ok && (await response.json()).ok === true) {
        form.reset();
        status.textContent = 'Thanks for contacting us. Your message was sent.';
      } else {
        throw new Error();
      }
    } catch {
      status.textContent = 'We couldn’t confirm delivery. Your message is still here. Please contact us by phone or email.';
    } finally {
      clearTimeout(timeout);
      form.removeAttribute('aria-busy');
      submit.disabled = false;
      status.focus();
    }
  });
})();

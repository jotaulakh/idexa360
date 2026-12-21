'use strict';
const https = require('node:https');
const endpoint = '/wp-json/contact-form-7/v1/contact-forms/2728/feedback';
const fields = {'your-name':400, 'your-email':400, 'your-subject':400, 'your-message':2000};

// Keep the existing CF7 mail routing after public DNS moves to Azure. TLS still
// checks the original hostname. Never follow a redirect with a visitor's data.
function wordpress(data) {
  return new Promise((resolve, reject) => {
    const req = https.request({
      hostname: '208.109.77.171', servername: 'idexa360.com',
      path: endpoint + (data ? '' : '/schema'), method: data ? 'POST' : 'GET',
      headers: {
        Host: 'idexa360.com', Accept: 'application/json',
        ...(data && {'Content-Type':data.type, 'Content-Length':data.body.length,
          Origin:'https://idexa360.com', Referer:'https://idexa360.com/contact-us/'})
      },
      signal: AbortSignal.timeout(10000)
    }, response => {
      let result = '';
      response.setEncoding('utf8');
      response.on('error', reject);
      response.on('data', chunk => {
        result += chunk;
        if (result.length > 32768) response.destroy(new Error('Unexpected response size'));
      });
      response.on('end', () => {
        if (response.statusCode !== 200) return reject(new Error('Origin unavailable'));
        try { resolve(JSON.parse(result)); } catch { reject(new Error('Unexpected response')); }
      });
    });
    req.on('error', reject);
    req.end(data?.body);
  });
}

async function ready() {
  const {rules} = await wordpress();
  return Object.entries(fields).every(([field, length]) =>
    rules.some(r => r.field === field && r.rule === 'maxlength' && Number(r.threshold) === length) &&
    rules.some(r => r.field === field && r.rule === 'required') === (field !== 'your-message'));
}

function validate(input) {
  if (!input || typeof input !== 'object' || input.website) return null;
  const clean = {};
  for (const [key, max] of Object.entries(fields)) {
    const value = input[key] ?? '';
    if (typeof value !== 'string' || value.length > max || value.includes('\0')) return null;
    if (key !== 'your-message' && (!value.trim() || /[\r\n]/.test(value))) return null;
    clean[key] = value.trim();
  }
  return /^[^\s@<>]+@[^\s@<>]+\.[^\s@<>]+$/.test(clean['your-email']) ? clean : null;
}

async function send(values, transport = wordpress) {
  const form = new FormData();
  const meta = {_wpcf7:'2728', _wpcf7_version:'6.2.6', _wpcf7_locale:'en_US',
    _wpcf7_unit_tag:'wpcf7-f2728-p2716-o1', _wpcf7_container_post:'2716', _wpcf7_posted_data_hash:''};
  for (const [key,value] of Object.entries(meta)) form.set(key,value);
  for (const key of Object.keys(fields)) form.set(key,values[key]);
  const encoded = new Response(form);
  const result = await transport({
    type: encoded.headers.get('content-type'),
    body: Buffer.from(await encoded.arrayBuffer())
  });
  return Number(result.contact_form_id) === 2728 && result.status === 'mail_sent';
}
module.exports = {ready, validate, send};

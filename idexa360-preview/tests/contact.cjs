'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const {send, validate} = require('../api/contact/delivery');
const sample = {'your-name':'Example', 'your-subject':'Test', 'your-email':'test@example.invalid'};

test('require the original fields and reject invalid or oversized submissions', () => {
  assert.equal(validate(sample)['your-message'], '');
  for (const key of Object.keys(sample)) {
    assert.equal(validate({...sample, [key]:'   '}), null);
    assert.equal(validate({...sample, [key]:'Header\r\nBcc: invalid'}), null);
  }
  for (const bad of [{website:'spam'}, {'your-subject':'x'.repeat(401)},
    {'your-message':'x'.repeat(2001)}, {'your-email':'invalid'}, {'your-name':[]}]) {
    assert.equal(validate({...sample, ...bad}), null);
  }
});

test('send only the original CF7 fields and require the matching mail confirmation', async () => {
  const clean = validate({...sample, 'your-message':'Line one\nLine two', _wpcf7:'12', to:'ignore'});
  const sent = await send(clean, async ({body, type}) => {
    const form = await new Response(body, {headers:{'Content-Type':type}}).formData();
    assert.equal(form.get('_wpcf7'), '2728');
    assert.equal(form.get('_wpcf7_unit_tag'), 'wpcf7-f2728-p2716-o1');
    assert.equal(form.has('to'), false);
    assert.equal(form.get('your-message').replace(/\r/g,''), clean['your-message']);
    for (const key of Object.keys(sample)) assert.equal(form.get(key), sample[key]);
    return {contact_form_id:2728, status:'mail_sent'};
  });
  assert.equal(sent,true);
  for (const response of [{}, {contact_form_id:12,status:'mail_sent'},
    {contact_form_id:2728,status:'mail_failed'}, {contact_form_id:2728,status:'spam'}]) {
    assert.equal(await send(clean, async () => response), false);
  }
});

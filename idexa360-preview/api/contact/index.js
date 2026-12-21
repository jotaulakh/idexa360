'use strict';
const delivery = require('./delivery');
const origins = new Set(['https://idexa360.com','https://www.idexa360.com']);
let checkedUntil = 0;
const recent = [];
module.exports = async (context, req) => {
  const reply = (status, ok = false) => {
    context.res = {status, headers:{'Cache-Control':'no-store','Content-Type':'application/json'},body:{ok}};
  };
  try {
    // Read-only readiness check. It cannot trigger mail.
    if (req.method === 'GET') {
      if (Date.now() >= checkedUntil) {
        if (!await delivery.ready()) return reply(503);
        checkedUntil = Date.now() + 60000;
      }
      return reply(200, true);
    }
    if (!require('../mode.json').send || req.method !== 'POST' || !origins.has(req.headers.origin) ||
        req.headers['x-idexa-form'] !== 'contact' ||
        !/^application\/json(?:;|$)/i.test(req.headers['content-type'] || '')) return reply(403);
    if (Number(req.headers['content-length']) > 24000) return reply(413);
    const values = delivery.validate(req.body);
    if (!values) return reply(400);
    // Backstop against automated floods per worker, in addition to CF7 filtering.
    const now = Date.now();
    while (recent.length && recent[0] <= now - 60000) recent.shift();
    if (recent.length >= 20) return reply(429);
    recent.push(now);
    if (!await delivery.send(values)) return reply(502);
    reply(200,true);
  } catch {
    // Never log the request, the WordPress response or a visitor's details.
    reply(503);
  }
};

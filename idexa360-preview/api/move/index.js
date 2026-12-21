// The package builder generates only local destinations. Never accept a target URL from a request.
const routes = require('../redirects.json');
module.exports = async (context, req) => {
  const key = req.params.key;
  if (!Object.hasOwn(routes, key)) {
    context.res = { status: 404 };
    return;
  }
  const [path, hash] = routes[key].split('#');
  const query = new URL(req.url).search;
  context.res = {
    status: 301,
    headers: {
      Location: path + query + (hash ? '#' + hash : ''),
      'Cache-Control': 'private, no-store',
    },
    body: ''
  };
};

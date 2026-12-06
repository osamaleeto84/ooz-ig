// Local server for UI tests: serves public/ and runs the API on an in-memory PGlite database.
const http = require('http'), fs = require('fs'), path = require('path');
const { PGlite } = require('@electric-sql/pglite');
const db = require('../api/_db');
const api = require('../api/index.js');
process.env.ADMIN_KEY = process.env.ADMIN_KEY || 'local-admin-key-123456';
const PUB = path.join(__dirname, '..', 'public');
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.webp': 'image/webp', '.png': 'image/png', '.woff2': 'font/woff2', '.json': 'application/json', '.webmanifest': 'application/manifest+json' };
async function main(port) {
  const pg = new PGlite(); db.setDb(async (t, p) => (await pg.query(t, p)).rows);
  const srv = http.createServer((req, res) => {
    if (req.url.startsWith('/api')) {
      let body = ''; req.on('data', c => body += c); req.on('end', () => {
        req.body = body; const out = { statusCode: 200, h: {} };
        const r = { setHeader: (k, v) => res.setHeader(k, v), status(c) { res.statusCode = c; return this; }, json(o) { res.setHeader('content-type', 'application/json'); res.end(JSON.stringify(o)); }, end() { res.end(); } };
        api(req, r);
      }); return;
    }
    let f = decodeURIComponent(req.url.split('?')[0]); if (f.endsWith('/')) f += 'index.html';
    const fp = path.join(PUB, path.normalize(f).replace(/^(\.\.[\/\\])+/, ''));
    if (!fp.startsWith(PUB) || !fs.existsSync(fp)) { res.statusCode = 404; return res.end('nf'); }
    res.setHeader('content-type', TYPES[path.extname(fp)] || 'application/octet-stream'); fs.createReadStream(fp).pipe(res);
  });
  await new Promise(r => srv.listen(port, r));
  return { srv, pg };
}
module.exports = main;
if (require.main === module) main(Number(process.argv[2] || 8787)).then(() => console.log('listening'));

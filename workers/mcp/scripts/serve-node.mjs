#!/usr/bin/env node
/**
 * Run the same server without Cloudflare: a plain Node HTTP adapter around the app.
 *
 *   OLN_BASE_URL=https://example.org/oln/ PORT=8788 node scripts/serve-node.mjs
 *
 * On a public hostname, also set ALLOWED_HOSTNAMES=mcp.example.org so Host checks pass.
 * Node's fetch ignores HTTPS_PROXY unless NODE_USE_ENV_PROXY=1 is set.
 */
import { createServer } from 'node:http';
import { createApp } from '../src/app.ts';

const MAX_BODY = 65_536;
const app = createApp({
  env: {
    OLN_BASE_URL: process.env.OLN_BASE_URL ?? '',
    ALLOWED_HOSTNAMES: process.env.ALLOWED_HOSTNAMES,
    ALLOWED_ORIGIN_HOSTNAMES: process.env.ALLOWED_ORIGIN_HOSTNAMES,
    RATE_LIMIT_PER_MINUTE: process.env.RATE_LIMIT_PER_MINUTE,
  },
});
const ctx = { waitUntil() {}, passThroughOnException() {} };

const server = createServer(async (incoming, outgoing) => {
  try {
    const chunks = [];
    let size = 0;
    for await (const chunk of incoming) {
      size += chunk.length;
      if (size > MAX_BODY) {
        outgoing.writeHead(413).end('request body too large\n');
        return;
      }
      chunks.push(chunk);
    }
    const headers = new Headers();
    for (const [name, value] of Object.entries(incoming.headers)) {
      if (value !== undefined) headers.set(name, Array.isArray(value) ? value.join(', ') : value);
    }
    if (incoming.socket.remoteAddress) headers.set('cf-connecting-ip', incoming.socket.remoteAddress);
    const method = incoming.method ?? 'GET';
    const request = new Request(`http://${incoming.headers.host ?? 'localhost'}${incoming.url ?? '/'}`, {
      method, headers, body: method === 'GET' || method === 'HEAD' ? undefined : Buffer.concat(chunks),
    });
    const response = await app.fetch(request, ctx);
    outgoing.writeHead(response.status, Object.fromEntries(response.headers));
    outgoing.end(Buffer.from(await response.arrayBuffer()));
  } catch {
    outgoing.writeHead(500).end('internal error\n');
  }
});
const port = Number(process.env.PORT ?? 8788);
server.listen(port, process.env.HOST ?? '127.0.0.1', () => {
  console.log(`oln-mcp listening on http://${process.env.HOST ?? '127.0.0.1'}:${port}/mcp`);
});

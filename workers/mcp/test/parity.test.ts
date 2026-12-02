/**
 * Local and remote parity: every call recorded from the Python server in
 * tests/fixtures/mcp/cases.json must get the same answer from this Worker, served the
 * fixture site that the Python build published.
 */
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { test } from 'node:test';
import { CONTRACT, TOOLS } from '../src/contract.ts';
import { VERSION } from '../src/version.ts';
import { FIXTURES, app, fakeUpstream, fixtureText, initialize, rpc } from './helpers.ts';

const recorded = JSON.parse(fixtureText('cases.json'));

function label(entry: any): string {
  const params = entry.params ?? {};
  return `${entry.method} ${params.name ?? params.uri ?? ''} ${JSON.stringify(params.arguments ?? '')}`.slice(0, 120);
}

test('initialize identifies the server and offers tools and resources', async () => {
  const reply = await initialize(app(fakeUpstream()));
  const result = reply.result;
  assert.equal(result.serverInfo.name, recorded.initialize.serverInfo.name);
  assert.equal(result.serverInfo.version, recorded.initialize.serverInfo.version);
  assert.equal(result.serverInfo.version, VERSION);
  assert.equal(result.instructions, CONTRACT.instructions);
  assert.equal(result.instructions, recorded.initialize.instructions);
  assert.ok(result.capabilities.tools);
  assert.ok(result.capabilities.resources);
});

test('the Worker version matches the repository VERSION file', () => {
  const version = readFileSync(new URL('../../../VERSION', import.meta.url), 'utf8').trim();
  assert.equal(VERSION, version);
  const pkg = JSON.parse(readFileSync(new URL('../package.json', import.meta.url), 'utf8'));
  assert.equal(pkg.version, version);
});

test('tool discovery lists exactly the shared contract', async () => {
  const reply = await rpc(app(fakeUpstream()), 'tools/list');
  assert.deepEqual(reply.result.tools, TOOLS);
});

for (const entry of recorded.cases) {
  test(`parity: ${label(entry)}`, async () => {
    const reply = await rpc(app(fakeUpstream()), entry.method, entry.params);
    if (entry.error) {
      assert.ok(reply.error, `expected error ${entry.error.code}, got ${JSON.stringify(reply.result)?.slice(0, 200)}`);
      assert.equal(reply.error.code, entry.error.code);
      // The SDK checks the shape of tools/call itself and words that refusal its own way.
      const shapeRejectedBySdk = entry.method === 'tools/call'
        && (typeof entry.params.arguments !== 'object' || Array.isArray(entry.params.arguments));
      if (!shapeRejectedBySdk) assert.equal(reply.error.message, entry.error.message);
      return;
    }
    assert.ok(reply.result, `expected a result, got ${JSON.stringify(reply.error)}`);
    const expected = entry.result;
    if (entry.method === 'tools/call') {
      assert.equal(reply.result.content.length, 1);
      assert.equal(reply.result.content[0].type, 'text');
      assert.ok(!reply.result.content[0].text.includes('\n'), 'results are compact JSON');
      assert.deepEqual(JSON.parse(reply.result.content[0].text), JSON.parse(expected.content[0].text));
    } else if (entry.method === 'resources/read') {
      const [got] = reply.result.contents;
      const [want] = expected.contents;
      assert.equal(got.uri, want.uri);
      assert.equal(got.mimeType, want.mimeType);
      if (want.mimeType === 'application/json' && entry.params.uri !== 'oln://federation.json') {
        assert.deepEqual(JSON.parse(got.text), JSON.parse(want.text));
      } else {
        assert.equal(got.text, want.text);
      }
    } else if (entry.method === 'ping') {
      assert.deepEqual(reply.result, {});
    } else {
      assert.deepEqual(reply.result, expected);
    }
  });
}

test('every contract tool is exercised by the shared cases', () => {
  const called = new Set(recorded.cases.filter((entry: any) => entry.method === 'tools/call' && entry.result)
    .map((entry: any) => entry.params.name));
  for (const tool of TOOLS) assert.ok(called.has(tool.name), tool.name);
});

test('fixture path is the shared one', () => {
  assert.ok(FIXTURES.endsWith('tests/fixtures/mcp/'));
});

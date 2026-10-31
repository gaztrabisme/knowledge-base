// Real gateway authority with synthetic catalog and KB; no graph/model calls.
import { pathToFileURL } from 'node:url';
import { readFileSync } from 'node:fs';
import { bindBudgets } from '../../scripts/fp/ab_gateway_authority.mjs';
const base = pathToFileURL(process.env.AB9_PI_ROOT + '/packages/gateway/');
const { fixture } = await import(new URL('test/helpers.ts', base));
const { Gateway } = await import(new URL('src/gateway.ts', base));
const { listen } = await import(new URL('src/server.ts', base));
const { sha256 } = await import(new URL('src/config.ts', base));
const spec = JSON.parse(readFileSync(0, 'utf8'));
const callbacks = [];
const original = fixture({ after: f => callbacks.push(f) });
await original.gateway.close();
const config = original.config;
config.index_snapshot = 'fp-P2:developer_knowledge_v10';
config.clients = ['control', 'treatment'].map(arm => ({
  id: arm, owner_scope: 'gary', project_scope: 'pi-mind', privacy_scope: 'owner-private',
  token_sha256: sha256('synthetic-' + arm), active_budget: { id: 'ab9-' + arm, cap: 6000 },
  allowed_tools: spec[arm],
}));
const gateway = new Gateway(config, { kb: original.kb, memory: new Map() });
let server;
try {
  bindBudgets(gateway, await gateway.tokenizer.ready);
  server = await listen(gateway);
  console.log(JSON.stringify({ url: `http://127.0.0.1:${server.address().port}/mcp` }));
} catch (error) {
  console.error(error.code + ': ' + error.message);
  await gateway.close();
  process.exit(3);
}
process.once('SIGTERM', async () => {
  server.closeAllConnections();
  await new Promise(resolve => server.close(resolve));
  await gateway.close();
  process.exit(0);
});

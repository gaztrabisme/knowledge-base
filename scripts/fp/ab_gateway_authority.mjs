#!/usr/bin/env node
// Operator-only budget creation. This administration is never exposed as a tool.
import { pathToFileURL } from 'node:url';
export function bindBudgets(gateway, counter) {
  for (const who of gateway.config.clients) {
    const budget = who.active_budget;
    if (!budget || budget.cap !== 6000) throw new Error('study active budget required');
    const existing = gateway.store.db.prepare('SELECT * FROM budgets WHERE id=?').get(budget.id);
    if (!existing) gateway.store.openBudget(budget.id, budget.cap, who, counter);
    const bound = gateway.store.budget(who, budget.id);
    if (!bound || bound.cap !== 6000 || bound.counter !== counter || bound.client !== who.id)
      throw new Error('existing budget differs; never reset it');
  }
}

async function main() {
  const [piRoot, configPath] = process.argv.slice(2);
  if (!piRoot || !configPath || process.argv.length !== 4) throw new Error('pi root and private config required');
  const base = pathToFileURL(piRoot + '/packages/gateway/src/');
  const { loadConfig } = await import(new URL('config.ts', base));
  const { Gateway } = await import(new URL('gateway.ts', base));
  const { listen } = await import(new URL('server.ts', base));
  const gateway = new Gateway(loadConfig(configPath));
  try {
    bindBudgets(gateway, await gateway.tokenizer.ready);
    const server = await listen(gateway);
  const close = () => {
    server.close(() => { void gateway.close().then(() => process.exit(0)); });
    server.closeIdleConnections();
  };
  process.once('SIGTERM', close);
  process.once('SIGINT', close);
  } catch {
    await gateway.close();
    throw new Error('configuration or budget refused');
  }
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  main().catch(() => {
  process.stderr.write('AB9 authority refused configuration/budget; no reset performed.\n');
    process.exitCode = 1;
  });
}

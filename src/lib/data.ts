// Loads the fact tables from data/*.csv at build time.
//
// THE PUBLISHING GUARD (CLAUDE.md, "Statuses on the public site"):
// rows with status "needs_verification" are NEVER included in a normal build.
// They are included only when drafts are explicitly allowed:
//   - SHOW_DRAFT_FACTS=1 (used by `npm run dev` and `npm run build:draft` on this computer), or
//   - a Cloudflare Preview build of a branch other than main (WORKERS_CI_BRANCH is set and not "main").
// A build of main (the live site) therefore never shows unverified facts.
import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { parse } from 'csv-parse/sync';

export type Row = Record<string, string>;

const PUBLIC_STATUSES = new Set(['verified', 'unresolved', 'disputed']);

export function draftsAllowed(): boolean {
  if (process.env.SHOW_DRAFT_FACTS === '1') return true;
  const branch = process.env.WORKERS_CI_BRANCH;
  return Boolean(branch) && branch !== 'main';
}

function load(table: string): Row[] {
  const text = readFileSync(join(process.cwd(), 'data', `${table}.csv`), 'utf8');
  return parse(text, { columns: true, skip_empty_lines: true }) as Row[];
}

function visible(rows: Row[]): Row[] {
  const drafts = draftsAllowed();
  return rows.filter((r) => PUBLIC_STATUSES.has(r.status) || (drafts && r.status === 'needs_verification'));
}

export function loadFacts() {
  const sources = load('sources');
  const entities = visible(load('entities'));
  const ids = new Set(entities.map((e) => e.entity_id));
  // A connection or power is shown only if every part of government it names is shown too.
  const relationships = visible(load('relationships')).filter((r) => ids.has(r.from_id) && ids.has(r.to_id));
  const powers = visible(load('powers')).filter((p) => ids.has(p.office_id));
  return { sources, entities, relationships, powers, drafts: draftsAllowed() };
}

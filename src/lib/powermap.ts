// Turns the fact rows into what the power map shows. No facts live here: every sentence the
// map shows comes from a data row, and each one carries that row's source so readers can check it.
import type { Row } from './data';

export interface FactRef {
  id: string;
  sourceTitle: string;
  locator: string;
  deepLink: string;
  archiveUrl: string;
  evidence: string;
  status: string;
}

export interface Line {
  text: string;
  ref: FactRef;
}

export interface NodeDetail {
  id: string;
  name: string;
  short: string;
  branch: string;
  summary: Line | null;
  chosen: Line[];
  roles: Line[];
  powers: Line[];
  badge: string; // short "how chosen" label shown on the map itself
}

export interface Edge {
  id: string;
  from: string;
  to: string;
  label: string;
}

const VERB: Record<string, string> = {
  elects: 'Elected by',
  appoints: 'Appointed by',
  co_chairs: 'Co-chaired by',
};

const ROLE: Record<string, string> = {
  presides_over: 'Presides over',
  co_chairs: 'Co-chairs',
  appoints: 'Appoints',
  confirms: 'Confirms appointments made by',
  member_of: 'Part of',
};

const EDGE_LABEL: Record<string, string> = {
  elects: 'elects',
  appoints: 'appoints',
  confirms: 'confirms appointments',
  presides_over: 'presides over',
  co_chairs: 'co-chairs',
  member_of: 'part of',
};

export function buildMap(entities: Row[], relationships: Row[], powers: Row[], sources: Row[]) {
  const sourceById = new Map(sources.map((s) => [s.source_id, s]));
  const nameOf = new Map(entities.map((e) => [e.entity_id, e.short_name || e.name]));
  const lower = (id: string) => {
    const n = nameOf.get(id) ?? id;
    // "Governor" -> "the governor"; names that are proper nouns stay as they are.
    return /^(Governor|Lieutenant governor|Speaker|Secretary of state|Attorney general|Comptroller|Land commissioner|Agriculture commissioner)$/.test(n)
      ? `the ${n.toLowerCase()}`
      : n === 'Voters' ? 'Texas voters' : n === 'House' ? 'Texas House members' : n === 'Senate' ? 'the Texas Senate' : n;
  };

  const ref = (r: Row, id: string): FactRef => ({
    id,
    sourceTitle: sourceById.get(r.source_id)?.title ?? r.source_id,
    locator: r.source_locator,
    deepLink: r.deep_link,
    archiveUrl: r.archive_url,
    evidence: r.evidence,
    status: r.status,
  });

  const withDetail = (base: string, r: Row) => {
    const extra = [r.count, r.conditions, r.term_length ? `Term: ${r.term_length}` : ''].filter(Boolean);
    return extra.length ? `${base}. ${extra.join('. ')}.` : `${base}.`;
  };

  const cap = (t: string) => t.charAt(0).toUpperCase() + t.slice(1);
  const low = (t: string) => t.charAt(0).toLowerCase() + t.slice(1);
  const isVacancy = (r: Row) => /vacanc/i.test(r.conditions);
  const isChair = (r: Row) => r.relationship_id.endsWith('-chair');
  const isPartial = (r: Row) => r.relationship_type === 'appoints' && Boolean(r.count);

  // How a part of government is chosen, written from that part's point of view.
  const chosenText = (r: Row): string => {
    const from = lower(r.from_id);
    if (r.relationship_type === 'co_chairs') return `Co-chaired by ${from}.`;
    if (isChair(r)) return `Its chair is appointed by ${from}, ${low(r.conditions)}. Chair's term: ${r.term_length}.`;
    if (isPartial(r)) return `Members include ${r.count} appointed by ${from}.`;
    if (isVacancy(r)) return `Vacancies: appointed by ${from}, ${low(r.conditions)}.`;
    return withDetail(`${VERB[r.relationship_type]} ${from}`, r);
  };
  // What a part of government does to another part, written from the actor's point of view.
  const roleText = (r: Row): string => {
    const to = lower(r.to_id);
    if (isChair(r)) return `Appoints the chair of ${/^the /.test(to) ? to : `the ${to}`}, ${low(r.conditions)}. Chair's term: ${r.term_length}.`;
    if (isPartial(r)) return `Appoints ${r.count} to ${/^the /.test(to) ? to : `the ${to}`}.`;
    if (isVacancy(r)) return `Fills vacancies on ${/^the /.test(to) ? to : `the ${to}`} by appointment, ${low(r.conditions).replace(/^only to fill a vacancy, /, '')}.`;
    const the = /^(the |Texas voters)/.test(to) ? to : `the ${to}`;
    if (r.relationship_type === 'elects') return withDetail(`Elects ${the}`, r);
    return withDetail(`${ROLE[r.relationship_type] ?? r.relationship_type} ${the}`, r);
  };

  const nodes: NodeDetail[] = entities.map((e) => {
    const id = e.entity_id;
    const incoming = relationships.filter((r) => r.to_id === id && r.from_id !== id && ['elects', 'appoints', 'co_chairs'].includes(r.relationship_type));
    const chosen = incoming.map((r) => ({ text: chosenText(r), ref: ref(r, r.relationship_id) }));
    for (const r of relationships.filter((r) => r.to_id === id && r.from_id === id && r.count)) {
      chosen.push({ text: `${r.count}.`, ref: ref(r, r.relationship_id) });
    }

    const outgoing = relationships.filter((r) => r.from_id === id && r.to_id !== id && r.relationship_type !== 'member_of');
    const roles = outgoing.map((r) => ({ text: roleText(r), ref: ref(r, r.relationship_id) }));
    for (const r of relationships.filter((r) => r.from_id === id && r.to_id === id && r.relationship_type === 'appoints')) {
      roles.push({ text: withDetail('Fills vacancies in state and district offices by appointment', r), ref: ref(r, r.relationship_id) });
    }

    const pw = powers.filter((p) => p.office_id === id).map((p) => ({ text: p.power_summary, ref: ref(p, p.power_id) }));

    // Short label on the map box. Only states how the office itself is filled.
    const main = incoming.find((r) => r.relationship_type === 'elects')
      ?? incoming.find((r) => r.relationship_type === 'appoints' && !isVacancy(r) && !isChair(r) && !isPartial(r));
    const chairs = incoming.filter((r) => r.relationship_type === 'co_chairs');
    let badge = '';
    if (main?.relationship_type === 'elects') {
      badge = main.from_id === 'texas-voters'
        ? `Elected by voters${/^\d/.test(main.term_length) ? ` · ${main.term_length}` : ''}`
        : `Elected by ${lower(main.from_id)}`;
    } else if (main) {
      badge = `Appointed by ${lower(main.from_id).replace(/^the /, '')}`;
    } else if (chairs.length) {
      badge = `Co-chairs: ${chairs.map((r) => (nameOf.get(r.from_id) ?? r.from_id).toLowerCase()).join(' and ')}`;
    }

    return {
      id,
      name: e.name,
      short: e.short_name || e.name,
      branch: e.branch,
      summary: e.one_sentence ? { text: e.one_sentence, ref: ref(e, id) } : null,
      chosen,
      roles,
      powers: pw,
      badge,
    };
  });

  const edges: Edge[] = relationships
    .filter((r) => r.from_id !== r.to_id)
    .map((r) => ({ id: r.relationship_id, from: r.from_id, to: r.to_id, label: EDGE_LABEL[r.relationship_type] ?? r.relationship_type }));

  return { nodes, edges };
}

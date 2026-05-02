import { getCollection, type CollectionEntry } from 'astro:content';
import { readFile } from 'node:fs/promises';
import { fileURLToPath } from 'node:url';
import { dirname, resolve } from 'node:path';

export type ChapterEntry = CollectionEntry<'chapters'>;

export interface FigureRow {
  id: string;
  chapter: string;
  source_tool: string;
  source_id: string;
  page: string;
  caption_ja: string;
  attribution_ja: string;
  rights: string;
  out_path: string;
}

const HERE = dirname(fileURLToPath(import.meta.url));
const MANIFEST_PATH = resolve(HERE, '../../../book/figures/manifest.tsv');

let _figures: FigureRow[] | null = null;

export async function getAllFigures(): Promise<FigureRow[]> {
  if (_figures) return _figures;
  const text = await readFile(MANIFEST_PATH, 'utf8');
  const lines = text.trim().split(/\r?\n/);
  const header = lines.shift()!.split('\t');
  _figures = lines.map((line) => {
    const cells = line.split('\t');
    const row: any = {};
    header.forEach((h, i) => { row[h] = cells[i] ?? ''; });
    return row as FigureRow;
  });
  return _figures;
}

export async function getFiguresForChapter(chapterId: string): Promise<FigureRow[]> {
  const all = await getAllFigures();
  return all.filter((r) => r.chapter === chapterId);
}

export type ChapterKind = 'preface' | 'prologue' | 'chapter' | 'epilogue' | 'notes';

export interface ChapterInfo {
  entry: ChapterEntry;
  slug: string;        // URL slug (filename without prefix)
  order: number;       // sortable order
  kind: ChapterKind;
  title: string;
  kindLabel: string;   // small uppercase label shown above title
  navLabel: string;    // sidebar text
}

const PREFIX_RE = /^(\d{2})_(.+)$/;

function deriveOrder(id: string): number {
  const m = id.match(PREFIX_RE);
  if (!m) return 999;
  return parseInt(m[1], 10);
}

function deriveSlug(id: string): string {
  // id is filename without extension, e.g. "02_第1章" or "00_凡例"
  // Slug: drop the numeric prefix to get clean URL like "第1章"
  const m = id.match(PREFIX_RE);
  if (!m) return id;
  return m[2];
}

function deriveKind(id: string, order: number): ChapterKind {
  if (id.includes('凡例')) return 'preface';
  if (id.includes('序章')) return 'prologue';
  if (id.includes('終章')) return 'epilogue';
  if (id.includes('典拠')) return 'notes';
  return 'chapter';
}

function deriveTitleFromBody(body: string): string | undefined {
  const m = body.match(/^#\s+(.+?)\s*$/m);
  if (!m) return undefined;
  return m[1].trim();
}

function deriveLabels(info: { kind: ChapterKind; order: number; title: string; id: string }): { kindLabel: string; navLabel: string } {
  switch (info.kind) {
    case 'preface':
      return { kindLabel: '凡例', navLabel: '凡例' };
    case 'prologue':
      return { kindLabel: '序章', navLabel: '序章' };
    case 'epilogue':
      return { kindLabel: '終章', navLabel: '終章' };
    case 'notes':
      return { kindLabel: '巻末', navLabel: '典拠ノート' };
    case 'chapter': {
      // chapter number = order - 1 (since 序章 = order 1)
      const chNum = info.order - 1;
      return { kindLabel: `第${chNum}章`, navLabel: `第${chNum}章` };
    }
  }
}

export async function getChapterIndex(): Promise<ChapterInfo[]> {
  const entries = await getCollection('chapters');
  const items = entries.map((entry) => {
    const id = entry.id; // e.g. "02_第1章"
    const order = deriveOrder(id);
    const kind = deriveKind(id, order);
    const slug = deriveSlug(id);
    const title = deriveTitleFromBody(entry.body ?? '') ?? id;
    const labels = deriveLabels({ kind, order, title, id });
    return {
      entry,
      slug,
      order,
      kind,
      title,
      ...labels,
    } satisfies ChapterInfo;
  });
  items.sort((a, b) => a.order - b.order);
  return items;
}

export function findNeighbours(items: ChapterInfo[], slug: string): { prev?: ChapterInfo; next?: ChapterInfo; current?: ChapterInfo } {
  const idx = items.findIndex((i) => i.slug === slug);
  if (idx === -1) return {};
  return {
    prev: idx > 0 ? items[idx - 1] : undefined,
    next: idx < items.length - 1 ? items[idx + 1] : undefined,
    current: items[idx],
  };
}

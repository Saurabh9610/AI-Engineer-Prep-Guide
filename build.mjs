// Builds the self-contained, offline handbook: AI-Engineer-Interview-Handbook.html
// Usage: node build.mjs
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import temml from 'temml';

const ROOT = path.dirname(fileURLToPath(import.meta.url));
const P = (...p) => path.join(ROOT, ...p);
const read = (f) => fs.readFileSync(f, 'utf8');
const OUT = P('AI-Engineer-Interview-Handbook.html');

const errors = [];
const warnings = [];

// ---------- data ----------
const book = JSON.parse(read(P('content', 'book.json')));

function mergeJsonDir(dir, key) {
  const d = P('content', dir);
  if (!fs.existsSync(d)) return [];
  const seen = new Map();
  for (const f of fs.readdirSync(d).filter((f) => f.endsWith('.json')).sort()) {
    let arr;
    try { arr = JSON.parse(read(path.join(d, f))); }
    catch (e) { errors.push(`${dir}/${f}: invalid JSON (${e.message})`); continue; }
    for (const item of arr) {
      const k = String(item[key] || '').trim().toLowerCase();
      if (!k) continue;
      if (seen.has(k)) {
        const prev = seen.get(k);
        // keep the first definition; merge aliases
        if (item.aliases) prev.aliases = [...new Set([...(prev.aliases || []), ...item.aliases])];
        continue;
      }
      seen.set(k, { ...item });
    }
  }
  return [...seen.values()].sort((a, b) => String(a[key]).localeCompare(String(b[key]), 'en', { sensitivity: 'base' }));
}
const glossary = mergeJsonDir('glossary', 'term');
const technologies = mergeJsonDir('technologies', 'name');

// ---------- chapters ----------
const chapDir = P('content', 'chapters');
const chapterFiles = fs.readdirSync(chapDir).filter((f) => /^ch\d{2}.*\.html$/.test(f)).sort();
const byChapter = new Map();
for (const f of chapterFiles) {
  const n = parseInt(f.slice(2, 4), 10);
  if (!byChapter.has(n)) byChapter.set(n, []);
  byChapter.get(n).push(f);
}

const allChapters = book.parts.flatMap((p) => p.chapters.map((c) => ({ ...c, part: p })));
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

let chaptersHtml = '';
for (const ch of allChapters) {
  const files = byChapter.get(ch.n);
  if (!files) continue;
  ch.available = true;
  const body = files.map((f) => read(path.join(chapDir, f))).join('\n');
  chaptersHtml += `
<section class="view chapter" id="ch${ch.n}" data-chapter="${ch.n}" data-title="${esc(ch.title)}" data-priority="${esc(ch.priority || '')}">
<header class="ch-head">
  <p class="ch-kicker">Part ${ch.part.num} · ${esc(ch.part.title)}</p>
  <p class="ch-number">Chapter ${ch.n}</p>
  <h1>${esc(ch.title)}</h1>
  ${ch.lede ? `<p class="ch-lede">${esc(ch.lede)}</p>` : ''}
</header>
${body}
</section>`;
}
for (const n of byChapter.keys()) {
  if (!allChapters.find((c) => c.n === n)) errors.push(`content/chapters/ch${String(n).padStart(2, '0')}*.html has no chapter ${n} in book.json`);
}

let front = read(P('content', 'front.html'));
let back = read(P('content', 'back.html'));
let content = front + chaptersHtml + back;

// ---------- math ----------
const unescapeHtml = (s) => s.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&');
let mathCount = 0;
function renderTex(src, display) {
  mathCount++;
  try {
    return temml.renderToString(unescapeHtml(src.trim()), { displayMode: display, throwOnError: true, trust: false });
  } catch (e) {
    errors.push(`Math error: ${e.message.split('\n')[0]} in: ${src.trim().slice(0, 80)}`);
    return `<code class="tex-error">${esc(src)}</code>`;
  }
}
content = content.replace(/<tex-block>([\s\S]*?)<\/tex-block>/g, (_, s) => `<div class="math-block">${renderTex(s, true)}</div>`);
content = content.replace(/<tex>([\s\S]*?)<\/tex>/g, (_, s) => renderTex(s, false));

// ---------- ids & cross-references ----------
const ids = new Map();
for (const m of content.matchAll(/\sid="([^"]+)"/g)) ids.set(m[1], (ids.get(m[1]) || 0) + 1);
for (const [id, count] of ids) if (count > 1) errors.push(`Duplicate id "${id}" (${count}x)`);

const pendingRefs = [];
content = content.replace(/<a class="xref" href="#([^"]+)">([\s\S]*?)<\/a>/g, (all, id, text) => {
  if (ids.has(id)) return all;
  pendingRefs.push(id);
  return `<span class="xref pending" title="Not written yet">${text}<span class="pending-tag">pending</span></span>`;
});

// generated views own these ids (rendered by app.js), plus runtime-only targets
const runtimeIds = new Set(['contents', 'roadmap-tables', 'glossary-list', 'question-index', 'tech-index', 'revision-list']);
for (const m of content.matchAll(/href="#([^"]+)"/g)) {
  const id = m[1];
  if (!ids.has(id) && !runtimeIds.has(id)) errors.push(`Broken link: #${id}`);
}
for (const g of glossary) if (g.ref && !ids.has(g.ref)) warnings.push(`Glossary "${g.term}" ref #${g.ref} not found`);

// ---------- lint: leftover chatbot phrasing ----------
const plain = content.replace(/<pre[\s\S]*?<\/pre>/g, '').replace(/<[^>]+>/g, ' ');
const banned = [/preparation progress/i, /\bnext topic\b/i, /say next/i, /let'?s move/i, /\bnext:\s*topic/i, /✅/];
for (const re of banned) if (re.test(plain)) warnings.push(`Leftover chatbot phrasing matches ${re}`);
if (/\bTopic \d+\b/.test(plain)) warnings.push('Found "Topic N" wording; prefer "Chapter N" cross-references');

// ---------- tag balance (cheap sanity check) ----------
for (const tag of ['section', 'details', 'figure', 'table', 'aside', 'pre', 'ol', 'ul', 'blockquote']) {
  const open = (content.match(new RegExp(`<${tag}[\\s>]`, 'g')) || []).length;
  const close = (content.match(new RegExp(`</${tag}>`, 'g')) || []).length;
  if (open !== close) errors.push(`Unbalanced <${tag}>: ${open} open vs ${close} close`);
}

// ---------- assemble ----------
const temmlCss = read(P('node_modules', 'temml', 'dist', 'Temml-Local.css')).replace(
  "url('Temml.woff2')",
  `url(data:font/woff2;base64,${fs.readFileSync(P('node_modules', 'temml', 'dist', 'Temml.woff2')).toString('base64')})`
);
const json = (o) => JSON.stringify(o).replace(/</g, '\\u003c');
const bookData = {
  ...book,
  parts: book.parts.map((p) => ({ ...p, chapters: p.chapters.map((c) => ({ ...c, available: byChapter.has(c.n) })) })),
  builtAt: new Date().toISOString().slice(0, 10),
};

let html = read(P('app', 'template.html'));
const fill = (key, value) => { html = html.split(`{{${key}}}`).join(value); };
fill('TITLE', esc(book.title));
fill('CSS', read(P('app', 'styles.css')) + '\n' + temmlCss);
fill('CONTENT', content);
fill('BOOK', json(bookData));
fill('GLOSSARY', json(glossary));
fill('TECH', json(technologies));
fill('JS', read(P('app', 'app.js')));
fs.writeFileSync(OUT, html);
// GitHub Pages serves docs/index.html
fs.mkdirSync(P('docs'), { recursive: true });
fs.writeFileSync(P('docs', 'index.html'), html);
fs.writeFileSync(P('docs', '.nojekyll'), '');

// ---------- report ----------
const written = allChapters.filter((c) => c.available).map((c) => c.n);
console.log(`Built ${path.basename(OUT)} (${(html.length / 1024).toFixed(0)} KB)`);
console.log(`Chapters written: ${written.join(', ') || 'none'} of ${allChapters.length}`);
console.log(`Glossary: ${glossary.length} terms · Technologies: ${technologies.length} · Math: ${mathCount}`);
if (pendingRefs.length) console.log(`Pending cross-references (become links when written): ${[...new Set(pendingRefs)].join(', ')}`);
for (const w of warnings) console.log(`WARN  ${w}`);
for (const e of errors) console.log(`ERROR ${e}`);
process.exitCode = errors.length ? 1 : 0;

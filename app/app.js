/* =========================================================================
   AI Engineer Interview Handbook — reader runtime (offline, no dependencies)
   ========================================================================= */
(function () {
  'use strict';

  // ---------- helpers ----------
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
  const readJSON = (id) => { try { return JSON.parse(document.getElementById(id).textContent); } catch (e) { return null; } };
  const BOOK = readJSON('book-data') || { parts: [] };
  const GLOSSARY = readJSON('glossary-data') || [];
  const TECH = readJSON('tech-data') || [];
  const NS = 'aihb:';
  const store = {
    get(k, d) { try { const v = localStorage.getItem(NS + k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } },
    set(k, v) { try { localStorage.setItem(NS + k, JSON.stringify(v)); } catch (e) { /* storage unavailable */ } },
    del(k) { try { localStorage.removeItem(NS + k); } catch (e) {} },
  };
  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const rxEsc = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  const slug = (s) => String(s).toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
  const debounce = (fn, ms) => { let t; return (...a) => { clearTimeout(t); t = setTimeout(() => fn(...a), ms); }; };
  const chapters = BOOK.parts.flatMap((p) => p.chapters.map((c) => ({ ...c, part: p })));
  const chapterByN = new Map(chapters.map((c) => [c.n, c]));

  const ICON = {
    chev: '<path d="m9 6 6 6-6 6"/>',
    check: '<path d="M20 6 9 17l-5-5"/>',
    copy: '<rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/>',
    left: '<path d="M19 12H5M12 19l-7-7 7-7"/>',
    right: '<path d="M5 12h14M12 5l7 7-7 7"/>',
    x: '<path d="M18 6 6 18M6 6l12 12"/>',
    list: '<path d="M8 6h13M8 12h13M8 18h13M3 6h.01M3 12h.01M3 18h.01"/>',
    bookmark: '<path d="M19 21l-7-5-7 5V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2z"/>',
    clock: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    key: '<circle cx="7.5" cy="15.5" r="4.5"/><path d="m10.7 12.3 9.3-9.3M17 6l3 3M14 9l2 2"/>',
    bulb: '<path d="M9 18h6M10 22h4M12 2a7 7 0 0 0-4 12.7c.6.5 1 1.3 1 2.3h6c0-1 .4-1.8 1-2.3A7 7 0 0 0 12 2z"/>',
    cpu: '<rect x="5" y="5" width="14" height="14" rx="2"/><path d="M9 9h6v6H9zM9 2v3M15 2v3M9 19v3M15 19v3M2 9h3M2 15h3M19 9h3M19 15h3"/>',
    chat: '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
    wrench: '<path d="M14.7 6.3a4 4 0 0 0 5 5L21 12.6 12.6 21a2 2 0 0 1-2.8 0l-.8-.8a2 2 0 0 1 0-2.8L17.4 9l-2.7-2.7z"/>',
    xo: '<path d="M7.9 2h8.2L22 7.9v8.2L16.1 22H7.9L2 16.1V7.9z"/><path d="m15 9-6 6M9 9l6 6"/>',
    alert: '<path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0zM12 9v4M12 17h.01"/>',
    brief: '<rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 7V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v2"/>',
    server: '<rect x="2" y="3" width="20" height="8" rx="2"/><rect x="2" y="13" width="20" height="8" rx="2"/><path d="M6 7h.01M6 17h.01"/>',
    refresh: '<path d="M3 12a9 9 0 0 1 15.5-6.2L21 8M21 3v5h-5M21 12a9 9 0 0 1-15.5 6.2L3 16M3 21v-5h5"/>',
    pin: '<path d="M12 17v5M9 3h6l-1 7 4 3H6l4-3z"/>',
    pencil: '<path d="M12 20h9M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/>',
  };
  const icon = (n) => `<svg class="i" viewBox="0 0 24 24" aria-hidden="true">${ICON[n] || ''}</svg>`;

  const CALLOUTS = {
    key: ['Key Concept', 'key'], simple: ['Simple Explanation', 'bulb'], hood: ['Under the Hood', 'cpu'],
    tip: ['Interview Tip', 'chat'], pro: ['Pro Tip', 'wrench'], mistake: ['Common Mistake', 'xo'],
    warn: ['Warning', 'alert'], example: ['Real-World Example', 'brief'], prod: ['Production Insight', 'server'],
    revision: ['Quick Revision', 'refresh'], remember: ['Remember', 'pin'], note: ["Editor's note", 'pencil'],
  };

  let toastTimer;
  function toast(msg) {
    const t = $('#toast');
    t.textContent = msg; t.classList.add('show');
    clearTimeout(toastTimer); toastTimer = setTimeout(() => t.classList.remove('show'), 1800);
  }

  // =====================================================================
  // 1. Code blocks: syntax highlighting, line numbers, copy
  // =====================================================================
  const KW = {
    python: new Set('False None True and as assert async await break class continue def del elif else except finally for from global if import in is lambda nonlocal not or pass raise return try while with yield match case'.split(' ')),
    js: new Set('async await break case catch class const continue debugger default delete do else export extends finally for from function if import in instanceof let new of return static super switch this throw try typeof var void while with yield true false null undefined'.split(' ')),
    sql: new Set('SELECT FROM WHERE AND OR NOT INSERT INTO VALUES UPDATE SET DELETE CREATE TABLE INDEX VIEW DROP ALTER ADD JOIN LEFT RIGHT INNER OUTER FULL ON AS GROUP BY ORDER HAVING LIMIT OFFSET DISTINCT UNION ALL CASE WHEN THEN ELSE END IS NULL IN LIKE BETWEEN EXISTS ASC DESC PRIMARY KEY FOREIGN REFERENCES WITH OVER PARTITION GRANT REVOKE RETURNING'.split(' ')),
  };
  const PY_BUILTINS = new Set('print len range int str float list dict set tuple open enumerate zip map filter sum min max abs round sorted isinstance type super bool bytes any all iter next getattr setattr hasattr repr format input id hash vars dir callable reversed object Exception ValueError TypeError KeyError RuntimeError PermissionError ConnectionError TimeoutError'.split(' '));
  const PY_CTL = new Set('if elif else for while return try except finally raise with break continue yield await async pass match case import from as'.split(' '));

  function tokenize(code, lang) {
    const out = [];
    const push = (cls, text) => { if (!text) return; const last = out[out.length - 1]; if (last && last[0] === cls) last[1] += text; else out.push([cls, text]); };
    let i = 0; const n = code.length;
    const at = (re) => { re.lastIndex = i; const m = re.exec(code); return m ? m[0] : null; };
    let prevWord = '', lineStart = true;
    const RX = {
      ws: /[ \t]+/y, nl: /\n/y,
      pyCom: /#[^\n]*/y, triple: /("""|''')[\s\S]*?(\1|$)/y,
      str: /[rRbBfFuU]{0,2}("(?:\\.|[^"\\\n])*"?|'(?:\\.|[^'\\\n])*'?)/y,
      dstr: /"(?:\\.|[^"\\\n])*"?/y, sstr: /'(?:\\.|[^'\\\n])*'?/y, bt: /`(?:\\.|[^`\\])*`?/y,
      num: /\b(?:0x[\da-fA-F]+|\d[\d_]*(?:\.\d+)?(?:[eE][+-]?\d+)?)\b/y,
      word: /[A-Za-z_][\w]*/y, dec: /@[\w.]+/y,
      op: /[=+\-*/%<>!&|^~:]+/y, punc: /[()[\]{}.,;]/y,
      jsCom: /\/\/[^\n]*|\/\*[\s\S]*?(\*\/|$)/y, sqlCom: /--[^\n]*/y,
      shVar: /\$\{?[\w]+\}?/y, shFlag: /--?[A-Za-z][\w-]*/y,
      tag: /<\/?[A-Za-z][\w:-]*|\/?>/y, attr: /[A-Za-z_:][\w:.-]*(?==)/y,
    };
    while (i < n) {
      let m;
      if ((m = at(RX.nl))) { push('', m); i += m.length; lineStart = true; continue; }
      if ((m = at(RX.ws))) { push('', m); i += m.length; continue; }
      const startOfLine = lineStart; lineStart = false;
      if (lang === 'python') {
        if ((m = at(RX.pyCom))) { push('t-com', m); i += m.length; continue; }
        if ((m = at(RX.triple))) { push('t-str', m); i += m.length; continue; }
        if ((m = at(RX.str))) { push('t-str', m); i += m.length; continue; }
        if ((m = at(RX.dec))) { push('t-dec', m); i += m.length; continue; }
        if ((m = at(RX.num))) { push('t-num', m); i += m.length; continue; }
        if ((m = at(RX.word))) {
          const prevChar = code[i - 1];
          const nextNon = code.slice(i + m.length).match(/^\s*(.)/);
          let cls = '';
          if (KW.python.has(m)) cls = PY_CTL.has(m) ? 't-ctl' : 't-kw';
          else if (m === 'self' || m === 'cls') cls = 't-kw';
          else if (prevWord === 'def') cls = 't-fn';
          else if (prevWord === 'class') cls = 't-cls';
          else if (prevChar === '.') cls = nextNon && nextNon[1] === '(' ? 't-fn' : 't-var';
          else if (PY_BUILTINS.has(m)) cls = /^[A-Z]/.test(m) ? 't-cls' : 't-fn';
          else if (nextNon && nextNon[1] === '(') cls = /^[A-Z]/.test(m) ? 't-cls' : 't-fn';
          else if (/^[A-Z][A-Z0-9_]+$/.test(m)) cls = 't-num';
          else if (/^[A-Z]/.test(m)) cls = 't-cls';
          push(cls, m); prevWord = m; i += m.length; continue;
        }
      } else if (lang === 'js' || lang === 'ts') {
        if ((m = at(RX.jsCom))) { push('t-com', m); i += m.length; continue; }
        if ((m = at(RX.dstr)) || (m = at(RX.sstr)) || (m = at(RX.bt))) { push('t-str', m); i += m.length; continue; }
        if ((m = at(RX.num))) { push('t-num', m); i += m.length; continue; }
        if ((m = at(RX.word))) {
          const nextNon = code.slice(i + m.length).match(/^\s*(.)/);
          let cls = KW.js.has(m) ? 't-kw' : (nextNon && nextNon[1] === '(') ? 't-fn' : /^[A-Z]/.test(m) ? 't-cls' : '';
          push(cls, m); prevWord = m; i += m.length; continue;
        }
      } else if (lang === 'json') {
        if ((m = at(RX.dstr))) {
          const after = code.slice(i + m.length).match(/^\s*:/);
          push(after ? 't-key' : 't-str', m); i += m.length; continue;
        }
        if ((m = at(/-?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?/y))) { push('t-num', m); i += m.length; continue; }
        if ((m = at(/\b(?:true|false|null)\b/y))) { push('t-kw', m); i += m.length; continue; }
      } else if (lang === 'sql') {
        if ((m = at(RX.sqlCom))) { push('t-com', m); i += m.length; continue; }
        if ((m = at(RX.sstr))) { push('t-str', m); i += m.length; continue; }
        if ((m = at(RX.num))) { push('t-num', m); i += m.length; continue; }
        if ((m = at(RX.word))) {
          const nextNon = code.slice(i + m.length).match(/^\s*(.)/);
          push(KW.sql.has(m.toUpperCase()) ? 't-kw' : (nextNon && nextNon[1] === '(') ? 't-fn' : '', m); i += m.length; continue;
        }
      } else if (lang === 'bash' || lang === 'env') {
        if ((m = at(RX.pyCom))) { push('t-com', m); i += m.length; continue; }
        if ((m = at(RX.dstr)) || (m = at(RX.sstr))) { push('t-str', m); i += m.length; continue; }
        if ((m = at(RX.shVar))) { push('t-var', m); i += m.length; continue; }
        if (lang === 'env' && startOfLine && (m = at(/[A-Za-z_][\w]*(?==)/y))) { push('t-key', m); i += m.length; continue; }
        if ((m = at(/[^\s"'$#|&;<>()]+/y))) {
          let cls = '';
          if (startOfLine || /[|&;]\s*$/.test(code.slice(0, i))) cls = 't-fn';
          else if (/^--?[A-Za-z]/.test(m)) cls = 't-var';
          else if (/^\d+(\.\d+)?$/.test(m)) cls = 't-num';
          push(cls, m); i += m.length; continue;
        }
      } else if (lang === 'yaml') {
        if ((m = at(RX.pyCom))) { push('t-com', m); i += m.length; continue; }
        if (startOfLine && (m = at(/-?\s*[\w.-]+(?=\s*:)/y))) { push('t-key', m); i += m.length; continue; }
        if ((m = at(RX.dstr)) || (m = at(RX.sstr))) { push('t-str', m); i += m.length; continue; }
        if ((m = at(RX.num))) { push('t-num', m); i += m.length; continue; }
      } else if (lang === 'xml' || lang === 'html') {
        if ((m = at(/<!--[\s\S]*?(-->|$)/y))) { push('t-com', m); i += m.length; continue; }
        if ((m = at(RX.tag))) { push('t-tag', m); i += m.length; continue; }
        if ((m = at(RX.attr))) { push('t-attr', m); i += m.length; continue; }
        if ((m = at(RX.dstr))) { push('t-str', m); i += m.length; continue; }
      } else if (lang === 'http') {
        if (startOfLine && (m = at(/(GET|POST|PUT|PATCH|DELETE|HEAD|OPTIONS)\b/y))) { push('t-kw', m); i += m.length; continue; }
        if (startOfLine && (m = at(/[\w-]+(?=:)/y))) { push('t-key', m); i += m.length; continue; }
        if ((m = at(RX.dstr))) { push('t-str', m); i += m.length; continue; }
        if ((m = at(RX.num))) { push('t-num', m); i += m.length; continue; }
      } else {
        // text / output / pseudo: no highlighting, consume line chunks fast
        if ((m = at(/[^\n]+/y))) { push('', m); i += m.length; continue; }
      }
      if ((m = at(RX.op))) { push('t-op', m); i += m.length; continue; }
      if ((m = at(RX.punc))) { push('t-punc', m); i += m.length; continue; }
      push('', code[i]); i++;
    }
    return out;
  }

  function renderLines(tokens) {
    const lines = [[]];
    for (const [cls, text] of tokens) {
      const parts = text.split('\n');
      parts.forEach((p, idx) => {
        if (idx > 0) lines.push([]);
        if (p) lines[lines.length - 1].push(cls ? `<span class="${cls}">${esc(p)}</span>` : esc(p));
      });
    }
    return lines.map((l) => `<span class="ln">${l.join('') || ' '}</span>`).join('');
  }

  const LANG_LABEL = { python: 'Python', bash: 'Terminal', json: 'JSON', sql: 'SQL', yaml: 'YAML', js: 'JavaScript', ts: 'TypeScript', env: 'Environment', http: 'HTTP', text: 'Text', output: 'Output', error: 'Error', pseudo: 'Pseudocode', xml: 'XML', html: 'HTML' };

  function enhanceCode() {
    $$('pre.code').forEach((pre) => {
      const lang = (pre.dataset.lang || 'text').toLowerCase();
      const kind = pre.dataset.kind || '';
      const file = pre.dataset.file || '';
      const codeEl = pre.querySelector('code') || pre;
      const raw = codeEl.textContent.replace(/^\n+/, '').replace(/\s+$/, '');
      const isPlain = ['text', 'output', 'error', 'pseudo'].includes(lang);
      const isTerm = kind === 'terminal';
      const lineCount = raw.split('\n').length;
      const wrap = document.createElement('div');
      const classes = ['cb', 'cb-' + lang];
      if (lang === 'output') classes.push('out', 'no-ln');
      else if (lang === 'text' || lang === 'pseudo') classes.push('text', 'no-ln');
      else if (lang === 'error') classes.push('err', 'no-ln');
      if (isTerm) classes.push('term');
      if (!isPlain && !isTerm && lineCount < 2) classes.push('no-ln');
      wrap.className = classes.join(' ');
      const label = isTerm ? 'Terminal' : (LANG_LABEL[lang] || lang);
      wrap.innerHTML =
        `<div class="cb-head"><span class="cb-dots"><i></i><i></i><i></i></span>` +
        (file ? `<span class="cb-file">${esc(file)}</span>` : '') +
        `<span class="cb-lang">${esc(label)}</span>` +
        `<button class="cb-copy" type="button" aria-label="Copy code">${icon('copy')}<span>Copy</span></button></div>` +
        `<pre tabindex="0"><code>${renderLines(tokenize(raw, lang))}</code></pre>`;
      wrap.querySelector('.cb-copy').dataset.raw = raw;
      pre.replaceWith(wrap);
    });
  }

  async function copyText(text) {
    try { await navigator.clipboard.writeText(text); return true; }
    catch (e) {
      const ta = document.createElement('textarea');
      ta.value = text; ta.style.position = 'fixed'; ta.style.opacity = '0';
      document.body.appendChild(ta); ta.select();
      let ok = false; try { ok = document.execCommand('copy'); } catch (e2) {}
      ta.remove(); return ok;
    }
  }

  // =====================================================================
  // 2. Callouts, Q&A, practice, figures
  // =====================================================================
  function enhanceCallouts() {
    $$('.callout').forEach((c) => {
      if (c.querySelector(':scope > .callout-title')) return;
      const type = Object.keys(CALLOUTS).find((k) => c.classList.contains(k)) || 'note';
      const [title, ic] = CALLOUTS[type];
      const p = document.createElement('p');
      p.className = 'callout-title';
      p.innerHTML = icon(ic) + `<span>${esc(c.dataset.title || title)}</span>`;
      c.prepend(p);
    });
  }

  function enhanceQA() {
    $$('details.qa').forEach((d) => {
      const s = d.querySelector('summary');
      if (!s || s.querySelector('.q-toggle')) return;
      if (d.dataset.level) s.insertAdjacentHTML('beforeend', `<span class="q-level">${esc(d.dataset.level)}</span>`);
      s.insertAdjacentHTML('beforeend', '<span class="q-toggle" aria-hidden="true"></span>');
    });
    $$('.qa-toolbar').forEach((tb) => {
      const group = blockSiblings(tb).filter((el) => el.matches('details.qa'));
      tb.innerHTML = `<span>${group.length} question${group.length === 1 ? '' : 's'} — answer aloud first, then reveal.</span><span class="grow"></span>` +
        '<button class="btn" data-qa="open">Show all answers</button><button class="btn" data-qa="close">Hide all</button>';
      tb.addEventListener('click', (e) => {
        const b = e.target.closest('[data-qa]'); if (!b) return;
        group.forEach((d) => { d.open = b.dataset.qa === 'open'; });
      });
    });
  }

  // elements after `el` up to the next h2 (same parent)
  function blockSiblings(el) {
    const out = []; let n = el.nextElementSibling;
    while (n && n.tagName !== 'H2' && !n.classList.contains('ch-part')) { out.push(n); n = n.nextElementSibling; }
    return out;
  }

  function enhancePractice() {
    const done = store.get('practice', {});
    $$('ol.practice').forEach((ol, oi) => {
      const view = ol.closest('.view');
      const items = $$(':scope > li', ol);
      items.forEach((li, idx) => {
        const id = `${view ? view.id : 'v'}-p${oi}-${idx}`;
        const ref = li.dataset.ref;
        const text = li.innerHTML;
        const refEl = ref && document.getElementById(ref);
        let refLabel = 'Review';
        if (refEl) {
          const sn = refEl.querySelector('.sec-num, .q-num');
          refLabel = sn ? `Review ${sn.textContent.trim()}` : 'Review';
        }
        li.innerHTML = `<input type="checkbox" aria-label="I can answer this">` +
          `<span class="pq-text">${text}</span>` + (refEl ? `<a class="pq-ref" href="#${ref}">${esc(refLabel)}</a>` : '');
        const cb = li.querySelector('input');
        cb.checked = !!done[id]; li.classList.toggle('done', cb.checked);
        cb.addEventListener('change', () => {
          const d = store.get('practice', {}); d[id] = cb.checked; store.set('practice', d);
          li.classList.toggle('done', cb.checked); updateScore();
        });
      });
      const score = document.createElement('p'); score.className = 'practice-score';
      ol.before(score);
      const updateScore = () => { const c = items.filter((li) => li.querySelector('input').checked).length; score.textContent = `${c} of ${items.length} answered confidently`; };
      updateScore();
    });
  }

  function numberFigures() {
    $$('.view').forEach((v) => {
      const n = v.dataset.chapter; let k = 0;
      $$('figure.fig', v).forEach((f) => {
        const cap = f.querySelector(':scope > figcaption');
        k++;
        if (cap && !cap.querySelector('.fig-label')) cap.insertAdjacentHTML('afterbegin', `<span class="fig-label">Figure ${n ? n + '.' : ''}${k}</span>`);
      });
    });
  }

  // =====================================================================
  // 3. Views, chapter heads and feet
  // =====================================================================
  const views = $$('.view');
  const viewIndex = new Map(views.map((v, i) => [v.id, i]));
  const viewTitle = (v) => (v.dataset.chapter ? `Chapter ${v.dataset.chapter} · ` : '') + (v.dataset.title || v.id);
  const sections = (v) => $$(':scope > h2[id]', v);

  function enhanceChapters() {
    $$('.view.chapter').forEach((v) => {
      const head = v.querySelector('.ch-head');
      const secs = sections(v);
      const qs = $$('details.qa', v).length;
      const words = (v.textContent || '').split(/\s+/).length;
      const mins = Math.max(1, Math.round(words / 230));
      const meta = document.createElement('div');
      meta.className = 'ch-meta';
      meta.innerHTML = (v.dataset.priority ? `<span>Priority: <span class="prio" data-p="${esc(v.dataset.priority)}">${esc(v.dataset.priority)}</span></span>` : '') +
        `<span>${secs.length} sections</span>` + (qs ? `<span>${qs} interview questions</span>` : '') + `<span>${icon('clock')} ~${mins} min read</span>`;
      head.append(meta);
      // Section list lives only in the right-hand "On this page" rail (no duplicate box here).
      if (secs.length) {
        const a = document.createElement('a');
        a.className = 'ch-start'; a.href = '#' + secs[0].id;
        a.innerHTML = `Start reading ${icon('right')}`;
        head.append(a);
      }
    });
  }

  function secParts(h) {
    const sn = h.querySelector('.sec-num');
    const num = sn ? sn.textContent.trim() : '';
    const clone = h.cloneNode(true);
    $$('.sec-num, .bm-btn', clone).forEach((x) => x.remove());
    return { num, title: clone.textContent.trim() };
  }
  const secHTML = (h) => { const { num, title } = secParts(h); return (num ? `<span class="sn">${esc(num)}</span>` : '') + esc(title); };

  function buildFooters() {
    const nav = views.filter((v) => v.id !== 'cover');
    views.forEach((v) => {
      if (v.id === 'cover') return;
      const i = nav.indexOf(v);
      const prev = nav[i - 1] || $('#cover'), next = nav[i + 1];
      const foot = document.createElement('footer');
      foot.className = 'view-foot';
      let html = '';
      if (v.classList.contains('chapter')) {
        html += `<label class="complete-box" data-ch="${v.dataset.chapter}"><input type="checkbox"><span><b>Mark chapter ${v.dataset.chapter} as complete</b><small>Tracks your progress in the sidebar and roadmap.</small></span></label>`;
      }
      html += '<nav class="pn">';
      if (prev) html += `<a class="prev" href="#${prev.id}"><small>${icon('left')} Previous</small><b>${esc(viewTitle(prev))}</b></a>`;
      if (next) html += `<a class="next" href="#${next.id}"><small>Next ${icon('right')}</small><b>${esc(viewTitle(next))}</b></a>`;
      html += '</nav>';
      if (v.id !== 'contents') html += `<a class="back-toc" href="#contents">${icon('list')} Back to table of contents</a>`;
      foot.innerHTML = html;
      v.append(foot);
    });
    $$('.complete-box').forEach((box) => {
      const n = +box.dataset.ch; const cb = box.querySelector('input');
      cb.checked = isDone(n); box.classList.toggle('done', cb.checked);
      cb.addEventListener('change', () => {
        setDone(n, cb.checked); box.classList.toggle('done', cb.checked);
        if (cb.checked) toast(`Chapter ${n} marked complete`);
      });
    });
  }

  // ---------- completion ----------
  const isDone = (n) => store.get('done', []).includes(n);
  function setDone(n, on) {
    const s = new Set(store.get('done', []));
    on ? s.add(n) : s.delete(n);
    store.set('done', [...s]);
    refreshProgressUI();
  }
  function refreshProgressUI() {
    const done = store.get('done', []);
    const written = chapters.filter((c) => c.available).length;
    const total = chapters.length;
    const pct = Math.round((done.length / total) * 100);
    $('#sbProgress').innerHTML =
      `<div class="row"><span><b>${done.length}</b> of ${total} topics completed</span><span>${pct}%</span></div>` +
      `<div class="bar"><span style="width:${pct}%"></span></div><div class="row"><span>${written} of ${total} chapters written</span></div>`;
    $$('.toc-status[data-ch]').forEach((s) => {
      const on = done.includes(+s.dataset.ch);
      s.classList.toggle('done', on); s.innerHTML = on ? icon('check') : '';
    });
    $$('.rm-status[data-ch]').forEach((s) => {
      const c = chapterByN.get(+s.dataset.ch);
      if (done.includes(c.n)) { s.className = 'rm-status status-pill done'; s.textContent = 'Completed'; }
      else if (c.available) { s.className = 'rm-status status-pill avail'; s.textContent = 'Available'; }
      else { s.className = 'rm-status status-pill'; s.textContent = 'Pending'; }
    });
    $$('.complete-box').forEach((box) => { const on = done.includes(+box.dataset.ch); box.querySelector('input').checked = on; box.classList.toggle('done', on); });
    renderPartCards();
  }

  // =====================================================================
  // 4. Generated views: cover, contents, roadmap, glossary, questions, tech, revision
  // =====================================================================
  function renderCover() {
    const written = chapters.filter((c) => c.available).length;
    const qCount = $$('details.qa').length;
    $('#coverStats').innerHTML = `<span><b>${BOOK.parts.length}</b> parts</span><span><b>${chapters.length}</b> topics</span>` +
      `<span><b>${written}</b> chapters written</span><span><b>${qCount}</b> interview questions</span><span><b>${GLOSSARY.length}</b> glossary terms</span>`;
    $('#coverEdition').textContent = `${BOOK.edition || ''}${BOOK.builtAt ? ' · Built ' + BOOK.builtAt : ''}`;
    const last = store.get('last', null);
    if (last && last.id && document.getElementById(last.id) && last.id !== 'cover') {
      const a = document.createElement('a');
      a.className = 'primary'; a.href = '#' + last.id;
      a.innerHTML = `Continue reading <small>${esc(last.label || '')}</small>`;
      const acts = $('#coverActions');
      acts.querySelector('.primary').classList.remove('primary');
      acts.prepend(a);
    }
    renderPartCards();
  }
  function renderPartCards() {
    const el = $('#partCards'); if (!el) return;
    const done = store.get('done', []);
    el.innerHTML = BOOK.parts.map((p) => {
      const total = p.chapters.length;
      const written = p.chapters.filter((c) => c.available).length;
      const comp = p.chapters.filter((c) => done.includes(c.n)).length;
      const first = p.chapters.find((c) => c.available);
      return `<a class="part-card" href="#${first ? 'ch' + first.n : 'roadmap'}"><i class="pc-num" aria-hidden="true">${esc(p.num)}</i><small>Part ${p.num}</small><b>${esc(p.title)}</b>` +
        `<p>Chapters ${p.chapters[0].n}–${p.chapters[total - 1].n}</p>` +
        `<div class="bar"><span style="width:${Math.round((written / total) * 100)}%"></span></div>` +
        `<div class="pc-foot"><span>${written}/${total} written</span><span>${comp} completed</span></div></a>`;
    }).join('');
  }

  function renderContents() {
    $('#tocFull').innerHTML = BOOK.parts.map((p) => `<div class="part"><h2 id="toc-${p.id}"><i class="part-roman" aria-hidden="true">${esc(p.num)}</i><small>Part ${p.num}</small>${esc(p.title)}<span class="part-count">${p.chapters.length} chapters · ${p.chapters.filter((c) => document.getElementById('ch' + c.n)).length} written</span></h2><ol class="chs">` +
      p.chapters.map((c) => {
        const v = document.getElementById('ch' + c.n);
        if (v) {
          const secs = sections(v);
          return `<li class="ch"><a href="#ch${c.n}"><span class="n">${c.n}</span><span>${esc(c.title)}</span></a>` +
            `<ul class="secs">${secs.map((h) => `<li><a href="#${h.id}">${secHTML(h)}</a></li>`).join('')}</ul></li>`;
        }
        return `<li class="ch pending"><span class="t"><span class="n">${c.n}</span><span>${esc(c.title)} <span class="status-pill">Pending</span></span></span>` +
          (c.planned ? `<ul class="secs planned">${c.planned.map((t) => `<li>${esc(t)}</li>`).join('')}</ul>` : '') + '</li>';
      }).join('') + '</ol></div>').join('') +
      `<div class="part"><h2 id="toc-back"><small>Back matter</small>Reference</h2><ol class="chs">` +
      ['revision', 'questions', 'glossary', 'technologies'].map((id) => { const v = document.getElementById(id); return v ? `<li class="ch"><a href="#${id}"><span class="n">·</span><span>${esc(v.dataset.title)}</span></a></li>` : ''; }).join('') +
      '</ol></div>';
  }

  function renderRoadmap() {
    $('#roadmap-tables').innerHTML = BOOK.parts.map((p) => `<h2 id="rm-${p.id}">Phase ${p.num.replace(/^I$/, '1').replace(/^II$/, '2').replace(/^III$/, '3')}: ${esc(p.title)}</h2>` +
      '<div class="tbl"><table><thead><tr><th class="num">No.</th><th>Topic</th><th>Priority</th><th>Status</th></tr></thead><tbody>' +
      p.chapters.map((c) => `<tr><td class="num">${c.n}</td><td>${c.available ? `<a href="#ch${c.n}">${esc(c.title)}</a>` : esc(c.title)}</td>` +
        `<td><span class="prio" data-p="${esc(c.priority)}">${esc(c.priority)}</span></td><td><span class="rm-status" data-ch="${c.n}"></span></td></tr>`).join('') +
      '</tbody></table></div>').join('');
  }

  // ---------- search index (built from DOM blocks) ----------
  const BLOCKS = [];
  function textOf(nodes) {
    return nodes.map((n) => {
      const c = n.cloneNode(true);
      $$('style, script, .callout-title, .bm-btn, .cb-head, .q-toggle', c).forEach((x) => x.remove());
      return c.textContent;
    }).join(' ').replace(/\s+/g, ' ').trim();
  }
  function buildBlocks() {
    BLOCKS.length = 0;
    views.forEach((v) => {
      const kids = Array.from(v.children).filter((k) => !k.classList.contains('view-foot'));
      let cur = { id: v.id, view: v, title: v.dataset.title || v.id, num: '', nodes: [] };
      const flush = () => { if (cur.nodes.length) { const text = textOf(cur.nodes); BLOCKS.push({ ...cur, text, lower: text.toLowerCase() }); } };
      kids.forEach((k) => {
        if (k.tagName === 'H2' && k.id) {
          flush();
          const { num, title } = secParts(k);
          cur = { id: k.id, view: v, title, num, nodes: [k] };
        } else if (k.classList.contains('ch-part')) {
          // part dividers belong to the next section
        } else cur.nodes.push(k);
      });
      flush();
    });
  }
  const blockLabel = (b) => {
    const v = b.view;
    const where = v.dataset.chapter ? `Chapter ${v.dataset.chapter}` : (v.dataset.title || '');
    return { where, title: (b.num ? b.num + ' ' : '') + b.title };
  };

  function renderGlossary() {
    const el = $('#glossary-list'); if (!el) return;
    if (!GLOSSARY.length) { el.innerHTML = '<p class="sb-empty">No glossary entries yet.</p>'; return; }
    const groups = new Map();
    GLOSSARY.forEach((g) => {
      const L = (g.term[0] || '#').toUpperCase().replace(/[^A-Z]/, '#');
      if (!groups.has(L)) groups.set(L, []);
      groups.get(L).push(g);
    });
    const chBlocks = BLOCKS.filter((b) => b.view.classList.contains('chapter'));
    let html = '<nav class="letter-nav">' + [...groups.keys()].map((L) => `<a href="#gl-${L}">${L}</a>`).join('') + '</nav>';
    for (const [L, items] of groups) {
      html += `<h3 class="gl-letter" id="gl-${L}">${L}</h3><dl class="gloss">`;
      items.forEach((g) => {
        const re = termRegex(g);
        const refs = chBlocks.filter((b) => re.test(b.text)).slice(0, 12);
        html += `<dt id="g-${slug(g.term)}">${esc(g.term)}${g.aliases && g.aliases.length ? `<small>${esc(g.aliases.join(', '))}</small>` : ''}</dt>` +
          `<dd>${esc(g.def)}${refs.length ? `<div class="refs">${refs.map((b) => `<a href="#${b.id}" title="${esc(b.title)}">${esc(b.num || b.title)}</a>`).join('')}</div>` : ''}</dd>`;
      });
      html += '</dl>';
    }
    el.innerHTML = html;
  }

  function termRegex(g) {
    const names = [g.term, ...(g.aliases || [])].filter((s) => s && s.length >= 2).sort((a, b) => b.length - a.length);
    return new RegExp(`(?<![\\w-])(?:${names.map(rxEsc).join('|')})(?![\\w-])`, g.cs ? '' : 'i');
  }

  function renderTech() {
    const el = $('#tech-index'); if (!el) return;
    if (!TECH.length) { el.innerHTML = '<p class="sb-empty">No technologies indexed yet.</p>'; return; }
    const chBlocks = BLOCKS.filter((b) => b.view.classList.contains('chapter'));
    const cats = [...new Set(TECH.map((t) => t.cat || 'Other'))].sort();
    let html = '<div class="filter-bar" id="techFilter"><input type="search" placeholder="Filter technologies…" aria-label="Filter technologies"></div>';
    html += '<div class="tbl"><table><thead><tr><th>Technology</th><th>What it is</th><th>Category</th><th>Discussed in</th></tr></thead><tbody>';
    TECH.forEach((t) => {
      const re = new RegExp(`(?<![\\w-])${rxEsc(t.name)}(?![\\w-])`, 'i');
      const refs = chBlocks.filter((b) => re.test(b.text)).slice(0, 8);
      html += `<tr data-q="${esc((t.name + ' ' + (t.desc || '') + ' ' + (t.cat || '')).toLowerCase())}"><td>${esc(t.name)}</td><td>${esc(t.desc || '')}</td><td>${esc(t.cat || '')}</td>` +
        `<td><div class="refs">${refs.map((b) => `<a href="#${b.id}" title="${esc(b.title)}">${esc(b.num || b.title)}</a>`).join('')}</div></td></tr>`;
    });
    html += '</tbody></table></div>';
    el.innerHTML = html;
    void cats;
    const inp = el.querySelector('input');
    inp.addEventListener('input', () => {
      const q = inp.value.trim().toLowerCase();
      $$('tbody tr', el).forEach((tr) => { tr.hidden = q && !tr.dataset.q.includes(q); });
    });
  }

  function renderQuestions() {
    const el = $('#question-index'); if (!el) return;
    const levels = [...new Set($$('details.qa').map((d) => d.dataset.level).filter(Boolean))];
    let html = `<div class="filter-bar" id="qFilter"><button class="on" data-l="">All</button>${levels.map((l) => `<button data-l="${esc(l)}">${esc(l)}</button>`).join('')}<input type="search" placeholder="Search questions…" aria-label="Search questions"></div><div id="qList">`;
    $$('.view.chapter').forEach((v) => {
      const qs = $$('details.qa', v);
      if (!qs.length) return;
      html += `<div class="qi-group"><h3 class="qi-ch"><small>Chapter ${v.dataset.chapter}</small>${esc(v.dataset.title)}</h3><ul class="qi-list">`;
      qs.forEach((d) => {
        const num = (d.querySelector('.q-num') || {}).textContent || '';
        const text = (d.querySelector('.q-text') || {}).textContent || '';
        html += `<li data-l="${esc(d.dataset.level || '')}" data-q="${esc(text.toLowerCase())}"><span class="q-num">${esc(num)}</span><a href="#${d.id}">${esc(text)}</a>${d.dataset.level ? `<span class="q-level">${esc(d.dataset.level)}</span>` : ''}</li>`;
      });
      html += '</ul></div>';
    });
    html += '</div>';
    el.innerHTML = html;
    let level = '';
    const inp = el.querySelector('input');
    const apply = () => {
      const q = inp.value.trim().toLowerCase();
      $$('.qi-list li', el).forEach((li) => { li.hidden = (level && li.dataset.l !== level) || (q && !li.dataset.q.includes(q)); });
      $$('.qi-group', el).forEach((g) => { g.hidden = !$$('li', g).some((li) => !li.hidden); });
    };
    el.querySelector('.filter-bar').addEventListener('click', (e) => {
      const b = e.target.closest('button'); if (!b) return;
      level = b.dataset.l; $$('.filter-bar button', el).forEach((x) => x.classList.toggle('on', x === b)); apply();
    });
    inp.addEventListener('input', apply);
  }

  function renderRevision() {
    const el = $('#revision-list'); if (!el) return;
    let html = '';
    $$('.view.chapter').forEach((v) => {
      const blocks = $$('.revision-block', v);
      if (!blocks.length) return;
      html += `<div class="rev-ch"><h2 id="rev-ch${v.dataset.chapter}"><span class="sec-num">${v.dataset.chapter}</span>${esc(v.dataset.title)}</h2>`;
      blocks.forEach((b) => {
        const c = b.cloneNode(true);
        c.removeAttribute('id'); $$('[id]', c).forEach((x) => x.removeAttribute('id'));
        html += c.outerHTML;
      });
      html += `<p><a href="#ch${v.dataset.chapter}">Open chapter ${v.dataset.chapter} →</a></p></div>`;
    });
    el.innerHTML = html || '<p class="sb-empty">Revision sheets appear here as chapters are added.</p>';
  }

  // =====================================================================
  // 5. Glossary auto-links + popover
  // =====================================================================
  const glossByKey = new Map();
  function autolinkGlossary() {
    if (!GLOSSARY.length) return;
    const entries = GLOSSARY.map((g) => ({ g, re: termRegex(g) }));
    GLOSSARY.forEach((g) => glossByKey.set(slug(g.term), g));
    const SKIP = 'a, code, pre, h1, h2, h3, h4, h5, summary, .cb, svg, math, .callout-title, .ch-head, .q-level, .fig figcaption, .flow, .chips, .stage, blockquote.sample, .tbl th';
    $$('.view.chapter').forEach((ch) => {
      const used = new Set();
      const walker = document.createTreeWalker(ch, NodeFilter.SHOW_TEXT, {
        acceptNode(node) {
          const p = node.parentElement;
          if (!p || !node.nodeValue.trim()) return NodeFilter.FILTER_REJECT;
          if (!p.closest('p, li, td, dd')) return NodeFilter.FILTER_REJECT;
          if (p.closest(SKIP)) return NodeFilter.FILTER_REJECT;
          return NodeFilter.FILTER_ACCEPT;
        },
      });
      const queue = []; while (walker.nextNode()) queue.push(walker.currentNode);
      while (queue.length) {
        const node = queue.shift();
        let best = null;
        for (const e of entries) {
          if (used.has(e.g.term)) continue;
          e.re.lastIndex = 0;
          const m = e.re.exec(node.nodeValue);
          if (m && (!best || m.index < best.m.index)) best = { e, m };
        }
        if (!best) continue;
        used.add(best.e.g.term);
        const after = node.splitText(best.m.index);
        const rest = after.splitText(best.m[0].length);
        const a = document.createElement('a');
        a.className = 'gl'; a.href = '#g-' + slug(best.e.g.term); a.dataset.g = slug(best.e.g.term);
        a.textContent = after.nodeValue;
        after.replaceWith(a);
        queue.unshift(rest);
      }
    });
  }

  function initGlossaryPopover() {
    const pop = $('#glPop'); let hideT;
    const show = (a) => {
      const g = glossByKey.get(a.dataset.g); if (!g) return;
      clearTimeout(hideT);
      pop.innerHTML = `<b>${esc(g.term)}</b>${esc(g.def)}<small>Click for the glossary entry</small>`;
      pop.hidden = false;
      const r = a.getBoundingClientRect();
      const pw = Math.min(320, window.innerWidth - 24);
      let left = Math.min(Math.max(12, r.left), window.innerWidth - pw - 12);
      let top = r.bottom + 8;
      pop.style.left = left + 'px'; pop.style.top = top + 'px';
      const ph = pop.offsetHeight;
      if (top + ph > window.innerHeight - 10) pop.style.top = (r.top - ph - 8) + 'px';
    };
    const hide = () => { hideT = setTimeout(() => { pop.hidden = true; }, 120); };
    document.addEventListener('mouseover', (e) => { const a = e.target.closest('a.gl'); if (a) show(a); });
    document.addEventListener('mouseout', (e) => { if (e.target.closest('a.gl')) hide(); });
    document.addEventListener('focusin', (e) => { const a = e.target.closest('a.gl'); if (a) show(a); });
    document.addEventListener('focusout', (e) => { if (e.target.closest('a.gl')) hide(); });
    window.addEventListener('scroll', () => { pop.hidden = true; }, { passive: true });
  }

  // =====================================================================
  // 6. Sidebar: TOC, bookmarks, search
  // =====================================================================
  function buildTOC() {
    const collapsed = store.get('collapsed', {});
    const frontViews = views.filter((v) => v.classList.contains('front'));
    const backViews = views.filter((v) => v.classList.contains('back'));
    const simpleRow = (v) => `<li class="toc-item" data-view="${v.id}"><div class="toc-row"><a href="#${v.id}"><span class="toc-num">·</span><span>${esc(v.dataset.title)}</span></a></div></li>`;
    let html = `<div class="toc-group${collapsed.front ? ' collapsed' : ''}" data-g="front"><button class="toc-group-head">${icon('chev').replace('class="i"', 'class="i" style="transform:rotate(90deg)"')}Front matter</button><ul class="toc-list">${frontViews.map(simpleRow).join('')}</ul></div>`;
    BOOK.parts.forEach((p) => {
      html += `<div class="toc-group${collapsed[p.id] ? ' collapsed' : ''}" data-g="${p.id}"><button class="toc-group-head">${icon('chev')}<span class="part-num">Part ${p.num}</span> ${esc(p.title)}</button><ul class="toc-list">`;
      p.chapters.forEach((c) => {
        const v = document.getElementById('ch' + c.n);
        if (v) {
          let sub = '';
          Array.from(v.children).forEach((k) => {
            if (k.classList.contains('ch-part')) sub += `<li class="sub-part">${esc(k.textContent.trim())}</li>`;
            else if (k.tagName === 'H2' && k.id) sub += `<li><a href="#${k.id}" data-sec="${k.id}">${secHTML(k)}</a></li>`;
          });
          html += `<li class="toc-item" data-view="ch${c.n}"><div class="toc-row"><a href="#ch${c.n}" title="${esc(c.title)}"><span class="toc-status" data-ch="${c.n}"></span><span class="toc-num">${c.n}</span><span>${esc(c.title)}</span></a>` +
            `<button class="toc-caret" aria-label="Show sections">${icon('chev')}</button></div><ul class="toc-sub">${sub}</ul></li>`;
        } else {
          const planned = c.planned ? `<ul class="toc-sub">${c.planned.map((t) => `<li><span class="toc-label">${esc(t)}</span></li>`).join('')}</ul>` : '';
          html += `<li class="toc-item"><div class="toc-row pending"><span class="toc-label" title="Not written yet"><span class="toc-status"></span><span class="toc-num">${c.n}</span><span>${esc(c.title)}</span><span class="soon">Soon</span></span>` +
            (planned ? `<button class="toc-caret" aria-label="Show planned topics">${icon('chev')}</button>` : '') + `</div>${planned}</li>`;
        }
      });
      html += '</ul></div>';
    });
    html += `<div class="toc-group${collapsed.back ? ' collapsed' : ''}" data-g="back"><button class="toc-group-head">${icon('chev')}Back matter</button><ul class="toc-list">${backViews.map(simpleRow).join('')}</ul></div>`;
    const pane = $('#tocPane');
    pane.innerHTML = html;
    $$('.toc-group-head', pane).forEach((b) => b.querySelector('.i').removeAttribute('style'));
    pane.addEventListener('click', (e) => {
      const head = e.target.closest('.toc-group-head');
      if (head) {
        const g = head.parentElement; g.classList.toggle('collapsed');
        const c = store.get('collapsed', {}); c[g.dataset.g] = g.classList.contains('collapsed'); store.set('collapsed', c);
        return;
      }
      const caret = e.target.closest('.toc-caret');
      if (caret) { caret.closest('.toc-item').classList.toggle('open'); return; }
      if (e.target.closest('a') && window.innerWidth <= 1024) closeSidebar();
    });
  }

  // ---------- bookmarks ----------
  const getBM = () => store.get('bookmarks', []);
  function toggleBookmark(id) {
    const s = getBM(); const i = s.indexOf(id);
    if (i >= 0) { s.splice(i, 1); toast('Bookmark removed'); } else { s.unshift(id); toast('Bookmarked'); }
    store.set('bookmarks', s); renderBookmarks();
  }
  function addHeadingBookmarks() {
    $$('.view.chapter > h2[id]').forEach((h) => {
      const b = document.createElement('button');
      b.className = 'bm-btn'; b.type = 'button'; b.title = 'Bookmark this section'; b.setAttribute('aria-label', 'Bookmark this section');
      b.innerHTML = icon('bookmark'); b.dataset.id = h.id;
      h.append(b);
    });
  }
  function renderBookmarks() {
    const s = getBM().filter((id) => document.getElementById(id));
    $('#bmCount').textContent = s.length || '';
    $$('.bm-btn').forEach((b) => b.classList.toggle('on', s.includes(b.dataset.id)));
    const cur = currentSectionId();
    $('#bookmarkBtn').setAttribute('aria-pressed', String(!!cur && s.includes(cur)));
    const pane = $('#bookmarkPane');
    if (!s.length) { pane.innerHTML = `<p class="sb-empty">No bookmarks yet.<br>Hover a section heading and click ${icon('bookmark')} — or use the bookmark button in the top bar.</p>`; return; }
    pane.innerHTML = s.map((id) => {
      const el = document.getElementById(id); const v = el.closest('.view');
      const title = el.tagName === 'H2' ? secParts(el) : { num: '', title: v.dataset.title };
      return `<a class="bm-item" href="#${id}"><small>${esc(viewTitle(v))}</small><b>${esc((title.num ? title.num + ' ' : '') + title.title)}</b><button class="bm-del" data-del="${id}" aria-label="Remove bookmark">${icon('x')}</button></a>`;
    }).join('');
  }

  // ---------- search ----------
  let searchResults = [], kbIndex = -1, pendingHighlight = null;
  function runSearch(q) {
    const pane = $('#searchPane');
    const terms = q.toLowerCase().split(/\s+/).filter((t) => t.length > 1);
    if (!terms.length) { showPane(activeTab); return; }
    const scored = [];
    for (const b of BLOCKS) {
      if (!terms.every((t) => b.lower.includes(t))) continue;
      const tl = (b.num + ' ' + b.title).toLowerCase();
      let score = 0;
      terms.forEach((t) => {
        if (tl.includes(t)) score += 20;
        let idx = -1, c = 0; while ((idx = b.lower.indexOf(t, idx + 1)) !== -1 && c < 20) c++;
        score += c;
      });
      if (b.view.classList.contains('chapter')) score += 2;
      scored.push({ b, score });
    }
    scored.sort((a, b) => b.score - a.score);
    searchResults = scored.slice(0, 40);
    kbIndex = -1;
    const hl = (s) => { let out = esc(s); terms.forEach((t) => { out = out.replace(new RegExp(`(${rxEsc(esc(t))})`, 'ig'), '<mark>$1</mark>'); }); return out; };
    pane.innerHTML = `<div class="sr-meta">${scored.length} result${scored.length === 1 ? '' : 's'}${scored.length > 40 ? ' — showing top 40' : ''}</div>` +
      (searchResults.length ? searchResults.map(({ b }, i) => {
        const pos = b.lower.indexOf(terms[0]);
        const start = Math.max(0, pos - 60);
        const snip = (start > 0 ? '…' : '') + b.text.slice(start, pos + 110) + '…';
        const { where, title } = blockLabel(b);
        return `<a class="sr-item" href="#${b.id}" data-i="${i}"><small>${esc(where)}</small><b>${hl(title)}</b><p>${hl(snip)}</p></a>`;
      }).join('') : '<p class="sb-empty">No matches. Try fewer or different words.</p>');
    showPane('search');
    pendingHighlight = terms;
  }

  let activeTab = 'toc';
  function showPane(which) {
    $('#tocPane').hidden = which !== 'toc';
    $('#bookmarkPane').hidden = which !== 'bookmarks';
    $('#searchPane').hidden = which !== 'search';
    if (which !== 'search') {
      activeTab = which;
      $$('.sb-tab').forEach((t) => { const on = t.dataset.tab === which; t.classList.toggle('active', on); t.setAttribute('aria-selected', String(on)); });
    }
  }

  function clearHits() {
    $$('mark.hit').forEach((m) => { const p = m.parentNode; m.replaceWith(document.createTextNode(m.textContent)); p.normalize(); });
  }
  function highlightIn(id, terms) {
    clearHits();
    const el = document.getElementById(id); if (!el || !terms || !terms.length) return;
    const scope = el.tagName === 'H2' ? [el, ...blockSiblings(el)] : [el];
    const re = new RegExp(`(${terms.map(rxEsc).join('|')})`, 'ig');
    let first = null;
    scope.forEach((root) => {
      const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, { acceptNode: (n) => (n.parentElement.closest('style, script, svg, math') ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT) });
      const nodes = []; while (w.nextNode()) nodes.push(w.currentNode);
      nodes.forEach((node) => {
        if (!re.test(node.nodeValue)) return; re.lastIndex = 0;
        const frag = document.createDocumentFragment();
        node.nodeValue.split(re).forEach((part, i) => {
          if (i % 2) { const m = document.createElement('mark'); m.className = 'hit'; m.textContent = part; frag.append(m); if (!first) first = m; }
          else if (part) frag.append(document.createTextNode(part));
        });
        node.replaceWith(frag);
      });
    });
    if (first) {
      const d = first.closest('details'); if (d) d.open = true;
      setTimeout(() => first.scrollIntoView({ block: 'center' }), 30);
    }
  }

  // =====================================================================
  // 7. Routing, scroll spy, progress
  // =====================================================================
  let activeView = null, headingCache = [];
  function showView(v) {
    if (activeView === v) return;
    if (activeView) activeView.classList.remove('active');
    activeView = v; v.classList.add('active');
    document.title = `${viewTitle(v)} — ${BOOK.title}`;
    headingCache = $$(':scope > h2[id]', v);
    buildRail(v);
    $$('.toc-item.current').forEach((x) => x.classList.remove('current'));
    $$('.toc-row.active').forEach((x) => x.classList.remove('active'));
    const item = $(`.toc-item[data-view="${v.id}"]`);
    if (item) {
      item.querySelector('.toc-row').classList.add('active');
      // Only expand sections in the sidebar when the right rail is hidden (narrow screens).
      item.classList.toggle('open', window.innerWidth <= 1240);
      const grp = item.closest('.toc-group'); if (grp) grp.classList.remove('collapsed');
      const r = item.getBoundingClientRect(), sb = $('#sbBody').getBoundingClientRect();
      if (r.top < sb.top || r.bottom > sb.bottom) item.scrollIntoView({ block: 'nearest' });
    }
  }

  function route() {
    const id = decodeURIComponent(location.hash.slice(1)) || 'cover';
    let target = document.getElementById(id);
    if (!target || !target.closest('.view')) target = $('#cover');
    const view = target.classList.contains('view') ? target : target.closest('.view');
    if (view !== activeView) clearHits();
    showView(view);
    if (target === view) window.scrollTo(0, 0);
    else {
      const d = target.closest('details'); if (d && !target.matches('details')) d.open = true;
      if (target.matches('details.qa')) target.open = true;
      target.scrollIntoView({ block: 'start' });
      target.classList.remove('flash'); void target.offsetWidth; target.classList.add('flash');
    }
    if (pendingHighlight && $('#searchInput').value.trim()) highlightIn(id, pendingHighlight);
    onScroll();
  }

  function buildRail(v) {
    const rail = $('#rail');
    if (!headingCache.length) { rail.innerHTML = ''; return; }
    rail.innerHTML = '<h4>On this page</h4>' + headingCache.map((h) => `<a href="#${h.id}" data-sec="${h.id}">${secHTML(h)}</a>`).join('');
  }

  function currentSectionId() {
    let cur = null;
    const y = 90;
    for (const h of headingCache) { if (h.getBoundingClientRect().top < y) cur = h; else break; }
    return cur ? cur.id : null;
  }

  let ticking = false, lastSaved = 0;
  function onScroll() {
    if (ticking) return; ticking = true;
    requestAnimationFrame(() => {
      ticking = false;
      const doc = document.documentElement;
      const max = doc.scrollHeight - window.innerHeight;
      $('#readProgress').style.width = (max > 0 ? Math.min(100, (window.scrollY / max) * 100) : 0) + '%';
      $('#toTop').classList.toggle('show', window.scrollY > 600);
      const secId = currentSectionId();
      $$('#rail a').forEach((a) => a.classList.toggle('active', a.dataset.sec === secId));
      $$('.toc-sub a.active').forEach((a) => a.classList.remove('active'));
      if (secId) { const a = $(`.toc-sub a[data-sec="${secId}"]`); if (a) a.classList.add('active'); }
      const v = activeView; if (!v) return;
      let crumb = `<b>${esc(v.dataset.chapter ? 'Chapter ' + v.dataset.chapter : v.dataset.title)}</b>`;
      if (v.dataset.chapter) crumb += `<span class="sep">/</span>${esc(v.dataset.title)}`;
      if (secId) { const { num, title } = secParts(document.getElementById(secId)); crumb += `<span class="sep">›</span>${esc((num ? num + ' ' : '') + title)}`; }
      $('#crumb').innerHTML = crumb;
      const bms = getBM();
      $('#bookmarkBtn').setAttribute('aria-pressed', String(!!secId && bms.includes(secId)));
      const now = Date.now();
      if (now - lastSaved > 600 && v.id !== 'cover') {
        lastSaved = now;
        const id = secId || v.id;
        const label = secId ? (() => { const p = secParts(document.getElementById(secId)); return `${v.dataset.chapter ? 'Ch ' + v.dataset.chapter + ' · ' : ''}${p.num} ${p.title}`; })() : viewTitle(v);
        store.set('last', { id, label });
      }
    });
  }

  // =====================================================================
  // 8. Settings, theme, sidebar, keyboard
  // =====================================================================
  const FS = [15, 16, 17, 18, 19, 20, 21, 22];
  function applySettings() {
    const d = document.documentElement;
    const fs = store.get('fontsize', 17);
    d.style.setProperty('--fs', fs + 'px');
    $('#fsOut').textContent = fs;
    const font = store.get('font', 'serif'); d.setAttribute('data-font', font);
    const width = store.get('width', 'normal'); d.setAttribute('data-width', width);
    const theme = d.getAttribute('data-theme');
    $$('[data-font]').forEach((b) => b.tagName === 'BUTTON' && b.classList.toggle('on', b.dataset.font === font));
    $$('[data-width]').forEach((b) => b.tagName === 'BUTTON' && b.classList.toggle('on', b.dataset.width === width));
    $$('[data-theme-set]').forEach((b) => b.classList.toggle('on', b.dataset.themeSet === theme));
  }
  function setTheme(t) { document.documentElement.setAttribute('data-theme', t); store.set('theme', t); applySettings(); }
  const isMobile = () => window.innerWidth <= 1024;
  function openSidebar() { document.documentElement.classList.add('sb-open'); }
  function closeSidebar() { document.documentElement.classList.remove('sb-open'); }
  function toggleSidebar() {
    const d = document.documentElement;
    if (isMobile()) d.classList.toggle('sb-open');
    else { d.classList.toggle('sb-closed'); store.set('sidebar', d.classList.contains('sb-closed') ? 'closed' : 'open'); }
  }
  function focusSearch() {
    if (isMobile()) openSidebar();
    else if (document.documentElement.classList.contains('sb-closed')) toggleSidebar();
    const s = $('#searchInput'); s.focus(); s.select();
  }

  function bindEvents() {
    window.addEventListener('hashchange', route);
    window.addEventListener('scroll', onScroll, { passive: true });
    document.addEventListener('click', async (e) => {
      const copy = e.target.closest('.cb-copy');
      if (copy) {
        const ok = await copyText(copy.dataset.raw || '');
        copy.classList.toggle('ok', ok); copy.querySelector('span').textContent = ok ? 'Copied' : 'Press Ctrl+C';
        setTimeout(() => { copy.classList.remove('ok'); copy.querySelector('span').textContent = 'Copy'; }, 1600);
        return;
      }
      const bm = e.target.closest('.bm-btn');
      if (bm) { e.preventDefault(); toggleBookmark(bm.dataset.id); return; }
      const del = e.target.closest('[data-del]');
      if (del) { e.preventDefault(); e.stopPropagation(); toggleBookmark(del.dataset.del); return; }
      const a = e.target.closest('a[href^="#"]');
      if (a && a.getAttribute('href') === location.hash) { e.preventDefault(); route(); }
      if (a && a.closest('#bookmarkPane, #searchPane') && isMobile()) closeSidebar();
      const pop = $('#settingsPop');
      if (!e.target.closest('.pop-wrap') && !pop.hidden) { pop.hidden = true; $('#settingsBtn').setAttribute('aria-expanded', 'false'); }
    });
    $('#menuBtn').addEventListener('click', toggleSidebar);
    $('#scrim').addEventListener('click', closeSidebar);
    $('#themeBtn').addEventListener('click', () => setTheme(document.documentElement.getAttribute('data-theme') === 'dark' ? 'light' : 'dark'));
    $('#printBtn').addEventListener('click', () => window.print());
    $('#searchBtn').addEventListener('click', focusSearch);
    $('#toTop').addEventListener('click', () => window.scrollTo({ top: 0, behavior: 'smooth' }));
    $('#bookmarkBtn').addEventListener('click', () => {
      const id = currentSectionId() || (activeView && activeView.id);
      if (id && id !== 'cover') toggleBookmark(id);
    });
    $('#settingsBtn').addEventListener('click', () => {
      const pop = $('#settingsPop'); pop.hidden = !pop.hidden;
      $('#settingsBtn').setAttribute('aria-expanded', String(!pop.hidden));
    });
    $('#settingsPop').addEventListener('click', (e) => {
      const b = e.target.closest('button'); if (!b) return;
      if (b.dataset.act === 'font-inc' || b.dataset.act === 'font-dec') {
        const cur = store.get('fontsize', 17); let i = FS.indexOf(cur); if (i < 0) i = 2;
        i = Math.max(0, Math.min(FS.length - 1, i + (b.dataset.act === 'font-inc' ? 1 : -1)));
        store.set('fontsize', FS[i]);
      } else if (b.dataset.font) store.set('font', b.dataset.font);
      else if (b.dataset.width) store.set('width', b.dataset.width);
      else if (b.dataset.themeSet) { setTheme(b.dataset.themeSet); return; }
      else if (b.dataset.act === 'reset-progress') {
        if (confirm('Reset completed chapters, practice ticks, bookmarks and last position?')) {
          ['done', 'practice', 'bookmarks', 'last'].forEach(store.del);
          $$('ol.practice input').forEach((i) => { i.checked = false; i.closest('li').classList.remove('done'); });
          refreshProgressUI(); renderBookmarks(); toast('Reading progress reset');
        }
        return;
      }
      applySettings();
    });
    $$('.sb-tab').forEach((t) => t.addEventListener('click', () => { $('#searchInput').value = ''; showPane(t.dataset.tab); }));
    const si = $('#searchInput');
    si.addEventListener('input', debounce(() => runSearch(si.value.trim()), 120));
    si.addEventListener('keydown', (e) => {
      const items = $$('#searchPane .sr-item');
      if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
        e.preventDefault(); if (!items.length) return;
        kbIndex = (kbIndex + (e.key === 'ArrowDown' ? 1 : -1) + items.length) % items.length;
        items.forEach((x, i) => x.classList.toggle('kb', i === kbIndex));
        items[kbIndex].scrollIntoView({ block: 'nearest' });
      } else if (e.key === 'Enter') {
        const it = items[kbIndex >= 0 ? kbIndex : 0]; if (it) { location.hash = it.getAttribute('href'); if (it.getAttribute('href') === location.hash) route(); if (isMobile()) closeSidebar(); }
      } else if (e.key === 'Escape') { si.value = ''; showPane(activeTab); clearHits(); pendingHighlight = null; si.blur(); }
    });
    document.addEventListener('keydown', (e) => {
      const typing = /^(INPUT|TEXTAREA|SELECT)$/.test(document.activeElement.tagName);
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') { e.preventDefault(); focusSearch(); return; }
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'b') { e.preventDefault(); toggleSidebar(); return; }
      if (typing) return;
      if (e.key === '/') { e.preventDefault(); focusSearch(); }
      else if (e.key === 'D' && e.shiftKey) setTheme(document.documentElement.getAttribute('data-theme') === 'dark' ? 'light' : 'dark');
      else if (e.key === 'ArrowRight' && e.altKey) { const n = activeView && activeView.querySelector('.pn .next'); if (n) location.hash = n.getAttribute('href'); }
      else if (e.key === 'ArrowLeft' && e.altKey) { const p = activeView && activeView.querySelector('.pn .prev'); if (p) location.hash = p.getAttribute('href'); }
      else if (e.key === 'Escape') { closeSidebar(); $('#settingsPop').hidden = true; }
    });
    // Print: expand every answer, restore afterwards
    let reopened = [];
    window.addEventListener('beforeprint', () => { reopened = $$('details:not([open])'); reopened.forEach((d) => { d.open = true; }); });
    window.addEventListener('afterprint', () => { reopened.forEach((d) => { d.open = false; }); reopened = []; });
    window.addEventListener('resize', debounce(() => { if (!isMobile()) closeSidebar(); }, 150));
  }

  // =====================================================================
  // init
  // =====================================================================
  function init() {
    enhanceCode();
    enhanceCallouts();
    enhanceQA();
    numberFigures();
    enhanceChapters();
    renderCover();
    // Show the full text as a tooltip wherever it is cut off with "…"
    document.addEventListener('mouseover', (e) => {
      let el = e.target.closest && e.target.closest('a, b, span, button, li, p, div, summary');
      for (let n = 0; el && n < 4; n++, el = el.parentElement) {
        if (el.scrollWidth > el.clientWidth + 1 && getComputedStyle(el).textOverflow === 'ellipsis') {
          if (!el.title) el.title = el.textContent.trim().replace(/\s+/g, ' ');
          return;
        }
      }
    }, { passive: true });
    renderContents();
    renderRoadmap();
    renderRevision();
    renderQuestions();
    buildBlocks();
    renderGlossary();
    renderTech();
    autolinkGlossary();
    enhancePractice();
    buildFooters();
    buildBlocks(); // rebuild so generated back matter is searchable
    addHeadingBookmarks();
    buildTOC();
    initGlossaryPopover();
    bindEvents();
    applySettings();
    refreshProgressUI();
    renderBookmarks();
    route();
  }
  init();
})();

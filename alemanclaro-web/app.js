const DECK = [
  {
    level: 'A1',
    article: 'der',
    word: 'Tisch',
    plural: 'die Tische',
    meaning: 'la mesa',
    exDe: 'Der Tisch ist aus Holz.',
    exEs: 'La mesa es de madera.'
  },
  {
    level: 'A1',
    article: 'die',
    word: 'Rechnung',
    plural: 'die Rechnungen',
    meaning: 'la cuenta / factura',
    exDe: 'Die Rechnung, bitte.',
    exEs: 'La cuenta, por favor.'
  },
  {
    level: 'A1',
    article: 'das',
    word: 'Zimmer',
    plural: 'die Zimmer',
    meaning: 'la habitación',
    exDe: 'Das Zimmer ist sehr hell.',
    exEs: 'La habitación es muy luminosa.'
  },
  {
    level: 'A2',
    article: 'der',
    word: 'Termin',
    plural: 'die Termine',
    meaning: 'la cita',
    exDe: 'Ich habe morgen einen Termin.',
    exEs: 'Mañana tengo una cita.'
  },
  {
    level: 'A2',
    article: 'die',
    word: 'Erfahrung',
    plural: 'die Erfahrungen',
    meaning: 'la experiencia',
    exDe: 'Sie hat viel Erfahrung im Beruf.',
    exEs: 'Ella tiene mucha experiencia en el trabajo.'
  },
  {
    level: 'B1',
    article: 'das',
    word: 'Ergebnis',
    plural: 'die Ergebnisse',
    meaning: 'el resultado',
    exDe: 'Das Ergebnis war eindeutig.',
    exEs: 'El resultado fue claro.'
  }
];

const STORAGE_KEY = 'alemanclaro_session_v1';
const THEME_KEY = 'alemanclaro_theme_v1';
const STUDY_STATE_KEY = 'alemanclaro_study_v1';
const VOICE_KEY = 'alemanclaro_voice_v1';
const DATA_VERSION = '20261228d';

const DICT_BUCKETS = [
  { id: 'a', label: 'A' }, { id: 'ae', label: 'Ä' }, { id: 'b', label: 'B' },
  { id: 'c', label: 'C' }, { id: 'd', label: 'D' }, { id: 'e', label: 'E' },
  { id: 'f', label: 'F' }, { id: 'g', label: 'G' }, { id: 'h', label: 'H' },
  { id: 'i', label: 'I' }, { id: 'j', label: 'J' }, { id: 'k', label: 'K' },
  { id: 'l', label: 'L' }, { id: 'm', label: 'M' }, { id: 'n', label: 'N' },
  { id: 'o', label: 'O' }, { id: 'oe', label: 'Ö' }, { id: 'p', label: 'P' },
  { id: 'q', label: 'Q' }, { id: 'r', label: 'R' }, { id: 's', label: 'S' },
  { id: 't', label: 'T' }, { id: 'u', label: 'U' }, { id: 'ue', label: 'Ü' },
  { id: 'v', label: 'V' }, { id: 'w', label: 'W' }, { id: 'x', label: 'X' },
  { id: 'y', label: 'Y' }, { id: 'z', label: 'Z' }
];
const ALLOWED_BUCKETS = new Set(DICT_BUCKETS.map((b) => b.id));
const VALID_ARTICLES = new Set(['der', 'die', 'das']);
const VALID_STATES = new Set(['saved', 'mastered']);
const PAGE_SIZE = 24;

const PRONOUNS = ['ich', 'du', 'er / sie / es', 'wir', 'ihr', 'sie / Sie'];
const AUX_HABEN = ['habe', 'hast', 'hat', 'haben', 'habt', 'haben'];
const AUX_SEIN = ['bin', 'bist', 'ist', 'sind', 'seid', 'sind'];

const NOUN_DECL_MAP = {
  der: { nom: 'der', akk: 'den', dat: 'dem', gen: 'des (+s/es)' },
  die: { nom: 'die', akk: 'die', dat: 'der', gen: 'der' },
  das: { nom: 'das', akk: 'das', dat: 'dem', gen: 'des (+s/es)' }
};

let heroIndex = 0;
let activeLevel = 'all';
let score = { correct: 0, total: 0 };

// Estado de aprendizaje en localStorage: clave "word|pos" -> "saved" | "mastered"
let studyMap = new Map();

// Caché de datos del diccionario
const shardCache = new Map();
let essentialsCache = null;
let searchIndexCache = null;
let lastFetchTimestamp = 0;

// Filtros combinables del diccionario
const filters = {
  bucket: 'a',
  query: '',
  level: 'all',
  pos: 'all',
  topic: 'all',
  register: 'all',
  state: 'all',
  hideMeanings: false
};
let visibleLimit = PAGE_SIZE;

let refreshPrefixesUI = null;

function tr(key, vars) {
  if (typeof window !== 'undefined' && window.ALEMAN_I18N) {
    return window.ALEMAN_I18N.t(key, vars);
  }
  return key;
}

function el(tag, className, text) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (typeof text === 'string') node.textContent = text;
  return node;
}

function normalizeText(raw) {
  return String(raw || '')
    .trim()
    .toLowerCase()
    .replace(/ä/g, 'a')
    .replace(/ö/g, 'o')
    .replace(/ü/g, 'u')
    .replace(/ß/g, 'ss')
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '');
}

function sanitizeQuery(raw) {
  return normalizeText(raw).slice(0, 40);
}

function entryKey(word, pos) {
  return `${String(word || '').toLowerCase()}|${String(pos || 'WORD')}`;
}

function getBucketForWord(word) {
  const first = String(word || '').trim().charAt(0).toLowerCase();
  if (first === 'ä') return 'ae';
  if (first === 'ö') return 'oe';
  if (first === 'ü') return 'ue';
  if (first >= 'a' && first <= 'z') return first;
  return 'a';
}

let selectedVoiceURI = '';

function scoreGermanVoice(voice) {
  const lang = String(voice.lang || '').toLowerCase();
  if (!/^de([-_]|$)/.test(lang)) return -1;
  const name = String(voice.name || '');
  let scorePts = 0;

  if (lang === 'de-de' || lang === 'de_de') scorePts += 30;
  else if (lang.startsWith('de')) scorePts += 10;

  if (/(natural|neural|online)/i.test(name)) scorePts += 140;
  if (/katja/i.test(name)) scorePts += 25;
  if (/conrad|amala|killian|florian|seraphina/i.test(name)) scorePts += 20;
  if (/google\s*deutsch/i.test(name)) scorePts += 110;
  if (/(enhanced|premium|siri)/i.test(name)) scorePts += 95;
  if (/(anna|markus|petra|helena|vicki)/i.test(name)) scorePts += 55;
  if (/(hedda|stefan)/i.test(name) && !/natural/i.test(name)) scorePts += 15;
  if (!voice.localService && !/google/i.test(name)) scorePts += 10;

  return scorePts;
}

function getRankedGermanVoices() {
  if (typeof window === 'undefined' || !('speechSynthesis' in window)) return [];
  const all = window.speechSynthesis.getVoices() || [];
  return all
    .map((v) => ({ voice: v, pts: scoreGermanVoice(v) }))
    .filter((item) => item.pts >= 0)
    .sort((a, b) => b.pts - a.pts)
    .map((item) => item.voice);
}

function pickBestGermanVoice() {
  const ranked = getRankedGermanVoices();
  if (ranked.length === 0) return null;
  if (selectedVoiceURI) {
    const manual = ranked.find((v) => v.voiceURI === selectedVoiceURI);
    if (manual) return manual;
  }
  return ranked[0];
}

function populateVoiceSelector() {
  const sel = document.getElementById('voiceSelect');
  if (!sel) return;
  const ranked = getRankedGermanVoices();
  sel.replaceChildren();

  if (ranked.length === 0) {
    const opt = el('option', '', tr('dict.voiceBrowserStd'));
    opt.value = '';
    sel.appendChild(opt);
    return;
  }

  const formatVoiceLabel = (name) => name
    .replace(/\s*-\s*German.*$/i, '')
    .replace(/^Microsoft\s+/i, '');

  const best = ranked[0];
  const autoOpt = el('option', '', `Auto: ${formatVoiceLabel(best.name)}`);
  autoOpt.value = '';
  sel.appendChild(autoOpt);

  ranked.forEach((v) => {
    const opt = el('option', '', `${formatVoiceLabel(v.name)} (${v.lang})`);
    opt.value = v.voiceURI;
    sel.appendChild(opt);
  });

  if (selectedVoiceURI && ranked.some((v) => v.voiceURI === selectedVoiceURI)) {
    sel.value = selectedVoiceURI;
  } else {
    sel.value = '';
  }
}

function prepareGermanSpeech(rawText) {
  let clean = String(rawText || '').replace(/[*^~]/g, '');
  clean = clean
    .replace(/\bz\.\s*B\./gi, 'zum Beispiel')
    .replace(/\bd\.\s*h\./gi, 'das heißt')
    .replace(/\bu\.\s*a\./gi, 'unter anderem')
    .replace(/\betw\./gi, 'etwas')
    .replace(/\bjmd\./gi, 'jemand')
    .replace(/\s*\/\s*/g, ', ')
    .replace(/\s+/g, ' ')
    .trim();
  return clean;
}

function speakGerman(text) {
  const clean = prepareGermanSpeech(text);
  if (!clean || typeof window === 'undefined' || !('speechSynthesis' in window)) return;
  try {
    window.speechSynthesis.cancel();
    const utter = new SpeechSynthesisUtterance(clean);
    const chosenVoice = pickBestGermanVoice();
    if (chosenVoice) {
      utter.voice = chosenVoice;
      utter.lang = chosenVoice.lang || 'de-DE';
    } else {
      utter.lang = 'de-DE';
    }
    const wordCount = clean.split(/\s+/).length;
    utter.rate = wordCount <= 2 ? 0.86 : 0.94;
    utter.pitch = 1.0;
    window.speechSynthesis.speak(utter);
  } catch (_) {
    // Ignorar si el navegador bloquea síntesis de voz
  }
}

// Renderiza *verbo principal*, ^acusativo/prefijo azul^ y ~dativo rojo~ sin innerHTML
function appendMarkedText(container, text) {
  const str = String(text || '');
  const regex = /(\*[^*]+\*|\^[^^]+\^|~[^~]+~)/g;
  let lastIndex = 0;
  let match;
  while ((match = regex.exec(str)) !== null) {
    if (match.index > lastIndex) {
      container.appendChild(document.createTextNode(str.slice(lastIndex, match.index)));
    }
    const token = match[0];
    const inner = token.slice(1, -1);
    if (token.startsWith('*')) {
      container.appendChild(el('strong', 'hl-verb', inner));
    } else if (token.startsWith('^')) {
      container.appendChild(el('span', 'hl-blue', inner));
    } else {
      container.appendChild(el('span', 'hl-red', inner));
    }
    lastIndex = regex.lastIndex;
  }
  if (lastIndex < str.length) {
    container.appendChild(document.createTextNode(str.slice(lastIndex)));
  }
}

function getCaseVariant(caseLabel) {
  const txt = String(caseLabel || '');
  if (/^Akkusativ/i.test(txt)) return 'akk';
  if (/Dativ/i.test(txt) && !/Akkusativ/i.test(txt)) return 'dat';
  if (/Akkusativ/i.test(txt)) return 'akk';
  return 'other';
}

function renderCaseBadges(container, caseLabel, classNamePrefix) {
  const txt = String(caseLabel || 'Variable');
  const hasAkk = /Akkusativ/i.test(txt);
  const hasDat = /Dativ/i.test(txt);
  if (hasAkk && hasDat) {
    container.appendChild(el('span', `${classNamePrefix} case-akk`, 'Akkusativ (azul)'));
    container.appendChild(el('span', `${classNamePrefix} case-dat`, 'Dativ (rojo)'));
    return;
  }
  const variant = getCaseVariant(txt);
  container.appendChild(el('span', `${classNamePrefix} case-${variant}`, txt));
}

function getLevelClass(lvl) {
  const code = String(lvl || '').trim().toLowerCase();
  if (code === 'a1' || code === 'a2' || code === 'b1' || code === 'b2' || code === 'c1') {
    return `level-badge lvl-${code}`;
  }
  return 'level-badge';
}

function setFeedbackNode(container, prefixText, article, word, suffixText) {
  container.replaceChildren();
  if (prefixText) container.appendChild(document.createTextNode(prefixText));
  const strong = el('strong', `art-text-${article}`, `${article} ${word}`);
  container.appendChild(strong);
  if (suffixText) container.appendChild(document.createTextNode(suffixText));
}

function loadSavedScore() {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (!raw || raw.length > 128) return;
    const parsed = JSON.parse(raw);
    if (
      parsed &&
      typeof parsed === 'object' &&
      Number.isInteger(parsed.correct) &&
      Number.isInteger(parsed.total) &&
      parsed.correct >= 0 &&
      parsed.total >= parsed.correct &&
      parsed.total <= 100000
    ) {
      score = { correct: parsed.correct, total: parsed.total };
    }
  } catch (_) {}
}

function saveScore() {
  try {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(score));
  } catch (_) {}
}

function loadStudyMap() {
  try {
    const raw = localStorage.getItem(STUDY_STATE_KEY);
    if (!raw || raw.length > 32768) return;
    const parsed = JSON.parse(raw);
    if (!parsed || typeof parsed !== 'object' || Array.isArray(parsed)) return;
    const next = new Map();
    Object.entries(parsed).slice(0, 500).forEach(([k, v]) => {
      if (typeof k === 'string' && k.length <= 80 && VALID_STATES.has(v)) {
        next.set(k, v);
      }
    });
    studyMap = next;
  } catch (_) {}
}

function saveStudyMap() {
  try {
    const obj = {};
    studyMap.forEach((v, k) => {
      obj[k] = v;
    });
    localStorage.setItem(STUDY_STATE_KEY, JSON.stringify(obj));
  } catch (_) {}
}

function getStudyState(word, pos) {
  return studyMap.get(entryKey(word, pos)) || 'new';
}

function setStudyState(word, pos, state) {
  const key = entryKey(word, pos);
  if (state === 'new') {
    studyMap.delete(key);
  } else if (VALID_STATES.has(state)) {
    studyMap.set(key, state);
  }
  saveStudyMap();
  updateSavedCountUI();
}

function updateSavedCountUI() {
  const badge = document.getElementById('savedCountBadge');
  if (!badge) return;
  let count = 0;
  studyMap.forEach((v) => {
    if (v === 'saved') count += 1;
  });
  badge.textContent = String(count);
}

function updateScoreUI() {
  document.getElementById('sessionScore').textContent = String(score.correct);
  document.getElementById('sessionTotal').textContent = String(score.total);
}

function renderHeroCard() {
  const item = DECK[heroIndex];
  const card = document.getElementById('heroFlashcard');
  const pill = document.getElementById('heroArticlePill');
  const artWord = document.getElementById('heroArticleWord');
  const pluralEl = document.getElementById('heroPlural');
  const localizedMeaning = tr(`deckItems.${item.word}.meaning`);
  const localizedExEs = tr(`deckItems.${item.word}.exEs`);
  const cardMeaning = typeof localizedMeaning === 'string' && !localizedMeaning.startsWith('deckItems.')
    ? localizedMeaning
    : item.meaning;
  const cardExEs = typeof localizedExEs === 'string' && !localizedExEs.startsWith('deckItems.')
    ? localizedExEs
    : item.exEs;

  card.classList.remove('is-flipped');
  card.setAttribute('aria-pressed', 'false');

  document.getElementById('heroCardLevel').textContent = `${item.level} · ${tr('hero.nounTag')}`;
  document.getElementById('heroCardCounter').textContent = `${heroIndex + 1} / ${DECK.length}`;
  document.getElementById('heroWordFront').textContent = item.word;
  document.getElementById('heroMeaningFront').textContent = cardMeaning;

  pill.textContent = item.article;
  pill.className = `article-pill ${item.article}`;

  artWord.textContent = item.article;
  artWord.className = `art-text-${item.article}`;

  document.getElementById('heroWordBack').textContent = item.word;
  pluralEl.replaceChildren(
    document.createTextNode(tr('dict.pluralPrefix')),
    el('strong', '', item.plural || '—')
  );
  document.getElementById('heroExDe').textContent = item.exDe;
  document.getElementById('heroExEs').textContent = cardExEs;
  document.getElementById('heroFeedback').textContent = '';
}

function flipHeroCard() {
  const card = document.getElementById('heroFlashcard');
  const flipped = card.classList.toggle('is-flipped');
  card.setAttribute('aria-pressed', String(flipped));
}

function renderPracticeGrid() {
  const grid = document.getElementById('practiceGrid');
  const items = activeLevel === 'all'
    ? DECK
    : DECK.filter((item) => item.level === activeLevel);

  grid.replaceChildren();

  items.forEach((item) => {
    const card = el('article', 'mini-card');
    const top = el('div');
    const head = el('div', 'mini-card-head');
    const localizedMeaning = tr(`deckItems.${item.word}.meaning`);
    const cardMeaning = typeof localizedMeaning === 'string' && !localizedMeaning.startsWith('deckItems.')
      ? localizedMeaning
      : item.meaning;
    head.appendChild(el('span', 'mini-word', item.word));
    head.appendChild(el('span', getLevelClass(item.level), item.level));
    top.appendChild(head);
    top.appendChild(el('div', 'mini-meaning', cardMeaning));

    const actions = el('div', 'mini-actions');
    actions.setAttribute('role', 'group');
    actions.setAttribute('aria-label', tr('practice.chooseArticleAria', { word: item.word }));

    const resultEl = el('div', 'mini-result');
    resultEl.setAttribute('aria-live', 'polite');

    ['der', 'die', 'das'].forEach((art) => {
      const btn = el('button', `art-btn art-btn-${art}`, art);
      btn.type = 'button';
      btn.addEventListener('click', () => {
        if (card.dataset.answered === 'true') return;
        card.dataset.answered = 'true';

        const isCorrect = art === item.article;
        score.total += 1;
        if (isCorrect) score.correct += 1;
        saveScore();
        updateScoreUI();

        setFeedbackNode(
          resultEl,
          isCorrect ? tr('practice.correctPrefix') : tr('practice.wrongPrefix'),
          item.article,
          item.word,
          ` (${item.plural})`
        );
      });
      actions.appendChild(btn);
    });

    card.appendChild(top);
    card.appendChild(actions);
    card.appendChild(resultEl);
    grid.appendChild(card);
  });
}

function sendNounToHero(entry) {
  const existingIdx = DECK.findIndex((d) => d.word === entry.w && d.article === entry.g);
  if (existingIdx >= 0) {
    heroIndex = existingIdx;
  } else {
    DECK.unshift({
      level: entry.lvl || 'Diccionario',
      article: entry.g,
      word: entry.w,
      plural: entry.pl || '—',
      meaning: entry.es || '',
      exDe: Array.isArray(entry.ex) ? entry.ex[0] : `${entry.g.charAt(0).toUpperCase() + entry.g.slice(1)} ${entry.w}`,
      exEs: Array.isArray(entry.ex) ? entry.ex[1] : (entry.es || '')
    });
    heroIndex = 0;
  }
  renderHeroCard();
  window.scrollTo({ top: 0, behavior: 'smooth' });
}

async function fetchJsonSafe(path) {
  const now = Date.now();
  if (now - lastFetchTimestamp < 80) {
    await new Promise((r) => setTimeout(r, 80));
  }
  lastFetchTimestamp = Date.now();
  const res = await fetch(path, { credentials: 'same-origin' });
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  return res.json();
}

async function ensureShard(bucketId) {
  if (!ALLOWED_BUCKETS.has(bucketId)) return [];
  if (shardCache.has(bucketId)) return shardCache.get(bucketId);
  const data = await fetchJsonSafe(`./data/${bucketId}.json?v=${DATA_VERSION}`);
  if (!Array.isArray(data)) return [];
  shardCache.set(bucketId, data);
  return data;
}

async function ensureEssentials() {
  if (essentialsCache) return essentialsCache;
  const data = await fetchJsonSafe(`./data/essentials.json?v=${DATA_VERSION}`);
  essentialsCache = Array.isArray(data) ? data : [];
  return essentialsCache;
}

async function ensureSearchIndex() {
  if (searchIndexCache) return searchIndexCache;
  const data = await fetchJsonSafe(`./data/search_index.json?v=${DATA_VERSION}`);
  searchIndexCache = Array.isArray(data) ? data : [];
  return searchIndexCache;
}

async function findAndOpenEntry(wordQuery) {
  const qNorm = sanitizeQuery(wordQuery);
  if (!qNorm) return false;

  const essentials = await ensureEssentials();
  let match = essentials.find((e) => normalizeText(e.w) === qNorm);
  if (!match) {
    const bucket = getBucketForWord(wordQuery);
    const shard = await ensureShard(bucket);
    match = shard.find((e) => normalizeText(e.w) === qNorm) || shard.find((e) => normalizeText(e.w).startsWith(qNorm));
  }
  if (!match) {
    const index = await ensureSearchIndex();
    const row = index.find((r) => r[6] === qNorm) || index.find((r) => r[6].startsWith(qNorm));
    if (row) {
      const shard = await ensureShard(row[0]);
      match = shard.find((e) => e.w === row[1] && e.p === row[2]);
    }
  }
  if (match) {
    showEntryModal(match);
    return true;
  }
  return false;
}

function appendPedagogicalExtras(entry, modalBody) {
  // Acepciones numeradas si existen
  if (Array.isArray(entry.senses) && entry.senses.length > 1) {
    const senseBlock = el('div', 'detail-block');
    senseBlock.appendChild(el('div', 'detail-block-title', tr('modal.sensesTitle')));
    const ol = el('ol', 'senses-list');
    entry.senses.forEach((s) => {
      ol.appendChild(el('li', '', s));
    });
    senseBlock.appendChild(ol);
    modalBody.appendChild(senseBlock);
  }

  // Colocaciones y familia léxica clicable
  if ((Array.isArray(entry.col) && entry.col.length > 0) || (Array.isArray(entry.fam) && entry.fam.length > 0)) {
    const lexBlock = el('div', 'detail-block');
    lexBlock.appendChild(el('div', 'detail-block-title', tr('modal.collocationsTitle')));

    if (Array.isArray(entry.col) && entry.col.length > 0) {
      const colRow = el('div', 'chip-row');
      entry.col.forEach((phrase) => {
        colRow.appendChild(el('span', 'collocation-chip', phrase));
      });
      lexBlock.appendChild(colRow);
    }

    if (Array.isArray(entry.fam) && entry.fam.length > 0) {
      const famRow = el('div', 'chip-row');
      famRow.style.marginTop = entry.col ? '0.6rem' : '0';
      entry.fam.forEach((relWord) => {
        const fBtn = el('button', 'family-chip', `→ ${relWord}`);
        fBtn.type = 'button';
        fBtn.addEventListener('click', () => findAndOpenEntry(relWord));
        famRow.appendChild(fBtn);
      });
      lexBlock.appendChild(famRow);
    }

    modalBody.appendChild(lexBlock);
  }

  if (entry.note) {
    const noteBox = el('div', 'usage-callout');
    noteBox.appendChild(el('strong', '', tr('modal.usageNote')));
    noteBox.appendChild(document.createTextNode(entry.note));
    modalBody.appendChild(noteBox);
  }
}

function openVerbModal(entry, modalBadges, modalTitle, modalMeaning, modalBody) {
  const v = entry.v || {};
  const lvl = v.lvl || entry.lvl || 'A1';
  modalBadges.appendChild(el('span', 'pos-badge', tr('dict.posVerb')));
  modalBadges.appendChild(el('span', getLevelClass(lvl), tr('modal.levelPrefix', { lvl })));
  if (entry.topic) modalBadges.appendChild(el('span', 'pos-badge', entry.topic));
  if (entry.reg && entry.reg !== 'Estándar') modalBadges.appendChild(el('span', 'pos-badge', entry.reg));
  if (v.sep) modalBadges.appendChild(el('span', 'morph-chip is-prefix', `${tr('dict.sepTag')}: ${v.sep}-`));
  if (v.insep) modalBadges.appendChild(el('span', 'morph-chip is-prefix', `${tr('dict.insepTag')}: ${v.insep}-`));

  modalTitle.replaceChildren();
  if (v.sep) {
    modalTitle.appendChild(el('span', 'hl-blue', `${v.sep}`));
    modalTitle.appendChild(document.createTextNode(v.base || entry.w.slice(v.sep.length)));
  } else {
    modalTitle.textContent = entry.w;
  }
  const mPrefix = tr('dict.meaningTag');
  modalMeaning.textContent = entry.es ? `${mPrefix}${entry.es}` : '';

  // Bloque 1: Raíz y dinámica (prefijo azul + verbo principal carbón + verbo final dorado)
  const morphBlock = el('div', 'detail-block');
  morphBlock.appendChild(el('div', 'detail-block-title', tr('modal.rootDynTitle')));
  const formula = el('div', 'morph-formula');
  if (v.sep) {
    formula.appendChild(el('span', 'morph-chip is-prefix', `${v.sep}- ${tr('modal.sepPrefixNote')}`));
    formula.appendChild(document.createTextNode('+'));
    formula.appendChild(el('span', 'morph-chip is-root', `${v.base} · ${tr('modal.rootVerbNote')} (${v.baseEs || tr('modal.rootFallback')})`));
    formula.appendChild(document.createTextNode('='));
    formula.appendChild(el('span', 'morph-chip is-result', `${entry.w} ${tr('modal.finalVerbNote')}`));
  } else if (v.insep) {
    formula.appendChild(el('span', 'morph-chip is-prefix', `${v.insep}- ${tr('modal.insepPrefixNote')}`));
    formula.appendChild(document.createTextNode('+'));
    formula.appendChild(el('span', 'morph-chip is-root', `${v.base} · ${tr('modal.rootVerbNote')} (${v.baseEs || tr('modal.rootFallback')})`));
    formula.appendChild(document.createTextNode('='));
    formula.appendChild(el('span', 'morph-chip is-result', `${entry.w} ${tr('modal.finalVerbNote')}`));
  } else {
    formula.appendChild(el('span', 'morph-chip is-root', `${tr('modal.mainVerbPrefix')}${entry.w}`));
    if (v.baseEs) formula.appendChild(el('span', 'morph-chip is-prefix', v.baseEs));
  }
  morphBlock.appendChild(formula);
  modalBody.appendChild(morphBlock);

  // Bloque 2: Caso gramatical que exige
  const caseBlock = el('div', 'detail-block');
  caseBlock.appendChild(el('div', 'detail-block-title', tr('modal.caseTitle')));
  const caseFormula = el('div', 'morph-formula');
  renderCaseBadges(caseFormula, v.case, 'morph-chip is-case');
  caseBlock.appendChild(caseFormula);

  if (Array.isArray(v.caseEx)) {
    const variant = getCaseVariant(v.case);
    const exBox = el('div', `case-example-box is-${variant}`);
    const exDe = el('p', 'case-example-de');
    appendMarkedText(exDe, v.caseEx[0]);
    exBox.appendChild(exDe);
    exBox.appendChild(el('p', 'case-example-es', v.caseEx[1] || ''));
    caseBlock.appendChild(exBox);
  }
  modalBody.appendChild(caseBlock);

  // Bloque 3: Conjugación con selector y ejemplo al costado
  if (Array.isArray(v.prs) && Array.isArray(v.prt) && v.p2) {
    const conjBlock = el('div', 'detail-block');
    const conjHeader = el('div', 'conj-header');
    conjHeader.appendChild(el('div', 'detail-block-title', tr('modal.conjTitle')));

    const tenseSelect = el('select', 'tense-select');
    tenseSelect.setAttribute('aria-label', tr('modal.selectTense'));
    [
      ['prs', tr('modal.tensePrs')],
      ['prt', tr('modal.tensePrt')],
      ['prf', tr('modal.tensePrf')]
    ].forEach(([val, text]) => {
      const opt = el('option', '', text);
      opt.value = val;
      tenseSelect.appendChild(opt);
    });
    conjHeader.appendChild(tenseSelect);
    conjBlock.appendChild(conjHeader);

    const split = el('div', 'conj-split');
    const tableWrap = el('div', 'table-wrap');
    const table = el('table', 'conj-table');
    const thead = el('thead');
    const headRow = el('tr');
    headRow.appendChild(el('th', '', tr('modal.personCol')));
    const formHeader = el('th', '', 'Präsens');
    headRow.appendChild(formHeader);
    thead.appendChild(headRow);
    table.appendChild(thead);

    const tbody = el('tbody');
    table.appendChild(tbody);
    tableWrap.appendChild(table);

    const sideExample = el('div', 'tense-ex-item');

    const renderSelectedTense = (tenseKey) => {
      const auxForms = v.aux === 'sein' ? AUX_SEIN : AUX_HABEN;
      const titles = { prs: 'Präsens', prt: 'Präteritum', prf: 'Perfekt' };
      formHeader.textContent = titles[tenseKey] || 'Form';

      tbody.replaceChildren();
      PRONOUNS.forEach((pronoun, idx) => {
        const trRow = el('tr');
        trRow.appendChild(el('td', '', pronoun));
        let formText = '—';
        if (tenseKey === 'prs') formText = v.prs[idx] || '—';
        else if (tenseKey === 'prt') formText = v.prt[idx] || '—';
        else if (tenseKey === 'prf') {
          formText = v.aux === 'beide'
            ? `${AUX_HABEN[idx]} / ${AUX_SEIN[idx]} ${v.p2}`
            : `${auxForms[idx]} ${v.p2}`;
        }
        trRow.appendChild(el('td', '', formText));
        tbody.appendChild(trRow);
      });

      sideExample.replaceChildren();
      const topBar = el('div', 'dict-card-top');
      topBar.appendChild(el('span', 'tense-ex-label', `${tr('modal.exampleCol')} · ${titles[tenseKey]}`));
      const pair = v.ex && Array.isArray(v.ex[tenseKey]) ? v.ex[tenseKey] : null;
      if (pair && pair[0]) {
        const exAudio = el('button', 'audio-btn', tr('prefixes.hear'));
        exAudio.type = 'button';
        exAudio.addEventListener('click', () => speakGerman(pair[0]));
        topBar.appendChild(exAudio);
      }
      sideExample.appendChild(topBar);
      if (pair) {
        const pDe = el('p', 'tense-ex-de');
        appendMarkedText(pDe, pair[0] || '');
        sideExample.appendChild(pDe);
        sideExample.appendChild(el('p', 'tense-ex-es', pair[1] || ''));
      }
    };

    tenseSelect.addEventListener('change', () => renderSelectedTense(tenseSelect.value));
    renderSelectedTense('prs');
    split.appendChild(tableWrap);
    split.appendChild(sideExample);
    conjBlock.appendChild(split);
    modalBody.appendChild(conjBlock);
  }

  appendPedagogicalExtras(entry, modalBody);
}

function openNounModal(entry, modalBadges, modalTitle, modalMeaning, modalBody, modal) {
  const art = entry.g;
  if (VALID_ARTICLES.has(art)) {
    modalBadges.appendChild(el('span', `tag tag-${art}`, `${art} · ${tr('hero.nounTag')}`));
  } else {
    modalBadges.appendChild(el('span', 'pos-badge', entry.p === 'ADJ' ? tr('dict.posAdj') : tr('modal.vocabBadge')));
  }
  if (entry.lvl) modalBadges.appendChild(el('span', getLevelClass(entry.lvl), tr('modal.levelPrefix', { lvl: entry.lvl })));
  if (entry.topic) modalBadges.appendChild(el('span', 'pos-badge', entry.topic));
  if (entry.reg && entry.reg !== 'Estándar') modalBadges.appendChild(el('span', 'pos-badge', entry.reg));

  modalTitle.replaceChildren();
  if (VALID_ARTICLES.has(art)) {
    modalTitle.appendChild(el('span', `art-text-${art}`, `${art} `));
  }
  modalTitle.appendChild(document.createTextNode(entry.w));
  const mPrefix = tr('dict.meaningTag');
  modalMeaning.textContent = entry.es ? `${mPrefix}${entry.es}` : '';

  if (Array.isArray(entry.ex) && entry.ex.length >= 2) {
    const exBlock = el('div', 'detail-block');
    exBlock.appendChild(el('div', 'detail-block-title', tr('modal.contextExTitle')));
    const exBox = el('div', 'case-example-box is-other');
    exBox.appendChild(el('p', 'case-example-de', entry.ex[0]));
    exBox.appendChild(el('p', 'case-example-es', entry.ex[1]));
    exBlock.appendChild(exBox);
    modalBody.appendChild(exBlock);
  }

  if (VALID_ARTICLES.has(art)) {
    const decl = NOUN_DECL_MAP[art];
    const declBlock = el('div', 'detail-block');
    declBlock.appendChild(el('div', 'detail-block-title', tr('modal.nounDeclTitle')));

    const tableWrap = el('div', 'table-wrap');
    const table = el('table', 'conj-table');
    const thead = el('thead');
    const hr = el('tr');
    [tr('modal.caseCol'), tr('modal.singCol'), tr('modal.plurCol'), tr('modal.shortExCol')].forEach((h) => hr.appendChild(el('th', '', h)));
    thead.appendChild(hr);
    table.appendChild(thead);

    const pluralWord = entry.pl ? entry.pl.replace(/^die\s+/i, '') : `${entry.w} (pl.)`;
    const tbody = el('tbody');
    [
      [tr('modal.nomDesc'), `${decl.nom} ${entry.w}`, `die ${pluralWord}`, `${decl.nom.charAt(0).toUpperCase() + decl.nom.slice(1)} ${entry.w} ist hier.`],
      [tr('modal.akkDesc'), `${decl.akk} ${entry.w}`, `die ${pluralWord}`, `Ich sehe ${decl.akk} ${entry.w}.`],
      [tr('modal.datDesc'), `${decl.dat} ${entry.w}`, `den ${pluralWord}`, `Mit ${decl.dat} ${entry.w}.`],
      [tr('modal.genDesc'), `${decl.gen} ${entry.w}`, `der ${pluralWord}`, `Wegen ${decl.gen.split(' ')[0]} ${entry.w}…`]
    ].forEach(([caso, sing, plur, ej]) => {
      const trRow = el('tr');
      trRow.appendChild(el('td', '', caso));
      trRow.appendChild(el('td', `art-text-${art}`, sing));
      trRow.appendChild(el('td', '', plur));
      trRow.appendChild(el('td', '', ej));
      tbody.appendChild(trRow);
    });
    table.appendChild(tbody);
    tableWrap.appendChild(table);
    declBlock.appendChild(tableWrap);
    modalBody.appendChild(declBlock);

    const practiceBtn = el('button', 'btn btn-primary', tr('modal.practiceNounBtn'));
    practiceBtn.type = 'button';
    practiceBtn.addEventListener('click', () => {
      modal.close();
      sendNounToHero(entry);
    });
    modalBody.appendChild(practiceBtn);
  } else if (entry.ant) {
    const antBlock = el('div', 'detail-block');
    antBlock.appendChild(el('div', 'detail-block-title', tr('modal.antonymTitle')));
    const row = el('div', 'chip-row');
    entry.ant.split('/').forEach((part) => {
      const w = part.trim();
      if (!w) return;
      const btn = el('button', 'family-chip', `↔ ${w}`);
      btn.type = 'button';
      btn.addEventListener('click', () => findAndOpenEntry(w));
      row.appendChild(btn);
    });
    antBlock.appendChild(row);
    modalBody.appendChild(antBlock);
  } else if (Array.isArray(entry.f) && entry.f.length > 0) {
    const formsBlock = el('div', 'detail-block');
    formsBlock.appendChild(el('div', 'detail-block-title', tr('modal.formsTitle')));
    formsBlock.appendChild(el('p', 'detail-note', entry.f.join(', ')));
    modalBody.appendChild(formsBlock);
  }

  appendPedagogicalExtras(entry, modalBody);
}

function showEntryModal(entry) {
  const modal = document.getElementById('wordModal');
  const modalBadges = document.getElementById('modalBadges');
  const modalTitle = document.getElementById('modalWordTitle');
  const modalIpa = document.getElementById('modalWordIpa');
  const modalMeaning = document.getElementById('modalWordMeaning');
  const modalBody = document.getElementById('modalBody');
  const modalAudioBtn = document.getElementById('modalAudioBtn');
  const switcher = document.getElementById('modalStateSwitcher');

  modalBadges.replaceChildren();
  modalBody.replaceChildren();

  if (entry.ipa) {
    modalIpa.textContent = entry.ipa;
    modalIpa.hidden = false;
  } else {
    modalIpa.textContent = '';
    modalIpa.hidden = true;
  }

  if (modalAudioBtn) {
    modalAudioBtn.onclick = () => {
      const spoken = VALID_ARTICLES.has(entry.g) ? `${entry.g} ${entry.w}` : entry.w;
      speakGerman(spoken);
    };
  }

  if (switcher) {
    switcher.replaceChildren();
    const currentState = getStudyState(entry.w, entry.p);
    [
      ['new', tr('modal.stateNew')],
      ['saved', tr('modal.stateSaved')],
      ['mastered', tr('modal.stateMastered')]
    ].forEach(([stateVal, label]) => {
      const btn = el('button', `state-btn${currentState === stateVal ? ' is-active' : ''}`, label);
      btn.type = 'button';
      btn.dataset.state = stateVal;
      btn.addEventListener('click', () => {
        setStudyState(entry.w, entry.p, stateVal);
        switcher.querySelectorAll('.state-btn').forEach((b) => {
          b.classList.toggle('is-active', b.dataset.state === stateVal);
        });
        renderDictionaryResults();
      });
      switcher.appendChild(btn);
    });
  }

  if (entry.p === 'VERB' && entry.v) {
    openVerbModal(entry, modalBadges, modalTitle, modalMeaning, modalBody);
  } else {
    openNounModal(entry, modalBadges, modalTitle, modalMeaning, modalBody, modal);
  }

  if (typeof modal.showModal === 'function') {
    if (!modal.open) modal.showModal();
  } else {
    modal.setAttribute('open', '');
  }
}

function hasActiveCrossFilters() {
  return (
    filters.query.length > 0 ||
    filters.level !== 'all' ||
    filters.pos !== 'all' ||
    filters.topic !== 'all' ||
    filters.register !== 'all' ||
    filters.state !== 'all'
  );
}

function matchesEntryFilters(entry) {
  const lvl = entry.lvl || (entry.v && entry.v.lvl) || '';
  if (filters.level !== 'all' && lvl !== filters.level) return false;
  if (filters.pos !== 'all' && entry.p !== filters.pos) return false;
  if (filters.topic !== 'all' && entry.topic !== filters.topic) return false;
  if (filters.register !== 'all' && (entry.reg || 'Estándar') !== filters.register) return false;

  if (filters.state !== 'all') {
    const st = getStudyState(entry.w, entry.p);
    if (st !== filters.state) return false;
  }

  if (filters.query) {
    const inW = normalizeText(entry.w).includes(filters.query);
    const inEs = normalizeText(entry.es).includes(filters.query);
    const inForms = Array.isArray(entry.f) && entry.f.some((f) => normalizeText(f).includes(filters.query));
    if (!inW && !inEs && !inForms) return false;
  }

  return true;
}

function createDictionaryCard(entry) {
  const isVerb = entry.p === 'VERB';
  const hasVerbMeta = Boolean(isVerb && entry.v);
  const isNoun = VALID_ARTICLES.has(entry.g);
  let cardClass = 'dict-card';
  if (isVerb) cardClass += ' is-verb-card';
  if (isNoun) cardClass += ` is-noun-card art-border-${entry.g}`;

  const card = el('article', cardClass);
  card.tabIndex = 0;
  card.setAttribute('role', 'button');
  card.setAttribute('aria-label', `Ver ficha completa de ${entry.w}`);

  const top = el('div', 'dict-card-top');
  const titleWrap = el('div', 'dict-word');
  if (isNoun) {
    titleWrap.appendChild(el('span', `tag tag-${entry.g}`, entry.g));
    titleWrap.appendChild(document.createTextNode(` ${entry.w}`));
  } else {
    titleWrap.textContent = entry.w;
  }

  const tags = el('div', 'dict-card-tags');
  const posLabel = isVerb ? tr('dict.posVerb') : isNoun ? tr('dict.posNoun') : entry.p === 'ADJ' ? tr('dict.posAdj') : tr('dict.posWord');
  tags.appendChild(el('span', 'dict-pos', posLabel));

  const lvl = (hasVerbMeta && entry.v.lvl) || entry.lvl;
  if (lvl) tags.appendChild(el('span', getLevelClass(lvl), lvl));

  const st = getStudyState(entry.w, entry.p);
  const starBtn = el('button', `star-btn${st === 'saved' ? ' is-saved' : st === 'mastered' ? ' is-mastered' : ''}`, st === 'mastered' ? '✓' : st === 'saved' ? '★' : '☆');
  starBtn.type = 'button';
  starBtn.title = st === 'saved' ? tr('dict.removeReview') : tr('dict.saveReview');
  starBtn.setAttribute('aria-label', starBtn.title);
  starBtn.addEventListener('click', (ev) => {
    ev.stopPropagation();
    const cur = getStudyState(entry.w, entry.p);
    setStudyState(entry.w, entry.p, cur === 'saved' ? 'new' : 'saved');
    renderDictionaryResults();
  });
  tags.appendChild(starBtn);

  top.appendChild(titleWrap);
  top.appendChild(tags);
  card.appendChild(top);

  const mPrefix = tr('dict.meaningTag');
  const meaningText = entry.es ? `${mPrefix}${entry.es}` : tr('dict.noTranslation');
  if (filters.hideMeanings) {
    const revealBtn = el('button', 'recall-hidden', tr('dict.revealMeaning'));
    revealBtn.type = 'button';
    revealBtn.addEventListener('click', (ev) => {
      ev.stopPropagation();
      revealBtn.replaceWith(el('div', 'dict-meaning', meaningText));
    });
    card.appendChild(revealBtn);
  } else {
    card.appendChild(el('div', 'dict-meaning', meaningText));
  }

  if (hasVerbMeta) {
    const v = entry.v;
    const badges = el('div', 'verb-badges');
    renderCaseBadges(badges, v.case, 'verb-badge');
    if (v.sep) badges.appendChild(el('span', 'verb-badge is-prefix', `${tr('dict.sepTag')}: ${v.sep}-`));
    if (v.insep) badges.appendChild(el('span', 'verb-badge is-prefix', `${tr('dict.insepTag')}: ${v.insep}-`));
    card.appendChild(badges);
    if (v.aux) {
      const auxLine = el('div', 'verb-aux-line');
      auxLine.appendChild(document.createTextNode(tr('dict.auxPerfekt')));
      auxLine.appendChild(el('strong', '', v.aux));
      card.appendChild(auxLine);
    }
  } else if (entry.pl) {
    card.appendChild(el('div', 'dict-meta', `${tr('dict.pluralPrefix')}${entry.pl}`));
  }

  const footer = el('div', 'dict-card-footer');
  footer.appendChild(
    el('span', 'dict-open-hint', isVerb ? tr('dict.hintVerb') : isNoun ? tr('dict.hintNoun') : tr('dict.hintOther'))
  );

  const actions = el('div', 'dict-footer-actions');
  const audioBtn = el('button', 'audio-btn', tr('prefixes.hear'));
  audioBtn.type = 'button';
  audioBtn.setAttribute('aria-label', tr('prefixes.hearAria', { word: entry.w }));
  audioBtn.addEventListener('click', (ev) => {
    ev.stopPropagation();
    speakGerman(isNoun ? `${entry.g} ${entry.w}` : entry.w);
  });
  actions.appendChild(audioBtn);

  if (isNoun) {
    const practiceBtn = el('button', 'dict-practice-btn', tr('dict.toCard'));
    practiceBtn.type = 'button';
    practiceBtn.addEventListener('click', (ev) => {
      ev.stopPropagation();
      sendNounToHero(entry);
    });
    actions.appendChild(practiceBtn);
  }

  footer.appendChild(actions);
  card.appendChild(footer);

  const openThis = async () => {
    if (entry._fromIndex) {
      const shard = await ensureShard(entry._bucket);
      const full = shard.find((item) => item.w === entry.w && item.p === entry.p) || entry;
      showEntryModal(full);
    } else {
      showEntryModal(entry);
    }
  };

  card.addEventListener('click', openThis);
  card.addEventListener('keydown', (ev) => {
    if (ev.key === 'Enter' || ev.key === ' ') {
      ev.preventDefault();
      openThis();
    }
  });

  return card;
}

async function renderDictionaryResults() {
  const container = document.getElementById('dictResults');
  const statusEl = document.getElementById('dictStatus');
  const moreBtn = document.getElementById('dictMoreBtn');

  let pool = [];
  let modeLabel = '';

  const needsGlobalSearch = filters.query.length >= 2 && filters.level === 'all' && filters.topic === 'all' && filters.register === 'all' && filters.state === 'all';
  const needsEssentialsPool = filters.level !== 'all' || filters.topic !== 'all' || filters.register !== 'all' || filters.state !== 'all' || filters.query.length === 1;

  try {
    if (needsGlobalSearch) {
      statusEl.textContent = tr('dict.searching');
      const index = await ensureSearchIndex();
      pool = index
        .filter((r) => r[6].includes(filters.query) || r[7].includes(filters.query))
        .filter((r) => filters.pos === 'all' || r[2] === filters.pos)
        .map((r) => ({
          _fromIndex: true,
          _bucket: r[0],
          w: r[1],
          p: r[2],
          g: r[3] || null,
          es: r[4],
          lvl: r[5] || null
        }));
      modeLabel = tr('dict.globalLabel', { q: filters.query });
    } else if (needsEssentialsPool) {
      const essentials = await ensureEssentials();
      pool = essentials.filter(matchesEntryFilters);

      // Si busca por Estado ("saved"/"mastered") incluir también palabras guardadas fuera de esenciales
      if (filters.state === 'saved' || filters.state === 'mastered') {
        const seen = new Set(pool.map((e) => entryKey(e.w, e.p)));
        const index = await ensureSearchIndex();
        index.forEach((r) => {
          const k = entryKey(r[1], r[2]);
          if (!seen.has(k) && getStudyState(r[1], r[2]) === filters.state) {
            const candidate = {
              _fromIndex: true,
              _bucket: r[0],
              w: r[1],
              p: r[2],
              g: r[3] || null,
              es: r[4],
              lvl: r[5] || null
            };
            if (matchesEntryFilters(candidate)) {
              seen.add(k);
              pool.push(candidate);
            }
          }
        });
      }
      modeLabel = tr('dict.filteredLabel');
    } else {
      const entries = await ensureShard(filters.bucket);
      pool = entries.filter(matchesEntryFilters);
      const bucketObj = DICT_BUCKETS.find((b) => b.id === filters.bucket);
      modeLabel = tr('dict.letterLabel', { letter: bucketObj ? bucketObj.label : filters.bucket.toUpperCase() });
    }
  } catch (_) {
    statusEl.textContent = tr('dict.loadError');
    container.replaceChildren();
    moreBtn.hidden = true;
    return;
  }

  const shown = pool.slice(0, visibleLimit);
  container.replaceChildren();

  if (shown.length === 0) {
    statusEl.textContent = tr('dict.emptyResult', { mode: modeLabel });
  } else {
    statusEl.textContent = tr('dict.showingResult', { mode: modeLabel, shown: shown.length, total: pool.length });
  }

  shown.forEach((entry) => {
    container.appendChild(createDictionaryCard(entry));
  });

  moreBtn.hidden = shown.length >= pool.length;
}

function selectBucket(bucketId) {
  if (!ALLOWED_BUCKETS.has(bucketId)) return;
  filters.bucket = bucketId;
  visibleLimit = PAGE_SIZE;
  document.querySelectorAll('.letter-btn').forEach((btn) => {
    btn.classList.toggle('is-active', btn.dataset.bucket === bucketId);
  });
  renderDictionaryResults();
}

function syncFilterInputsFromState() {
  const dictInput = document.getElementById('dictFilterInput');
  const heroInput = document.getElementById('heroSearchInput');
  if (dictInput && dictInput.value !== filters.query) dictInput.value = filters.query;
  if (heroInput && heroInput.value !== filters.query) heroInput.value = filters.query;
  document.getElementById('filterLevel').value = filters.level;
  document.getElementById('filterPos').value = filters.pos;
  document.getElementById('filterTopic').value = filters.topic;
  document.getElementById('filterRegister').value = filters.register;
  document.getElementById('filterState').value = filters.state;
}

function initDictionaryUI() {
  const lettersEl = document.getElementById('dictLetters');
  const filterInput = document.getElementById('dictFilterInput');
  const moreBtn = document.getElementById('dictMoreBtn');
  const modal = document.getElementById('wordModal');
  const modalCloseBtn = document.getElementById('modalCloseBtn');
  if (!lettersEl) return;

  if (modal && modalCloseBtn) {
    modalCloseBtn.addEventListener('click', () => modal.close());
    modal.addEventListener('click', (ev) => {
      if (ev.target === modal) modal.close();
    });
  }

  DICT_BUCKETS.forEach((bucket) => {
    const btn = el('button', `letter-btn${bucket.id === filters.bucket ? ' is-active' : ''}`, bucket.label);
    btn.type = 'button';
    btn.dataset.bucket = bucket.id;
    btn.addEventListener('click', () => {
      filters.query = '';
      filters.level = 'all';
      filters.topic = 'all';
      filters.register = 'all';
      filters.state = 'all';
      syncFilterInputsFromState();
      selectBucket(bucket.id);
    });
    lettersEl.appendChild(btn);
  });

  let filterTimer = null;
  filterInput.addEventListener('input', () => {
    clearTimeout(filterTimer);
    filterTimer = setTimeout(() => {
      filters.query = sanitizeQuery(filterInput.value);
      visibleLimit = PAGE_SIZE;
      renderDictionaryResults();
    }, 160);
  });

  [
    ['filterLevel', 'level'],
    ['filterPos', 'pos'],
    ['filterTopic', 'topic'],
    ['filterRegister', 'register'],
    ['filterState', 'state']
  ].forEach(([id, key]) => {
    const selectEl = document.getElementById(id);
    if (!selectEl) return;
    selectEl.addEventListener('change', () => {
      filters[key] = selectEl.value || 'all';
      visibleLimit = PAGE_SIZE;
      renderDictionaryResults();
    });
  });

  const recallBtn = document.getElementById('recallToggle');
  if (recallBtn) {
    recallBtn.addEventListener('click', () => {
      filters.hideMeanings = !filters.hideMeanings;
      recallBtn.classList.toggle('is-active', filters.hideMeanings);
      recallBtn.setAttribute('aria-pressed', String(filters.hideMeanings));
      recallBtn.textContent = filters.hideMeanings ? tr('dict.showMeanings') : tr('dict.hideMeanings');
      renderDictionaryResults();
    });
  }

  const clearBtn = document.getElementById('clearFiltersBtn');
  if (clearBtn) {
    clearBtn.addEventListener('click', () => {
      filters.query = '';
      filters.level = 'all';
      filters.pos = 'all';
      filters.topic = 'all';
      filters.register = 'all';
      filters.state = 'all';
      visibleLimit = PAGE_SIZE;
      syncFilterInputsFromState();
      renderDictionaryResults();
    });
  }

  moreBtn.addEventListener('click', () => {
    visibleLimit += PAGE_SIZE;
    renderDictionaryResults();
  });

  // Hero search & quick chips
  const heroForm = document.getElementById('heroSearchForm');
  const heroInput = document.getElementById('heroSearchInput');
  if (heroForm && heroInput) {
    heroForm.addEventListener('submit', (ev) => {
      ev.preventDefault();
      filters.query = sanitizeQuery(heroInput.value);
      filters.level = 'all';
      filters.pos = 'all';
      filters.topic = 'all';
      filters.register = 'all';
      filters.state = 'all';
      visibleLimit = PAGE_SIZE;
      syncFilterInputsFromState();
      renderDictionaryResults();
      document.getElementById('diccionario').scrollIntoView({ behavior: 'smooth' });
    });
  }

  document.querySelectorAll('[data-quick]').forEach((btn) => {
    btn.addEventListener('click', () => {
      findAndOpenEntry(btn.dataset.quick);
    });
  });

  const myReviewBtn = document.getElementById('myReviewBtn');
  if (myReviewBtn) {
    myReviewBtn.addEventListener('click', () => {
      filters.state = 'saved';
      filters.level = 'all';
      filters.pos = 'all';
      filters.topic = 'all';
      filters.register = 'all';
      filters.query = '';
      visibleLimit = PAGE_SIZE;
      syncFilterInputsFromState();
      renderDictionaryResults();
      document.getElementById('diccionario').scrollIntoView({ behavior: 'smooth' });
    });
  }

  const voiceSel = document.getElementById('voiceSelect');
  if (voiceSel) {
    try {
      selectedVoiceURI = localStorage.getItem(VOICE_KEY) || '';
    } catch (_) {}
    populateVoiceSelector();
    if (typeof window !== 'undefined' && 'speechSynthesis' in window) {
      window.speechSynthesis.addEventListener('voiceschanged', populateVoiceSelector);
    }
    voiceSel.addEventListener('change', () => {
      selectedVoiceURI = voiceSel.value || '';
      try {
        localStorage.setItem(VOICE_KEY, selectedVoiceURI);
      } catch (_) {}
      speakGerman('Guten Tag, willkommen bei alemanclaro.');
    });
  }

  selectBucket('a');
}

const PREFIX_FAMILIES = [
  {
    root: 'kommen',
    meaning: 'venir / desplazarse',
    summary: 'Un prefijo cambia dirección, compañía o convierte el movimiento en "recibir".',
    items: [
      {
        verb: 'ankommen',
        prefix: 'an',
        sep: true,
        meaning: 'llegar a un destino',
        behavior: 'Separable · Auxiliar: sein',
        exDe: 'Der Zug *kommt* um acht Uhr ^an^.',
        exEs: 'El tren llega a las ocho.',
        icon: 'arrive'
      },
      {
        verb: 'mitkommen',
        prefix: 'mit',
        sep: true,
        meaning: 'acompañar / venir con alguien',
        behavior: 'Separable · Auxiliar: sein',
        exDe: '*Kommst* du heute ins Kino ^mit^?',
        exEs: '¿Vienes al cine con nosotros hoy?',
        icon: 'together'
      },
      {
        verb: 'bekommen',
        prefix: 'be',
        sep: false,
        meaning: 'recibir / obtener (falso amigo)',
        behavior: 'Inseparable (sin ge-) · Auxiliar: haben',
        exDe: 'Ich *bekomme* heute ^einen Brief^.',
        exEs: 'Hoy recibo una carta.',
        icon: 'receive'
      }
    ]
  },
  {
    root: 'ziehen',
    meaning: 'tirar / mover',
    summary: 'Al aplicarse a ropa o vivienda, cada prefijo indica ponerse, quitarse o cambiar de casa.',
    items: [
      {
        verb: 'anziehen',
        prefix: 'an',
        sep: true,
        meaning: 'ponerse ropa',
        behavior: 'Separable · Auxiliar: haben (+ Akk.)',
        exDe: 'Es ist kalt, *zieh* eine Jacke ^an^.',
        exEs: 'Hace frío, ponte una chaqueta.',
        icon: 'puton'
      },
      {
        verb: 'ausziehen',
        prefix: 'aus',
        sep: true,
        meaning: 'quitarse ropa / mudarse fuera',
        behavior: 'Separable · Auxiliar: haben / sein',
        exDe: 'Im Flur *ziehe* ich die Schuhe ^aus^.',
        exEs: 'En el pasillo me quito los zapatos.',
        icon: 'takeoff'
      },
      {
        verb: 'umziehen',
        prefix: 'um',
        sep: true,
        meaning: 'mudarse de vivienda',
        behavior: 'Separable · Auxiliar: sein',
        exDe: 'Wir *ziehen* nächste Woche ^um^.',
        exEs: 'Nos mudamos la próxima semana.',
        icon: 'move'
      }
    ]
  },
  {
    root: 'kaufen',
    meaning: 'comprar',
    summary: 'Distingue entre comprar algo puntual, hacer la compra diaria o el sentido inverso (vender).',
    items: [
      {
        verb: 'kaufen',
        prefix: '',
        sep: false,
        meaning: 'comprar (un objeto concreto)',
        behavior: 'Verbo base · Auxiliar: haben (+ Akk.)',
        exDe: 'Ich *kaufe* heute ^ein neues Buch^.',
        exEs: 'Hoy compro un libro nuevo.',
        icon: 'buy'
      },
      {
        verb: 'einkaufen',
        prefix: 'ein',
        sep: true,
        meaning: 'hacer la compra (víveres / mercado)',
        behavior: 'Separable · Auxiliar: haben',
        exDe: 'Wir *kaufen* samstags im Supermarkt ^ein^.',
        exEs: 'Hacemos la compra los sábados en el súper.',
        icon: 'basket'
      },
      {
        verb: 'verkaufen',
        prefix: 'ver',
        sep: false,
        meaning: 'vender (sentido contrario)',
        behavior: 'Inseparable (sin ge-) · Auxiliar: haben',
        exDe: 'Er *verkauft* ^sein altes Auto^.',
        exEs: 'Él vende su coche viejo.',
        icon: 'sell'
      }
    ]
  },
  {
    root: 'stehen',
    meaning: 'estar de pie',
    summary: 'De la postura física pasa a levantarse o a "ponerse en lugar de una idea" (entender).',
    items: [
      {
        verb: 'stehen',
        prefix: '',
        sep: false,
        meaning: 'estar de pie / estar escrito',
        behavior: 'Verbo base · Auxiliar: haben (+ Dat. lugar)',
        exDe: 'Der Stuhl *steht* ~vor dem Fenster~.',
        exEs: 'La silla está delante de la ventana.',
        icon: 'stand'
      },
      {
        verb: 'aufstehen',
        prefix: 'auf',
        sep: true,
        meaning: 'levantarse (hacia arriba)',
        behavior: 'Separable · Auxiliar: sein',
        exDe: 'Ich *stehe* um sieben Uhr ^auf^.',
        exEs: 'Me levanto a las siete.',
        icon: 'rise'
      },
      {
        verb: 'verstehen',
        prefix: 'ver',
        sep: false,
        meaning: 'entender / comprender',
        behavior: 'Inseparable (sin ge-) · Auxiliar: haben',
        exDe: 'Ich *verstehe* ^die neue Regel^.',
        exEs: 'Entiendo la nueva regla.',
        icon: 'idea'
      }
    ]
  },
  {
    root: 'suchen',
    meaning: 'buscar',
    summary: 'Según el prefijo pasa de buscar en general a seleccionar entre opciones o visitar a alguien.',
    items: [
      {
        verb: 'suchen',
        prefix: '',
        sep: false,
        meaning: 'buscar (en general)',
        behavior: 'Verbo base · Auxiliar: haben (+ Akk.)',
        exDe: 'Ich *suche* ^eine neue Wohnung^.',
        exEs: 'Busco un apartamento nuevo.',
        icon: 'search'
      },
      {
        verb: 'aussuchen',
        prefix: 'aus',
        sep: true,
        meaning: 'elegir / seleccionar',
        behavior: 'Separable · Auxiliar: haben',
        exDe: 'Sie *sucht* sich ^ein Kleid^ ^aus^.',
        exEs: 'Ella elige un vestido.',
        icon: 'pick'
      },
      {
        verb: 'besuchen',
        prefix: 'be',
        sep: false,
        meaning: 'visitar (persona o lugar)',
        behavior: 'Inseparable (sin ge-) · Auxiliar: haben',
        exDe: 'Am Sonntag *besuche* ich ^meine Eltern^.',
        exEs: 'El domingo visito a mis padres.',
        icon: 'visit'
      }
    ]
  }
];

function buildPrefixIllustration(kind) {
  const ns = 'http://www.w3.org/2000/svg';
  const svg = document.createElementNS(ns, 'svg');
  svg.setAttribute('viewBox', '0 0 64 44');
  svg.setAttribute('class', 'prefix-illus');
  svg.setAttribute('aria-hidden', 'true');

  const add = (tag, attrs) => {
    const node = document.createElementNS(ns, tag);
    Object.entries(attrs).forEach(([k, v]) => node.setAttribute(k, v));
    svg.appendChild(node);
  };

  const baseStroke = { fill: 'none', stroke: 'currentColor', 'stroke-width': '1.8', 'stroke-linecap': 'round', 'stroke-linejoin': 'round' };
  const blueStroke = { fill: 'none', stroke: '#2563EB', 'stroke-width': '2', 'stroke-linecap': 'round', 'stroke-linejoin': 'round' };
  const goldFill = { fill: '#E5A000', stroke: 'currentColor', 'stroke-width': '1.5' };

  if (kind === 'arrive') {
    add('path', { ...blueStroke, d: 'M8 24 H36 M30 18 L36 24 L30 30' });
    add('path', { ...baseStroke, d: 'M46 10 C41 10 38 14 38 18 C38 24 46 34 46 34 C46 34 54 24 54 18 C54 14 51 10 46 10 Z' });
    add('circle', { cx: '46', cy: '18', r: '3', ...goldFill });
  } else if (kind === 'together') {
    add('circle', { cx: '22', cy: '13', r: '4', ...baseStroke });
    add('path', { ...baseStroke, d: 'M15 34 V24 C15 21 18 19 22 19 C26 19 29 21 29 24 V34' });
    add('circle', { cx: '41', cy: '14', r: '4', ...blueStroke });
    add('path', { ...blueStroke, d: 'M34 34 V25 C34 22 37 20 41 20 C45 20 48 22 48 25 V34' });
  } else if (kind === 'receive') {
    add('rect', { x: '24', y: '10', width: '20', height: '16', rx: '2', ...goldFill });
    add('path', { ...blueStroke, d: 'M10 18 H20 M16 14 L20 18 L16 22' });
    add('path', { ...baseStroke, d: 'M16 34 H48 C51 34 53 32 53 29 H36 L32 32 H16 Z' });
  } else if (kind === 'puton') {
    add('path', { ...baseStroke, d: 'M22 10 L32 14 L42 10 L50 18 L45 23 L42 20 V36 H22 V20 L19 23 L14 18 Z' });
    add('path', { ...blueStroke, d: 'M8 22 H17 M14 19 L17 22 L14 25' });
  } else if (kind === 'takeoff') {
    add('path', { ...baseStroke, d: 'M18 14 L26 10 L38 10 L46 14 L42 35 H22 Z' });
    add('path', { ...blueStroke, d: 'M44 22 H56 M52 18 L56 22 L52 26' });
  } else if (kind === 'move') {
    add('path', { ...baseStroke, d: 'M8 24 L17 15 L26 24 V35 H8 Z' });
    add('path', { ...blueStroke, d: 'M25 14 C30 8 36 8 41 14 M37 14 H41 V10' });
    add('path', { ...goldFill, d: 'M38 24 L47 15 L56 24 V35 H38 Z' });
  } else if (kind === 'buy') {
    add('rect', { x: '18', y: '14', width: '28', height: '22', rx: '2', ...baseStroke });
    add('path', { ...baseStroke, d: 'M25 14 V11 C25 8 28 6 32 6 C36 6 39 8 39 11 V14' });
    add('circle', { cx: '32', cy: '25', r: '4', ...goldFill });
  } else if (kind === 'basket') {
    add('path', { ...baseStroke, d: 'M14 18 H50 L45 36 H19 Z' });
    add('path', { ...blueStroke, d: 'M23 18 L28 9 M41 18 L36 9 M32 23 V31 M28 27 H36' });
  } else if (kind === 'sell') {
    add('path', { ...baseStroke, d: 'M14 14 H34 L48 28 L36 40 L22 26 V14 Z' });
    add('circle', { cx: '22', cy: '21', r: '2.5', ...goldFill });
    add('path', { ...blueStroke, d: 'M46 10 L56 20 M50 20 H56 V14' });
  } else if (kind === 'stand') {
    add('circle', { cx: '32', cy: '10', r: '4', ...baseStroke });
    add('path', { ...baseStroke, d: 'M32 15 V28 M24 21 H40 M28 38 L32 28 L36 38 M18 38 H46' });
  } else if (kind === 'rise') {
    add('path', { ...baseStroke, d: 'M12 34 H52' });
    add('path', { ...blueStroke, d: 'M32 30 V10 M25 17 L32 10 L39 17' });
    add('circle', { cx: '46', cy: '14', r: '4', ...goldFill });
  } else if (kind === 'idea') {
    add('path', { ...goldFill, d: 'M32 8 C26 8 22 12 22 18 C22 22 25 25 27 28 H37 C39 25 42 22 42 18 C42 12 38 8 32 8 Z' });
    add('path', { ...baseStroke, d: 'M28 32 H36 M29 36 H35' });
  } else if (kind === 'search') {
    add('circle', { cx: '28', cy: '20', r: '10', ...baseStroke });
    add('path', { ...blueStroke, d: 'M36 27 L48 37' });
  } else if (kind === 'pick') {
    add('rect', { x: '12', y: '10', width: '14', height: '24', rx: '2', ...baseStroke });
    add('rect', { x: '34', y: '10', width: '18', height: '24', rx: '2', ...goldFill });
    add('path', { ...blueStroke, d: 'M38 22 L42 26 L49 18' });
  } else {
    add('path', { ...baseStroke, d: 'M12 22 L24 12 L36 22 V35 H12 Z' });
    add('path', { ...blueStroke, d: 'M52 24 H39 M44 19 L39 24 L44 29' });
  }

  return svg;
}

function initPrefixModule() {
  const tabsEl = document.getElementById('prefixTabs');
  const bannerEl = document.getElementById('prefixRootBanner');
  const gridEl = document.getElementById('prefixGrid');
  if (!tabsEl || !bannerEl || !gridEl) return;

  let activeRoot = PREFIX_FAMILIES[0].root;

  const renderTabs = () => {
    tabsEl.replaceChildren();
    PREFIX_FAMILIES.forEach((fam) => {
      const locFam = tr(`prefixData.${fam.root}`);
      const famMeaning = locFam && locFam.meaning ? locFam.meaning : fam.meaning;
      const btn = el('button', 'prefix-tab', `${fam.root} (${famMeaning})`);
      btn.type = 'button';
      btn.role = 'tab';
      btn.dataset.root = fam.root;
      btn.addEventListener('click', () => {
        activeRoot = fam.root;
        renderFamily();
      });
      tabsEl.appendChild(btn);
    });
  };

  const renderFamily = () => {
    const fam = PREFIX_FAMILIES.find((f) => f.root === activeRoot) || PREFIX_FAMILIES[0];
    const locFam = tr(`prefixData.${fam.root}`) || {};
    const famMeaning = locFam.meaning || fam.meaning;
    const famSummary = locFam.summary || fam.summary;

    tabsEl.querySelectorAll('.prefix-tab').forEach((b) => {
      const isActive = b.dataset.root === fam.root;
      b.classList.toggle('is-active', isActive);
      b.setAttribute('aria-selected', String(isActive));
    });

    bannerEl.replaceChildren();
    const left = el('div');
    const title = el('div', 'prefix-root-title');
    title.appendChild(document.createTextNode(tr('prefixes.rootPrefix')));
    title.appendChild(el('strong', '', fam.root));
    title.appendChild(document.createTextNode(` (${famMeaning})`));
    left.appendChild(title);
    left.appendChild(el('div', 'prefix-root-sub', famSummary));

    const openRootBtn = el('button', 'btn btn-ghost', tr('prefixes.viewCard', { root: fam.root }));
    openRootBtn.type = 'button';
    openRootBtn.addEventListener('click', () => findAndOpenEntry(fam.root));

    bannerEl.appendChild(left);
    bannerEl.appendChild(openRootBtn);

    gridEl.replaceChildren();
    fam.items.forEach((item) => {
      const locItem = (locFam.items && locFam.items[item.verb]) || {};
      const itemMeaning = locItem.meaning || item.meaning;
      const itemBehavior = locItem.behavior || item.behavior;
      const itemExEs = locItem.exEs || item.exEs;

      const card = el('article', 'prefix-card');

      const visual = el('div', 'prefix-visual');
      const formula = el('div', 'prefix-formula');
      if (item.prefix) {
        formula.appendChild(el('span', 'hl-blue', `${item.prefix}-`));
        formula.appendChild(document.createTextNode('+'));
        formula.appendChild(el('span', '', fam.root));
        formula.appendChild(document.createTextNode('='));
        formula.appendChild(el('span', 'hl-verb', item.verb));
      } else {
        formula.appendChild(el('span', 'hl-verb', item.verb));
        formula.appendChild(el('span', 'dict-pos', tr('prefixes.rootTag')));
      }
      visual.appendChild(formula);
      visual.appendChild(buildPrefixIllustration(item.icon));
      card.appendChild(visual);

      const info = el('div');
      info.appendChild(el('div', 'prefix-meaning', itemMeaning));
      info.appendChild(el('div', 'prefix-behavior', itemBehavior));
      card.appendChild(info);

      const exBox = el('div', 'prefix-ex');
      const exDe = el('p', 'prefix-ex-de');
      appendMarkedText(exDe, item.exDe);
      exBox.appendChild(exDe);
      exBox.appendChild(el('p', 'prefix-ex-es', itemExEs));
      card.appendChild(exBox);

      const footer = el('div', 'dict-card-footer');
      const openBtn = el('button', 'btn-link', tr('prefixes.viewConj'));
      openBtn.type = 'button';
      openBtn.addEventListener('click', () => findAndOpenEntry(item.verb));

      const audioBtn = el('button', 'audio-btn', tr('prefixes.hear'));
      audioBtn.type = 'button';
      audioBtn.setAttribute('aria-label', tr('prefixes.hearAria', { word: item.verb }));
      audioBtn.addEventListener('click', () => speakGerman(`${item.verb}. ${item.exDe}`));

      footer.appendChild(openBtn);
      footer.appendChild(audioBtn);
      card.appendChild(footer);
      gridEl.appendChild(card);
    });
  };

  refreshPrefixesUI = () => {
    renderTabs();
    renderFamily();
  };

  refreshPrefixesUI();
}

document.addEventListener('DOMContentLoaded', () => {
  if (window.ALEMAN_I18N) {
    window.ALEMAN_I18N.applyDomTranslations();
  }

  loadSavedScore();
  loadStudyMap();
  updateScoreUI();
  updateSavedCountUI();
  renderHeroCard();
  renderPracticeGrid();
  initPrefixModule();
  initDictionaryUI();

  const refreshDynamicLanguageUI = () => {
    if (window.ALEMAN_I18N) window.ALEMAN_I18N.applyDomTranslations();
    populateVoiceSelector();
    renderHeroCard();
    renderPracticeGrid();
    if (typeof refreshPrefixesUI === 'function') refreshPrefixesUI();
    renderDictionaryResults();
    const recallBtn = document.getElementById('recallToggle');
    if (recallBtn) {
      recallBtn.textContent = filters.hideMeanings ? tr('dict.showMeanings') : tr('dict.hideMeanings');
    }
    const isDark = document.documentElement.getAttribute('data-theme') === 'dark';
    const tBtn = document.getElementById('themeToggle');
    if (tBtn) tBtn.setAttribute('aria-label', isDark ? tr('nav.themeLight') : tr('nav.themeDark'));
  };

  const langSwitcher = document.getElementById('langSwitcher');
  if (langSwitcher && window.ALEMAN_I18N) {
    langSwitcher.querySelectorAll('.lang-btn').forEach((btn) => {
      btn.addEventListener('click', () => {
        window.ALEMAN_I18N.setLanguage(btn.dataset.lang, true);
        refreshDynamicLanguageUI();
      });
    });
    window.ALEMAN_I18N.detectEdgeRegion(refreshDynamicLanguageUI);
  }

  const themeToggle = document.getElementById('themeToggle');
  const applyTheme = (theme) => {
    const isDark = theme === 'dark';
    document.documentElement.setAttribute('data-theme', isDark ? 'dark' : 'light');
    if (themeToggle) {
      themeToggle.setAttribute('aria-label', isDark ? tr('nav.themeLight') : tr('nav.themeDark'));
    }
  };

  try {
    const savedTheme = localStorage.getItem(THEME_KEY);
    if (savedTheme === 'dark' || savedTheme === 'light') {
      applyTheme(savedTheme);
    }
  } catch (_) {}

  if (themeToggle) {
    themeToggle.addEventListener('click', () => {
      const current = document.documentElement.getAttribute('data-theme');
      const next = current === 'dark' ? 'light' : 'dark';
      applyTheme(next);
      try {
        localStorage.setItem(THEME_KEY, next);
      } catch (_) {}
    });
  }

  const navToggle = document.getElementById('navToggle');
  const primaryNav = document.getElementById('primaryNav');
  navToggle.addEventListener('click', () => {
    const isOpen = primaryNav.classList.toggle('is-open');
    navToggle.setAttribute('aria-expanded', String(isOpen));
  });

  primaryNav.querySelectorAll('a').forEach((link) => {
    link.addEventListener('click', () => {
      primaryNav.classList.remove('is-open');
      navToggle.setAttribute('aria-expanded', 'false');
    });
  });

  document.getElementById('heroFlashcard').addEventListener('click', flipHeroCard);
  document.getElementById('heroFlipBtn').addEventListener('click', flipHeroCard);

  const heroAudioBtn = document.getElementById('heroAudioBtn');
  if (heroAudioBtn) {
    heroAudioBtn.addEventListener('click', () => {
      const item = DECK[heroIndex];
      speakGerman(`${item.article} ${item.word}`);
    });
  }

  document.getElementById('heroPrev').addEventListener('click', () => {
    heroIndex = (heroIndex - 1 + DECK.length) % DECK.length;
    renderHeroCard();
  });

  document.getElementById('heroNext').addEventListener('click', () => {
    heroIndex = (heroIndex + 1) % DECK.length;
    renderHeroCard();
  });

  document.querySelectorAll('.quiz-buttons .art-btn').forEach((btn) => {
    btn.addEventListener('click', () => {
      const item = DECK[heroIndex];
      const guess = btn.dataset.guess;
      const feedback = document.getElementById('heroFeedback');
      const card = document.getElementById('heroFlashcard');

      setFeedbackNode(
        feedback,
        guess === item.article ? tr('hero.feedbackCorrect') : tr('hero.feedbackWrongPrefix', { guess }),
        item.article,
        item.word,
        '.'
      );

      if (!card.classList.contains('is-flipped')) {
        flipHeroCard();
      }
    });
  });

  document.querySelectorAll('#flashcards .filter-btn').forEach((btn) => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('#flashcards .filter-btn').forEach((b) => b.classList.remove('is-active'));
      btn.classList.add('is-active');
      activeLevel = btn.dataset.level;
      renderPracticeGrid();
    });
  });
});

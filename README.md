<p align="center">
  <img src="alemanclaro-web/assets/alemanclaro-banner.jpg" alt="alemanclaro.online — Clear German A1–B1" width="100%" />
</p>

<p align="center">
  <strong>English</strong> · <a href="README.de.md">Deutsch</a> · <a href="README.es.md">Español</a>
</p>

# <img src="alemanclaro-web/assets/icon-mark.png" alt="alemanclaro.online icon" width="32" align="center" /> alemanclaro.online

A free, straightforward, sign-up-free web platform to learn German from scratch (**A1 to B1**), designed specifically for Spanish speakers.

**Live site:** https://alemanclaro.online

---

## About this project

This is a personal self-taught project built with a dual purpose:

1. **Learn German with clarity** — structuring the concepts that challenge Spanish speakers most (*der / die / das* grammatical genders, separable verbs, *Akkusativ* and *Dativ* cases, verb conjugations, and false friends) into practical, no-fluff study tools.
2. **Learn and share real-world web development** — building a fast, accessible, zero-framework production architecture that stays open so other learners can study the codebase, suggest improvements, refine examples, or contribute new vocabulary.

Whether you are learning German, building your first web projects, or a native/fluent speaker willing to review examples, your ideas, issues, and pull requests are welcome.

---

## What is included today

- **Consistent color coding:** articles clearly distinguished across the entire interface (`der` in blue, `die` in red, `das` in green) and grammatical cases highlighted directly (`Akkusativ` in blue, `Dativ` in red).
- **Sharded didactic dictionary (16,725 entries):** on-demand loading via per-letter JSON shards plus a global search index (`alemanclaro-web/data/`), including 809 leveled core entries (A1–C1) and 377 key verbs with full conjugations in *Präsens*, *Präteritum*, and *Perfekt*.
- **Frequent confusions (*A vs. B*):** visual mind maps comparing verbs that often translate to the same Spanish word (*wissen / kennen / können*, *legen / liegen / stellen / stehen*, *kommen / ankommen / bekommen*, *wohnen / leben / mieten / vermieten*).
- **Verb prefixes:** visual breakdown showing how separable and inseparable prefixes (`an-`, `auf-`, `aus-`, `ein-`, `mit-`, `um-`, `be-`, `ver-`) transform a root verb's meaning.
- **Interactive flashcards:** quick practice with German speech synthesis (`de-DE`), self-testing mode, and local review lists stored in `localStorage` without user accounts.
- **Editorial light / dark mode:** clean typography (`Newsreader` + `Inter`) and responsive layout for mobile and desktop.

---

## Repository structure

```text
alemanclaro-online/
├── alemanclaro-web/          # Static site ready for Cloudflare Pages
│   ├── index.html            # Main platform markup & metadata
│   ├── styles.css            # Editorial styling, dark mode & responsive layout
│   ├── app.js                # Dictionary, flashcards, audio & filter logic
│   ├── favicon.ico           # Multi-resolution browser favicon
│   ├── _headers              # HTTP security & caching headers for Cloudflare Pages
│   ├── robots.txt            # Basic crawler rules
│   ├── assets/               # Visual identity (OG banner, brand icon & PNG favicons)
│   └── data/                 # 33 JSON files (letter shards, essentials & search index)
├── scripts/                  # Python scripts to build & enrich the JSON shards
│   ├── build_dictionary_shards.py
│   ├── vocab_a2.py
│   ├── vocab_part2.py
│   ├── vocab_enrichments.py
│   └── vocab_verbs_b1.py
├── CONTRIBUTING.md           # Contribution guide
├── README.de.md              # German README
├── README.es.md              # Spanish README
└── LICENSE                   # MIT License
```

---

## Running locally

No Node dependencies or build tools are required. Simply serve the `alemanclaro-web` folder with any static HTTP server:

```bash
python -m http.server 8765 -d alemanclaro-web
```

Then open `http://localhost:8765` in your browser.

---

## How you can help

- **German / Teaching:** spot unnatural translations or sentences, propose better A1–B1 examples, or add everyday usage notes for life in Germany.
- **Frontend / UX:** improve accessibility, mobile ergonomics, or suggest new interactive practice exercises.
- **Ideas & bug reports:** open an *Issue* describing what you were testing and what could be improved.

Check [CONTRIBUTING.md](CONTRIBUTING.md) for step-by-step instructions on sending changes.

---

## License

Released under the [MIT License](LICENSE). Feel free to study, use, and adapt the code with proper attribution.

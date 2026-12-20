# Start Here: Slavic Languages for OSINT

**Practical linguistic tradecraft, script/transliteration pivots, regional registry guides, and curated public learning resources across East, West, and South Slavic languages.**

**Ecosystem:** [Start Here: OSINT](https://github.com/J-Messina-OSINT/osint-start-here) *(Foundations Hub)* | [Python Automation](https://github.com/J-Messina-OSINT/osint-python-automation) *(Automation Spoke)* | `slavic-osint-start-here` *(Language Spoke)* | [Distributed RF OSINT](https://github.com/J-Messina-OSINT/distributed-rf-osint) *(RF/SDR Spoke)* | [Russian Dark-Web CTI](https://github.com/J-Messina-OSINT/ru-darkweb-cti) *(CTI Flagship)*

**Publication:** Long-form walkthroughs and tradecraft essays live on **[Signal & Source](https://jmessinaosint.substack.com/)**.

---

## Why Slavic Linguistic Tradecraft Matters in OSINT

Machine translation catches surface meaning, but analysts routinely miss primary sources because of **script boundaries, transliteration drift, grammatical case endings, and gendered surnames**. A single person or company can appear across Russian, Ukrainian, Polish, Czech, Bulgarian, and Serbian registries under five different spellings, none of which show up in a naive English Google search.

This repository equips analysts and self-learners to bridge that gap:

1. **Scripts & Transliteration Pivots:** Navigate Cyrillic/Latin dual-script ecosystems (including Serbian diglossia, Polish/Czech diacritics, and BGN/PCGN vs. ICAO passport spellings).
2. **Domain Lexicons:** Read corporate extracts, court dockets, and regional news without relying blindly on cloud translators.
3. **Regional Registries & Multilingual Dorking:** Search official public business/UBO registries and build stem-based queries that survive Slavic noun declensions.
4. **Curated Learning & Communities:** Open-source study workflows, dictionaries, GitHub repositories, subreddits, and study communities for building real reading speed.

---

## Modules

| Module | Scope | Languages Covered |
| :--- | :--- | :--- |
| [`01-scripts-and-transliteration/`](./01-scripts-and-transliteration) | Alphabet matrices, diacritic folding, BGN/PCGN vs. passport/chat translit | RU, UK, PL, CS, BG, SR |
| [`02-osint-lexicons/`](./02-osint-lexicons) | Legal entities, registry IDs, regional media & CTI vocabulary | RU, UK, PL, CS, BG, SR |
| [`03-regional-registries-and-dorks/`](./03-regional-registries-and-dorks) | Official public corporate/UBO portals & declension-safe dorking | RU, UK, PL, CS, BG, SR |
| [`04-learning-and-communities/`](./04-learning-and-communities) | Analyst study methods, open dictionaries, Reddit/Discord/GitHub directory | Slavic Family |
| [`scripts/`](./scripts) | Automated Cyrillic/Latin/translit & gendered surname query expander | Python 3.10+ (Stdlib) |

---

## Quick Start

Generate multi-script and transliteration search variants for a Slavic name offline:

```bash
git clone https://github.com/J-Messina-OSINT/slavic-osint-start-here.git
cd slavic-osint-start-here
python scripts/slavic_name_expander.py "Алексей Ковалев"
python scripts/slavic_name_expander.py "Łukasz Kowalski" --json
python scripts/slavic_name_expander.py "Милош Петровић" --lang sr
python scripts/slavic_name_expander.py "Георги Вълканов" --lang bg
```

Supported `--lang` modes: `auto` (default), `ru`, `uk`, `pl`, `cs`, `bg`, and `sr`. Pass `--json` for structured output.

---

## Content & IP Guardrails

* **Self-Authored & Open-Source Only:** All study workflows, glossaries, and scripts are original or link strictly to publicly accessible open resources. No copyrighted textbooks, paid courseware, or government-restricted language training files are hosted here.
* **Local-First Triage:** For sensitive operational text, pair these glossaries with offline dictionaries or local LLMs rather than pasting active investigation strings into cloud translators.

---

## License

Released under the [MIT License](./LICENSE).

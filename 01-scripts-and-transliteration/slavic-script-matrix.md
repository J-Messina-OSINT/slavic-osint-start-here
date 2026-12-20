# Slavic Script Matrix & Cross-Language Pivot Traps

Slavic OSINT spans two primary writing systems (**Cyrillic** and **Latin**) plus one fully diglossic ecosystem (**Serbian**), where the exact same entity frequently appears in both scripts within a single document set.

---

## 1. Language & Script Overview

| Language | Branch | Script(s) | Distinguishing Letters / Diacritics | OSINT Indexing Note |
| :--- | :--- | :--- | :--- | :--- |
| **Russian (`ru`)** | East | Cyrillic (33) | `ё`, `ы`, `э`, `ъ` | `ё` is routinely replaced by `е` in news, registries, and chat logs; always search both. |
| **Ukrainian (`uk`)** | East | Cyrillic (33) | `є`, `і`, `ї`, `ґ`, apostrophe `'` | Lacks Russian `ё`, `ы`, `э`, `ъ`; `г` represents `/ɦ/` (`h`), while `ґ` is hard `/g/`. |
| **Polish (`pl`)** | West | Latin (32) | `ą, ć, ę, ł, ń, ó, ś, ź, ż` | Digraphs `cz, sz, rz, dz, dż, dź, ch`. International databases frequently strip diacritics (`Łódź` → `Lodz`). |
| **Czech (`cs`)** | West | Latin (42) | `á, č, ď, é, ě, í, ň, ó, ř, š, ť, ú, ů, ý, ž` | `ch` is treated as a single alphabetized letter after `h`. Strip diacritics when searching Western sanctions/shipping lists. |
| **Bulgarian (`bg`)** | South | Cyrillic (30) | No `ё`, `ы`, `э`; `ъ` is a full vowel (`/ɤ/`) | `щ` sounds like `sht` (not Russian `shch`). Official EU/export documents use Bulgarian Streamlined romanization. |
| **Serbian (`sr`)** | South | **Cyrillic (30) & Latin (30)** | Cyrillic: `ђ, ј, љ, њ, ћ, џ` · Latin: `đ, j, lj, nj, ć, dž, č, š, ž` | Exact 1:1 bijective mapping between scripts. Always run every entity query in **both** Cyrillic and Latin (with and without diacritics). |

---

## 2. Script-Specific Traps in OSINT Collection

* **Cyrillic/Latin Homoglyphs:** Lookalike letters (`А/A`, `В/B`, `Е/E`, `К/K`, `М/M`, `Н/H`, `О/O`, `Р/P`, `С/C`, `Т/T`, `Х/X`) break exact-match keyword searches and are deliberately mixed into phishing domains, Telegram handles, and sanctions-evasion aliases. Normalize Unicode before deduplicating.
* **Ukrainian vs. Russian Name Drift:** Individuals born in Ukraine or operating across both spaces often have distinct Cyrillic spellings (e.g., Russian `Александр / Николай / Киев` vs. Ukrainian `Олександр / Микола / Київ`), producing completely different Latin transliterations (`Alexander` vs. `Oleksandr`, `Nikolay` vs. `Mykola`).
* **Diacritic Stripping in West/South Slavic:** Polish `ł` does **not** decompose via standard Unicode NFD stripping (`ł` stays `ł` unless explicitly mapped to `l`), and Serbian `đ` often degrades to either `d` or `dj` in flight manifests, SWIFT records, and corporate filings.
* **Bulgarian `ъ` and `щ`:** Treating Bulgarian Cyrillic with a Russian transliterator corrupts surnames and place names (e.g., `България` → `Bulgaria` / `Balgariya`, not `B'lgariya`; `Щ` → `Sht`, not `Shch`).

---

## 3. High-Frequency Cross-Slavic False Friends (OSINT Relevance)

Analysts moving from Russian into West/South Slavic should flag words that look familiar but shift meaning in corporate, legal, or reporting contexts:

| Word | Russian Meaning | West / South Slavic Trap |
| :--- | :--- | :--- |
| `магазин` / `magazyn` | Retail shop | Polish `magazyn` = **warehouse / storage depot** (logistics OSINT) |
| `фамилия` / `familija` | Surname | Serbian/Croatian `familija` = family (surname = `prezime` / `презиме`) |
| `протокол` / `protokół` | Official record / minutes | Consistent, though Polish `sklep` = **shop** (not Russian `склеп` = crypt) |
| `урод` / `uroda` | Freak / ugly person | Polish `uroda` = **beauty** |
| `позор` / `pozor` | Shame / disgrace | Czech `pozor` = **attention / warning** (critical on signs & advisories) |
| `право` / `právo` / `prawo` | Law / right | Consistent, whereas Serbian/Bulgarian `право` also means **straight ahead** |
| `завод` / `zawód` / `závod` | Factory / plant | Polish `zawód` = **profession / occupation**; Czech `závod` = **race / plant** |
| `листопад` | Leaf fall (noun) | Ukrainian `листопад` / Polish `listopad` / Czech `listopad` = **November** |

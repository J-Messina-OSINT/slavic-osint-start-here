# Transliteration Pivots & Spelling Drift

A single Russian or Ukrainian name can legitimately appear in Western registries, passports, sanctions lists, court dockets, and social media under **four or more Latin spellings**. Always pivot across standards rather than trusting a single English transcription.

---

## 1. Core Cyrillic-to-Latin Standards Compared

| Cyrillic | BGN/PCGN (US/UK Intel & Maps) | Russian Passport (ICAO Doc 9303, 2013+) | Ukrainian Passport (National 2010) | ISO 9 (Library / Scholarly) | Informal Chat / Forum Translit |
| :---: | :--- | :--- | :--- | :--- | :--- |
| `г` | `g` (RU), `h` (UK) | `g` | `h` (`zgh` after `з`) | `g` | `g` / `h` |
| `е` | `e` / `ye` (initial/post-vowel) | `e` | `e` | `e` | `e` / `je` |
| `ё` | `ë` / `yë` (often `yo`/`e`) | `e` | *(not used)* | `ë` | `yo` / `e` / `jo` |
| `є` | *(UK)* `ye` | *(not used)* | `ye` (initial), `ie` (else) | `ê` | `ye` / `e` |
| `ж` | `zh` | `zh` | `zh` | `ž` | `zh` / `j` |
| `и` | `i` (RU), `y` (UK) | `i` | `y` | `i` | `i` / `y` |
| `й` | `y` | `i` | `y` (initial), `i` (else) | `j` | `y` / `j` / `i` |
| `х` | `kh` | `kh` | `kh` | `h` | `kh` / `h` / `x` |
| `ц` | `ts` | `ts` | `ts` | `c` | `ts` / `c` / `tc` |
| `ч` | `ch` | `ch` | `ch` | `č` | `ch` / `4` |
| `ш` | `sh` | `sh` | `sh` | `š` | `sh` / `w` |
| `щ` | `shch` | `shch` | `shch` | `ŝ` | `shch` / `sch` / `w` |
| `ъ` | `"` (often omitted) | `ie` | *(not used)* | `ʺ` | *(omitted)* / `'` |
| `ы` | `y` | `y` | *(not used)* | `y` | `y` / `i` |
| `ь` | `'` (often omitted) | *(omitted)* | *(omitted)* | `ʹ` | *(omitted)* / `'` |
| `ю` | `yu` | `iu` | `yu` (initial), `iu` (else) | `û` | `yu` / `ju` / `u` |
| `я` | `ya` | `ia` | `ya` (initial), `ia` (else) | `â` | `ya` / `ja` / `a` |

*(Note: Bulgarian Streamlined 2009 maps `ъ` → `a`, `щ` → `sht`, `й` → `y`, `ю` → `yu`, `я` → `ya`, and word-final `-ия` → `-ia`.)*

---

## 2. Real-World Pivot Examples (Why Naive Searches Miss)

| Native Cyrillic | BGN/PCGN / Media | ICAO Passport (Post-2013) | Legacy Passport / Informal |
| :--- | :--- | :--- | :--- |
| `Юрий Яковлев` | `Yuriy Yakovlev` | `Iurii Iakovlev` | `Yuri Yakovlev` / `Juri Jakowlew` *(DE)* |
| `Алексей Щербаков` | `Aleksey Shcherbakov` | `Aleksei Shcherbakov` | `Alexey Scherbakov` / `Alexei Chtcherbakov` *(FR)* |
| `Дмитрий Хромов` | `Dmitriy Khromov` | `Dmitrii Khromov` | `Dmitry Hromov` / `Dmitri Chromow` |
| `Сергей Ковалёв` | `Sergey Kovalev` / `Kovalyov` | `Sergei Kovalev` | `Sergej Kowaljow` / `Serhiy Kovalov` *(UK)* |

---

## 3. High-Yield Pivot Rules

1. **Always Test the `y` / `i` / `iy` / `ii` Ending Swap:** Russian masculine first names (`Дмитрий`, `Сергей`, `Алексей`, `Евгений`) shift constantly between `-y`, `-ey`, `-ei`, `-iy`, and `-ii`.
2. **Watch European Corporate Filings:** Offshore registries in Cyprus, Germany, France, Austria, and Switzerland often preserve **German (`w` for `в`, `sch` for `ш`, `j` for `й/я/ю`)** or **French (`ou` for `у`, `tch` for `ч`, `ev`/`eff` for `ев`)** transcriptions from older visas or bank KYC forms.
3. **Check Both `e` and `yo` for `ё`:** Surnames like `Ковалёв`, `Семёнов`, `Артём`, and `Королёв` appear as `Kovalev`/`Kovalyov`, `Semenov`/`Semyonov`, `Artem`/`Artyom`, and `Korolev`/`Korolyov`.
4. **Serbian 1:1 Digraph Rule:** When converting Serbian Cyrillic to Latin, remember `љ ↔ lj`, `њ ↔ nj`, `џ ↔ dž`, `ђ ↔ đ` (often typed `dj`), and `ћ ↔ ć` (often stripped to `c`).

*Automate these Cyrillic/Latin and transliteration pivots offline using [`scripts/slavic_name_expander.py`](../scripts/slavic_name_expander.py).*

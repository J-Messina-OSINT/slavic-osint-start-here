# Multilingual Dorking for Slavic Languages

English search habits fail in Slavic languages because nouns, adjectives, and personal names **decline across 6 to 7 grammatical cases** and change endings by gender. A literal quoted search for `"Алексей Ковалев"` misses `"Алексея Ковалева"`, `"Алексею Ковалеву"`, and `"с Алексеем Ковалевым"`.

---

## 1. Surviving Grammatical Case Endings (Stemming)

Drop the last 1–2 inflectional characters when searching non-exact platforms or pair the nominative and genitive forms explicitly in Google/Yandex:

```text
# Match nominative, genitive, and instrumental forms of a Russian name
("Алексей Ковалев" OR "Алексея Ковалева" OR "Алексеем Ковалевым" OR "Ковалев А.")

# Handle ё / е variation explicitly
("Ковалёв" OR "Ковалев") ("ООО" OR "ИНН" OR "директор")

# Combine Ukrainian and Russian spellings for cross-border entities
("Олександр Коваленко" OR "Александр Коваленко") ("ЄДРПОУ" OR "ТОВ" OR "ООО")
```

---

## 2. Gendered Surname Pivots (Family & Co-Owner Mapping)

Slavic surnames inflect by gender; searching only the masculine base misses spouses, sisters, and female co-founders holding nominee shares (automate standalone gendered surname pivots with [`scripts/slavic_name_expander.py`](../scripts/slavic_name_expander.py)):

| Pattern | Masculine Base | Feminine Variant | Example Pair |
| :--- | :--- | :--- | :--- |
| **East / South (`-ov/-ev/-in`)** | `Ковалев` / `Иванов` | `Ковалева` / `Иванова` | `Kovalev` / `Kovaleva` |
| **East (`-skiy/-tskiy`)** | `Волковский` | `Волковская` | `Volkovskiy` / `Volkovskaya` |
| **Polish (`-ski/-cki/-dzki`)** | `Kowalski` | `Kowalska` | `Nowicki` / `Nowicka` |
| **Czech (`-ý` / `-ová`)** | `Nový` / `Dvořák` | `Nová` / `Dvořáková` | `Svoboda` / `Svobodová` |

```text
# Polish family / corporate co-director pivot
("Jan Kowalski" OR "Kowalska") ("KRS" OR "NIP" OR "Sp. z o.o.")
```

---

## 3. Engine Selection & Operator Differences

| Engine | Strengths in Slavic OSINT | Key Notes |
| :--- | :--- | :--- |
| **Yandex** | Superior Russian morphology matching, `.ru`/`.by`/`.kz` indexing, and reverse image search for Eastern European locations/architecture. | Supports `site:`, `mime:pdf`, `title:`, and proximity operators (`/`). Automatically inflects Russian words unless prefixed with `!` (exact form). |
| **Google** | Broadest global index, EU/West Slavic registries (`PL`, `CZ`, `BG`), `after:`/`before:` date filtering, and public `t.me/s/` indexing. | Less forgiving of Cyrillic declensions inside quotes; use explicit `OR` groups. |
| **Bing** | Useful secondary index for older corporate pages, `ip:` co-hosting pivots, and documents de-indexed elsewhere. | Pair with Wayback Machine CDX queries for removed procurement PDFs. |

---

## 4. Plug-and-Play Regional Dorks

```text
# Russian corporate & tender documents (PDF/DOCX)
site:.ru (filetype:pdf OR filetype:docx) ("ИНН" OR "ОГРН") "[Company or Surname Stem]"

# Public Telegram channels referencing a Polish or Czech entity
site:t.me/s/ ("[Entity Name]" OR "[KRS/ICO Number]")

# Serbian dual-script entity sweep (Cyrillic + Latin + ASCII-folded)
("Београд" OR "Beograd") ("[Cyrillic Name]" OR "[Latin Name]" OR "[ASCII Name]") ("d.o.o." OR "д.о.о.")

# Bulgarian procurement & corporate PDFs
site:.bg filetype:pdf ("ЕИК" OR "ООД" OR "ЕООД") "[Entity Name]"
```

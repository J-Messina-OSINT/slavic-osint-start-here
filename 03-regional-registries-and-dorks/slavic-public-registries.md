# Slavic Public Registries & Official Verification Portals

Always prefer **primary government registries** over commercial aggregators for final attribution, and query by **numeric registration ID** (`OGRN`, `EDRPOU`, `KRS`, `IČO`, `EIK`, `Matični broj`) whenever available.

> **Access Note:** Several portals enforce regional geoblocking, CAPTCHAs, or wartime access limits on individual PII. Do not attempt to bypass access controls; log the restriction and corroborate via secondary open filings or archived extracts.

---

## 1. Country-by-Country Primary Portals

| Country | Portal / Register | Official Domain | Primary Data Available |
| :--- | :--- | :--- | :--- |
| **Russia** | Federal Tax Service (EGRUL / EGRIP) | `egrul.nalog.ru` | PDF extracts with `OGRN`, `INN`, director, founders, registered seat, and `OKVED` codes. |
| **Russia** | Arbitration Court Dockets (Kad.Arbitr) | `kad.arbitr.ru` | Commercial litigation, contract disputes, counter-parties, and bankruptcy filings. |
| **Russia** | Fedresurs | `fedresurs.ru` | Insolvency notices, asset pledges, and mandatory corporate disclosures. |
| **Ukraine** | Unified State Register (EDR) | `usr.minjust.gov.ua` | Entity status, `EDRPOU`, executives, and beneficial ownership *(subject to martial-law redactions)*. |
| **Ukraine** | Prozorro Public Procurement | `prozorro.gov.ua` | Government tenders, winning bidders, contract values, and supplier IDs. |
| **Ukraine** | Unified State Register of Court Decisions | `reyestr.court.gov.ua` | Public court rulings (anonymized party names, searchable by case number/keywords). |
| **Poland** | National Court Register (KRS / PRS) | `wyszukiwarka-krs.ms.gov.pl` / `prs.ms.gov.pl` | Current & historical company extracts (`KRS`), management board, shareholders, and financial statements (`rdf-przegladarka.ms.gov.pl`; legacy `ekrs.ms.gov.pl` redirects here). |
| **Poland** | CEIDG (Sole Proprietors) | `aplikacja.ceidg.gov.pl` | Individual business registrations (`JDG`) indexed by `NIP` and `REGON`. |
| **Poland** | Central Register of Beneficial Owners (CRBR) | `crbr.podatki.gov.pl` | Declared Ultimate Beneficial Owners (`Beneficjent rzeczywisty`) indexed by `NIP` or `PESEL` *(subject to post-CJEU AML transition toward legitimate-interest access)*. |
| **Czechia** | ARES (Unified Business Register) | `ares.gov.cz` | Cross-registry lookup by `IČO`, pulling tax, trade (`RŽP`), and commercial records. |
| **Czechia** | Public Register & Collection of Deeds | `or.justice.cz` | Full corporate history, statutory bodies, and uploaded PDF annual reports (`Sbírka listin`). |
| **Czechia** | Register of Beneficial Owners (ESM) | `esm.justice.cz` | Declared UBO records for Czech legal entities *(general public lookup closed effective Dec 17, 2025 under post-CJEU rulings; restricted to authorities, AML obliged entities, and approved legitimate-interest requests)*. |
| **Bulgaria** | Commercial Register (TRRYULNC) | `portal.registryagency.bg` | Entity status by `EIK`, managers, shareholders, and scanned incorporation deeds. |
| **Serbia** | Business Registers Agency (APR) | `apr.gov.rs` | Corporate extracts by `Matični broj`, directors, ownership stakes, and beneficial owners. |

---

## 2. Cross-Border Corroboration Portals

* **EU VIES VAT Validation:** `ec.europa.eu/taxation_customs/vies/` (verifies active VAT numbers across Poland (`PL`), Czechia (`CZ`), and Bulgaria (`BG`)).
* **OpenSanctions:** `opensanctions.org` (consolidated PEP, sanctions, and debarment dataset linking Cyrillic and Latin aliases across jurisdictions).
* **OpenCorporates:** `opencorporates.com` (useful for initial cross-border officer pivots before pulling primary extracts from national portals).

---

## 3. Analyst Verification Workflow

1. **Pull the Primary Extract First:** Save the official PDF (`Выписка`, `Odpis`, `Výpis`) locally and record its `SHA-256` hash and UTC date.
2. **Pivot on Historical Addresses & Officers:** Shell networks reuse registered seats, nominee directors, and identical statutory language across multiple LLCs.
3. **Check Signing Authority Limits:** In Ukraine, Poland, and Czechia, check whether a director can bind the company **individually** or requires **joint signatures**; this often reveals who holds operational control.

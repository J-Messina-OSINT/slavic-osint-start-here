# Slavic Corporate, Legal & Registry Lexicon

Searching corporate registries by **numeric registration ID** beats name searches every time; it bypasses script drift, transliteration variance, and near-duplicate shell names.

---

## 1. Primary Corporate & Tax Identifiers by Country

| Country | Primary Entity ID | Digits | Tax / VAT ID | Sole Trader / Special Register |
| :--- | :--- | :---: | :--- | :--- |
| **Russia** | **OGRN (`ОГРН`)** *(EGRUL)* | 13 *(OGRNIP: 15)* | **INN (`ИНН`)** (10 org / 12 indiv) + **KPP (`КПП`)** (9) | **OGRNIP (`ОГРНИП`)** in EGRIP for sole proprietors (`ИП`) |
| **Ukraine** | **EDRPOU (`ЄДРПОУ`)** *(EDR / ЄДР)* | 8 | Same 8-digit EDRPOU *(RNOKPP 10-digit for individuals)* | Individual entrepreneurs (`ФОП`) registered in EDR |
| **Poland** | **KRS** *(National Court Register)* | 10 *(zero-padded)* | **NIP** (10 digits; `PL` + NIP for EU VAT) + **REGON** (9 or 14) | Sole traders (`JDG`) are **not** in KRS; search **CEIDG** via NIP/REGON |
| **Czechia** | **IČO** *(ARES / Commercial Register)* | 8 *(zero-padded)* | **DIČ** (`CZ` + IČO for legal entities) | Sole traders (`OSVČ`) appear in ARES / Trade Register (`RŽP`) |
| **Bulgaria** | **EIK (`ЕИК` / UIC)** *(Commercial Register)* | 9 *(13 for branches)* | `BG` + EIK if VAT-registered *(verify via EU VIES)* | Non-commercial entities/branches use separate **BULSTAT** register |
| **Serbia** | **Matični broj (`МБ` / MB)** *(APR)* | 8 | **PIB (`ПИБ`)** (9 digits; APR search requires MB, not PIB) | Sole proprietors (`preduzetnik`) searched in separate APR tab |

---

## 2. Common Legal Entity Suffixes

| Entity Type | Russian (`ru`) | Ukrainian (`uk`) | Polish (`pl`) | Czech (`cs`) | Bulgarian (`bg`) | Serbian (`sr`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **LLC (Multi-member)** | `ООО` | `ТОВ` | `Sp. z o.o.` | `s.r.o.` | `ООД` *(OOD)* | `d.o.o.` / `д.о.о.` |
| **Single-Member LLC** | `ООО` | `ТОВ` | `Sp. z o.o.` | `s.r.o.` | `ЕООД` *(EOOD)* | `d.o.o.` / `д.о.о.` |
| **Joint-Stock Co.** | `АО` / `ПАО` *(old: ЗАО/ОАО)* | `АТ` / `ПрАТ` / `ПАТ` | `S.A.` / `P.S.A.` | `a.s.` | `АД` / `ЕАД` | `a.d.` / `а.д.` |
| **Sole Proprietor** | `ИП` | `ФОП` | `JDG` *(in CEIDG)* | `OSVČ` | `ЕТ` *(ET)* | `PR` / `Preduzetnik` |
| **Limited Partnership** | `КТ` | `КТ` | `Sp. k.` / `Sp. j.` | `k.s.` / `v.o.s.` | `КД` / `СД` | `k.d.` / `o.d.` |

---

## 3. High-Value Registry Extract Vocabulary

Use this lookup table when scanning PDF corporate extracts (`Выписка`, `Витяг`, `Odpis`, `Výpis`, `Извод`):

| Concept | Russian | Ukrainian | Polish | Czech | Bulgarian | Serbian |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Director / CEO** | `Генеральный директор` | `Керівник` / `Директор` | `Prezes Zarządu` | `Jednatel` / `Předseda` | `Управител` | `Direktor` / `Заступник` |
| **Founder / Shareholder** | `Учредитель` / `Участник` | `Засновник` / `Учасник` | `Wspólnik` / `Akcjonariusz` | `Společník` / `Akcionář` | `Съдружник` / `Едноличен собственик` | `Član` / `Оснивач` |
| **Beneficial Owner (UBO)** | `Бенефициарный владелец` | `Кінцевий бенефіціарний власник` | `Beneficjent rzeczywisty` *(CRBR)* | `Skutečný majitel` *(ESM)* | `Действителен собственик` | `Stvarni vlasnik` |
| **Registered Seat** | `Юридический адрес` | `Місцезнаходження` | `Siedziba` | `Sídlo` | `Седалище и адрес` | `Sedište` / `Седиште` |
| **Authorized Capital** | `Уставный капитал` | `Статутний капітал` | `Kapitał zakładowy` | `Základní kapitál` | `Капитал` | `Osnovni kapital` |
| **Activity Code** | `ОКВЭД` *(OKVED)* | `КВЕД` *(KVED)* | `PKD` | `NACE` / `Předmět podnikání` | `КИД` *(KID)* | `Šifra delatnosti` |
| **Active / Operating** | `Действующая` | `Зареєстровано` | `Aktywny` | `Aktivní` | `Активен` | `Aktivan` / `Активан` |
| **Liquidation / Bankruptcy** | `Ликвидация` / `Банкротство` | `Припинення` / `Банкрутство` | `Likwidacja` / `Upadłość` | `V likvidaci` / `Insolvence` | `В ликвидация` / `Несъстоятелност` | `Likvidacija` / `Stečaj` |
| **Signing Authority** | `Право подписи` | `Підписант` *(check limits!)* | `Sposób reprezentacji` | `Způsob jednání` | `Начин на представляване` | `Ograničenja zastupnika` |

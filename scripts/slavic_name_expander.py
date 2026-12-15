#!/usr/bin/env python3
"""
Generate multi-script, transliteration, diacritic-folded, and gendered search
variants for Slavic personal names and entities.
Standard-library Python only; safe for offline OSINT query planning.

Usage:
  python scripts/slavic_name_expander.py "Алексей Ковалев"
  python scripts/slavic_name_expander.py "Łukasz Kowalski" --json
  python scripts/slavic_name_expander.py "Милош Петровић" --lang sr
"""

import argparse
import json
import unicodedata

BGN_RU = {
    "а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "е": "e", "ё": "yo",
    "ж": "zh", "з": "z", "и": "i", "й": "y", "к": "k", "л": "l", "м": "m",
    "н": "n", "о": "o", "п": "p", "р": "r", "с": "s", "т": "t", "у": "u",
    "ф": "f", "х": "kh", "ц": "ts", "ч": "ch", "ш": "sh", "щ": "shch",
    "ъ": "", "ы": "y", "ь": "", "э": "e", "ю": "yu", "я": "ya",
    # Ukrainian extras
    "є": "ye", "і": "i", "ї": "yi", "ґ": "g",
}

ICAO_RU = {
    **BGN_RU,
    "ё": "e", "й": "i", "ъ": "ie", "ю": "iu", "я": "ia",
}

UK_PASSPORT = {
    **BGN_RU,
    "г": "h", "и": "y", "й": "i", "ї": "i", "є": "ie", "ю": "iu", "я": "ia",
}

INFORMAL_RU = {
    **BGN_RU,
    "ё": "e", "х": "h", "щ": "sch", "й": "i",
}

SERBIAN_CYR_TO_LAT = {
    "а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "ђ": "đ", "е": "e",
    "ж": "ž", "з": "z", "и": "i", "ј": "j", "к": "k", "л": "l", "љ": "lj",
    "м": "m", "н": "n", "њ": "nj", "о": "o", "п": "p", "р": "r", "с": "s",
    "т": "t", "ћ": "ć", "у": "u", "ф": "f", "х": "h", "ц": "c", "ч": "č",
    "џ": "dž", "ш": "š",
}

SPECIAL_ASCII_FOLD = str.maketrans({
    "ł": "l", "Ł": "L",
    "đ": "d", "Đ": "D",
    "ø": "o", "Ø": "O",
})


def has_cyrillic(text: str) -> bool:
    return any("\u0400" <= ch <= "\u04ff" for ch in text)


def fold_ascii(text: str, dj_for_dstroke: bool = False) -> str:
    working = text
    if dj_for_dstroke:
        working = working.replace("đ", "dj").replace("Đ", "Dj")
    working = working.translate(SPECIAL_ASCII_FOLD)
    nfkd = unicodedata.normalize("NFKD", working)
    return "".join(ch for ch in nfkd if not unicodedata.combining(ch))


def transliterate(text: str, table: dict[str, str]) -> str:
    out_words: list[str] = []
    for word in text.split():
        buf: list[str] = []
        for idx, ch in enumerate(word):
            low = ch.lower()
            mapped = table.get(low, ch)
            if ch.isupper() and mapped:
                mapped = mapped[0].upper() + mapped[1:]
            # Handle Ukrainian initial є/й/ї/ю/я passport convention
            if table is UK_PASSPORT and idx == 0 and low in {"є", "й", "ї", "ю", "я"}:
                init_map = {"є": "ye", "й": "y", "ї": "yi", "ю": "yu", "я": "ya"}
                mapped = init_map[low]
                if ch.isupper():
                    mapped = mapped.capitalize()
            buf.append(mapped)
        out_words.append("".join(buf))
    return " ".join(out_words)


def generate_gender_surname_variants(full_name: str) -> list[str]:
    parts = full_name.split()
    if not parts:
        return []
    surname = parts[-1]
    prefix = " ".join(parts[:-1])
    low = surname.lower()
    swaps: list[str] = []

    rules = [
        # Cyrillic East/South
        ("ов", "ова"), ("ова", "ов"),
        ("ев", "ева"), ("ева", "ев"),
        ("ёв", "ёва"), ("ёва", "ёв"),
        ("ин", "ина"), ("ина", "ин"),
        ("ский", "ская"), ("ская", "ский"),
        ("цкий", "цкая"), ("цкая", "цкий"),
        # Latin Polish / Czech / Translit
        ("ski", "ska"), ("ska", "ski"),
        ("cki", "cka"), ("cka", "cki"),
        ("ov", "ova"), ("ova", "ov"),
        ("ev", "eva"), ("eva", "ev"),
        ("ý", "á"), ("á", "ý"),
    ]
    for src, dst in rules:
        if low.endswith(src) and len(surname) > len(src) + 1:
            candidate = surname[: -len(src)] + dst
            swaps.append(f"{prefix} {candidate}".strip() if prefix else candidate)
            break
    return swaps


def expand_name(name: str, lang: str = "auto") -> dict[str, object]:
    cleaned = " ".join(name.strip().split())
    variants: list[str] = []

    def add(val: str) -> None:
        v = " ".join(val.split())
        if v and v not in variants:
            variants.append(v)

    add(cleaned)

    if has_cyrillic(cleaned):
        # Fold ё <-> е
        if "ё" in cleaned.lower():
            add(cleaned.replace("ё", "е").replace("Ё", "Е"))
        if lang == "sr" or any(ch in cleaned.lower() for ch in "ђјљњћџ"):
            sr_lat = transliterate(cleaned, SERBIAN_CYR_TO_LAT)
            add(sr_lat)
            add(fold_ascii(sr_lat, dj_for_dstroke=False))
            add(fold_ascii(sr_lat, dj_for_dstroke=True))
        else:
            bgn = transliterate(cleaned, BGN_RU)
            icao = transliterate(cleaned, ICAO_RU)
            inf = transliterate(cleaned, INFORMAL_RU)
            add(bgn)
            add(icao)
            add(inf)
            # Common English-media swaps (-ey/-ei -> -ey/-y, ks -> x)
            if "ks" in bgn.lower():
                add(bgn.replace("ks", "x").replace("Ks", "X"))
            if "iy" in bgn:
                add(bgn.replace("iy", "y"))
            if lang == "uk" or any(ch in cleaned.lower() for ch in "єіїґ"):
                add(transliterate(cleaned, UK_PASSPORT))
    else:
        add(fold_ascii(cleaned, dj_for_dstroke=False))
        if "đ" in cleaned.lower():
            add(fold_ascii(cleaned, dj_for_dstroke=True))

    surname_swaps: list[str] = []
    for base in list(variants[:3]):
        for s in generate_gender_surname_variants(base):
            if s not in surname_swaps and s not in variants:
                surname_swaps.append(s)

    dork = "(" + " OR ".join(f'"{v}"' for v in variants) + ")"
    return {
        "input": cleaned,
        "variants": variants,
        "gendered_surname_pivots": surname_swaps,
        "boolean_dork": dork,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Expand Slavic names into multi-script and translit search variants.")
    parser.add_argument("name", help="Target name or entity string (Cyrillic or Latin).")
    parser.add_argument("--lang", choices=["auto", "ru", "uk", "pl", "cs", "bg", "sr"], default="auto")
    parser.add_argument("--json", action="store_true", help="Output structured JSON.")
    args = parser.parse_args()

    result = expand_name(args.name, lang=args.lang)
    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print(f"Input: {result['input']}\n")
        print("Search Variants:")
        for v in result["variants"]:
            print(f"  - {v}")
        if result["gendered_surname_pivots"]:
            print("\nRelated Gendered Surname Pivots (family/co-owner checks):")
            for s in result["gendered_surname_pivots"]:
                print(f"  - {s}")
        print(f"\nBoolean Dork:\n  {result['boolean_dork']}")


if __name__ == "__main__":
    main()

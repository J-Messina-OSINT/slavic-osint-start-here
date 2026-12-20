#!/usr/bin/env python3
"""
Generate multi-script, transliteration, diacritic-folded, and gendered search
variants for Slavic personal names and entities.
Standard-library Python only; safe for offline OSINT query planning.

Supports RU (BGN/PCGN, ICAO, informal), UK (National 2010 incl. зг -> zgh),
BG (Streamlined 2009 incl. word-final -ия -> -ia), SR (bidirectional Cyrillic
and Latin with digraphs dž/lj/nj), plus PL/CS Latin diacritic folding and
standalone opposite-gender surname pivots.

Usage:
  python scripts/slavic_name_expander.py "Алексей Ковалев"
  python scripts/slavic_name_expander.py "Łukasz Kowalski" --json
  python scripts/slavic_name_expander.py "Милош Петровић" --lang sr
  python scripts/slavic_name_expander.py "Георги Вълканов" --lang bg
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

BG_STREAMLINED = {
    "а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "е": "e",
    "ж": "zh", "з": "z", "и": "i", "й": "y", "к": "k", "л": "l", "м": "m",
    "н": "n", "о": "o", "п": "p", "р": "r", "с": "s", "т": "t", "у": "u",
    "ф": "f", "х": "h", "ц": "ts", "ч": "ch", "ш": "sh", "щ": "sht",
    "ъ": "a", "ь": "y", "ю": "yu", "я": "ya",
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

SERBIAN_LAT_DIGRAPHS = {
    "dž": "џ",
    "lj": "љ",
    "nj": "њ",
}

SERBIAN_LAT_TO_CYR = {
    "a": "а", "b": "б", "v": "в", "g": "г", "d": "д", "đ": "ђ", "e": "е",
    "ž": "ж", "z": "з", "i": "и", "j": "ј", "k": "к", "l": "л", "m": "м",
    "n": "н", "o": "о", "p": "п", "r": "р", "s": "с", "t": "т", "ć": "ћ",
    "u": "у", "f": "ф", "h": "х", "c": "ц", "č": "ч", "š": "ш",
}

RU_VOWELS_AND_SIGNS = set("аеёиоуыэюяъь")

SPECIAL_ASCII_FOLD = str.maketrans({
    "ł": "l", "Ł": "L",
    "đ": "d", "Đ": "D",
    "ø": "o", "Ø": "O",
})


def has_cyrillic(text: str) -> bool:
    """Return True if text contains any Cyrillic code points."""
    return any("\u0400" <= ch <= "\u04ff" for ch in text)


def fold_ascii(text: str, dj_for_dstroke: bool = False) -> str:
    """Strip diacritics and fold Slavic special Latin letters to ASCII."""
    working = text
    if dj_for_dstroke:
        working = working.replace("đ", "dj").replace("Đ", "Dj")
    working = working.translate(SPECIAL_ASCII_FOLD)
    nfkd = unicodedata.normalize("NFKD", working)
    return "".join(ch for ch in nfkd if not unicodedata.combining(ch))


def _apply_case(mapped: str, source_char: str, word_upper: bool) -> str:
    if not mapped:
        return mapped
    if word_upper:
        return mapped.upper()
    if source_char.isupper():
        return mapped[0].upper() + mapped[1:]
    return mapped


def transliterate(text: str, table: dict[str, str], *, bgn_ye: bool = False) -> str:
    """Transliterate Cyrillic text according to the specified standard table."""
    out_words: list[str] = []
    for word in text.split():
        buf: list[str] = []
        word_upper = word.isupper() and len(word) > 1
        idx = 0
        length = len(word)
        while idx < length:
            ch = word[idx]
            low = ch.lower()

            # Ukrainian National 2010: зг -> zgh
            if table is UK_PASSPORT and idx + 1 < length and word[idx : idx + 2].lower() == "зг":
                buf.append(_apply_case("zgh", ch, word_upper))
                idx += 2
                continue

            # Bulgarian Streamlined 2009: word-final -ия -> -ia
            if table is BG_STREAMLINED and idx == length - 2 and word[idx:].lower() == "ия":
                buf.append(_apply_case("ia", ch, word_upper))
                idx += 2
                continue

            # Optional BGN/PCGN Russian context-aware е -> ye (initial or post-vowel/sign)
            if bgn_ye and table is BGN_RU and low == "е":
                prev_low = word[idx - 1].lower() if idx > 0 else ""
                if idx == 0 or prev_low in RU_VOWELS_AND_SIGNS:
                    buf.append(_apply_case("ye", ch, word_upper))
                    idx += 1
                    continue

            # Ukrainian initial є/й/ї/ю/я passport convention
            if table is UK_PASSPORT and idx == 0 and low in {"є", "й", "ї", "ю", "я"}:
                init_map = {"є": "ye", "й": "y", "ї": "yi", "ю": "yu", "я": "ya"}
                buf.append(_apply_case(init_map[low], ch, word_upper))
                idx += 1
                continue

            mapped = table.get(low, ch)
            buf.append(_apply_case(mapped, ch, word_upper))
            idx += 1
        out_words.append("".join(buf))
    return " ".join(out_words)


def serbian_latin_to_cyrillic(text: str) -> str:
    """Convert Serbian Gai's Latin (including dž, lj, nj digraphs) to Cyrillic."""
    out_words: list[str] = []
    for word in text.split():
        buf: list[str] = []
        word_upper = word.isupper() and len(word) > 1
        idx = 0
        length = len(word)
        while idx < length:
            if idx + 1 < length:
                pair = word[idx : idx + 2].lower()
                if pair in SERBIAN_LAT_DIGRAPHS:
                    buf.append(_apply_case(SERBIAN_LAT_DIGRAPHS[pair], word[idx], word_upper))
                    idx += 2
                    continue
            ch = word[idx]
            mapped = SERBIAN_LAT_TO_CYR.get(ch.lower(), ch)
            buf.append(_apply_case(mapped, ch, word_upper))
            idx += 1
        out_words.append("".join(buf))
    return " ".join(out_words)


def generate_gender_surname_variants(full_name: str, lang: str = "auto") -> list[str]:
    """Emit standalone opposite-gender surname pivots for family/co-owner checks."""
    parts = full_name.split()
    if not parts:
        return []
    surname = parts[-1]
    low = surname.lower()
    is_all_upper = surname.isupper() and len(surname) > 1
    swaps: list[str] = []

    rules = [
        # Cyrillic East / South
        ("ский", "ская"), ("ская", "ский"),
        ("цкий", "цкая"), ("цкая", "цкий"),
        ("ов", "ова"), ("ова", "ов"),
        ("ев", "ева"), ("ева", "ев"),
        ("ёв", "ёва"), ("ёва", "ёв"),
        ("ин", "ина"), ("ина", "ин"),
        # Latin East / West Slavic
        ("skiy", "skaya"), ("skaya", "skiy"),
        ("tskiy", "tskaya"), ("tskaya", "tskiy"),
        ("dzki", "dzka"), ("dzka", "dzki"),
        ("ski", "ska"), ("ska", "ski"),
        ("cki", "cka"), ("cka", "cki"),
        ("ová", ""),
        ("ov", "ova"), ("ova", "ov"),
        ("ev", "eva"), ("eva", "ev"),
        ("in", "ina"), ("ina", "in"),
        ("ý", "á"), ("á", "ý"),
    ]
    matched = False
    for src, dst in rules:
        if low.endswith(src) and len(surname) > len(src) + 1:
            suffix = dst.upper() if is_all_upper else dst
            candidate = surname[: -len(src)] + suffix
            if candidate and candidate not in swaps:
                swaps.append(candidate)
            matched = True
            break

    # Czech consonant-stem or -a masculine surname -> -ová feminine form
    if not matched and lang == "cs" and not has_cyrillic(surname) and len(surname) > 2:
        stem = surname[:-1] if low.endswith("a") else surname
        suffix = "OVÁ" if is_all_upper else "ová"
        swaps.append(stem + suffix)

    return swaps


def expand_name(name: str, lang: str = "auto") -> dict[str, object]:
    """Expand a Slavic name into multi-script variants, gendered surname pivots, and a dork."""
    cleaned = " ".join(name.strip().split())
    variants: list[str] = []

    def add(val: str) -> None:
        v = " ".join(val.split())
        if v and v not in variants:
            variants.append(v)

    add(cleaned)

    if has_cyrillic(cleaned):
        if "ё" in cleaned.lower():
            add(cleaned.replace("ё", "е").replace("Ё", "Е"))
        if lang == "sr" or any(ch in cleaned.lower() for ch in "ђјљњћџ"):
            sr_lat = transliterate(cleaned, SERBIAN_CYR_TO_LAT)
            add(sr_lat)
            add(fold_ascii(sr_lat, dj_for_dstroke=False))
            add(fold_ascii(sr_lat, dj_for_dstroke=True))
        elif lang == "bg":
            add(transliterate(cleaned, BG_STREAMLINED))
            add(transliterate(cleaned, BGN_RU))
        else:
            bgn = transliterate(cleaned, BGN_RU)
            bgn_ye = transliterate(cleaned, BGN_RU, bgn_ye=True)
            icao = transliterate(cleaned, ICAO_RU)
            inf = transliterate(cleaned, INFORMAL_RU)
            add(bgn)
            add(bgn_ye)
            add(icao)
            add(inf)
            # Common English-media swaps (ks -> x across BGN/ICAO, iy -> y)
            for form in (bgn, icao):
                if "ks" in form.lower():
                    add(form.replace("ks", "x").replace("Ks", "X").replace("KS", "X"))
            if "iy" in bgn:
                add(bgn.replace("iy", "y"))
            if lang == "uk" or any(ch in cleaned.lower() for ch in "єіїґ"):
                add(transliterate(cleaned, UK_PASSPORT))
    else:
        if lang == "sr":
            add(serbian_latin_to_cyrillic(cleaned))
        add(fold_ascii(cleaned, dj_for_dstroke=False))
        if "đ" in cleaned.lower():
            add(fold_ascii(cleaned, dj_for_dstroke=True))

    surname_swaps: list[str] = []
    for base in list(variants):
        for s in generate_gender_surname_variants(base, lang=lang):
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

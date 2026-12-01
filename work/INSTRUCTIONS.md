# Translation brief: Warcraft III map "疾风拂晓 / Akatsuki Defense" (Naruto-themed hero defense, some Bleach crossover)

You translate Simplified Chinese game strings into **English (en)** and **Vietnamese (vi)**.
Players are Naruto fans; use the terms fans know (romanized Japanese names, Rasengan, Chidori, Susanoo, Jinchuriki, Hokage...).
Vietnamese: natural Vietnamese game-tooltip style with full diacritics, Naruto fan conventions (Hỏa Độn, Thủy Độn, Nhẫn thuật, Vĩ thú, Phân thân,
Japanese names in Japanese order e.g. "Uchiha Sasuke"; jutsu proper names like Rasengan/Chidori/Amaterasu stay romanized).

## Input
A JSONL file. Each line: `{"id": n, "cn": "<segment>", "ctx": "<where it is used>", "full": "<optional: the whole original string it came from, for context only>"}`
ctx values: Name = unit/ability/item name, Tip = button title, Ubertip/Researchubertip = tooltip body, Propernames = hero title,
Bufftip/Buffubertip = buff name/description, EditorSuffix/EditorName = editor-only label, str = script text (chat messages, floating text, quests), DestName = destructible name.

## Output
Write a JSONL file (path given in your task), one line per input line, same ids, every id present:
`{"id": n, "en": "...", "vi": "..."}`
Write it with a Python script (json.dumps(..., ensure_ascii=False)) so it is valid JSON. Then run the validator given in your task and fix every reported problem until it prints OK.

## Hard rules (the map breaks otherwise)
1. Keep every placeholder `{0}`, `{1}`... exactly; each must appear in en and vi the same number of times as in cn. They stand for numbers. Reorder freely for grammar.
2. Keep every colour code `|cffXXXXXX` / `|cXXXXXXXX` (any case) and `|r` / `|R`, same count, wrapped around the equivalent words.
3. Never output double quotes `"` or backslashes `\`. Use single quotes ' if needed. Avoid curly quotes and special symbols; Chinese 「」『』【】 become ' ' or [ ].
4. No Chinese characters left in the output. Convert Chinese punctuation: ，→ ,  。→ .  ：→ :  （）→ ()  ！→ !  、→ ,  ～→ ~  …… → ...
5. Keep leading/trailing ASCII symbols such as `(`, `)`, `-`, `[`, `]`, `+`, `:` where they are, since segments can be pieces of a longer string.
6. Keep hotkey markers like `(|cffffcc00Q|r)` unchanged.
7. Keep the text compact (tooltips are space-limited); Vietnamese can be terse game-style. Do not add explanations.
8. Player IDs / nicknames / QQ numbers / URLs: keep as-is (transliterate nothing). Pure gibberish or editor junk: transliterate or translate literally.
9. `等级 {0}` = `Level {0}` / `Cấp {0}`.

## Consistency
Use the glossary file given in your task for every term it covers, exactly. Hero attributes: 体 = Body / Thể, 技 = Tech / Kỹ, 术 = Jutsu / Thuật (when standalone or in formulas like `体+技`); 技能 = skill / kỹ năng.
"X之术" = "X Jutsu" (vi "X Chi Thuật" only for established names, otherwise "Thuật X" or the romanized name).
For names not in the glossary, use the official English Naruto name if one exists (e.g. 豪火球之术 = Fire Release: Great Fireball Jutsu), else a faithful short translation.
Release prefixes like 火遁. / 火遁· / 火遁： → "Fire Release: ..." / "Hỏa Độn: ...".

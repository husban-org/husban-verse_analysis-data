# Lexicon: Surah Al-Fatiha, ayahs 1:1–1:7

File: `fatiha-1-1-7.json` (schema_version 1.0, status `editorial_draft`)

Covers all 29 word tokens of ayahs 1:1–1:7 (Basmala included in 1:1). Each entry's
`ref`, `word_index` and `token_ar` are checked against the `words` array of
`data/surahs/001.json`. Linguistic evidence from the Quran text only; no hadith or tafsir.

## Entry fields

| Field | Meaning |
|---|---|
| `ref` | Ayah reference, `"surah:ayah"`. |
| `word_index` | 1-based position of the token within its ayah. |
| `token_ar` | The Arabic token, copied exactly from `words[].arabic`. |
| `lemma_ar` | Dictionary form. Clitics are shown with `+` (e.g. `لِ + الله`, `وَ` + `إيّاك`). |
| `root_ar_or_null` | Triliteral root where one applies; `null` for particles and pronouns. |
| `pos_bn` | Part of speech in Bengali grammar terms (ইসম, ফি‘ল, হরফ, সর্বনাম…). |
| `morphology_bn` | Prefixes, suffixes, attached pronouns, case and number. |
| `contextual_meaning_bn` | Bengali meaning in this ayah. |
| `contextual_reasoning_bn` | Why this meaning fits (grammar and context). Notes same-form lemmas where relevant. |
| `alternative_meanings_bn` | Other possible Bengali renderings. |
| `dictionary` | Almaany lookup record (below). |

### `dictionary` object

| Key | Meaning |
|---|---|
| `name` | Always `"Almaany"`. |
| `url` | `https://www.almaany.com/ar/dict/ar-en/{URL-encoded lookup_term}/`. |
| `lookup_term` | The term looked up (the lemma, or the particle/pronoun form for non-nominal tokens). |
| `verification_status` | `"verified"` only if the page was fetched and read; otherwise `"unverified"`. |
| `verified_senses_bn` | Bengali summary of senses actually read on the page. Empty when unverified. |
| `checked_at` | Date of the lookup attempt (`2026-12-27`). |
| `verification_note` | Reason for an unverified status (present on unverified entries). |

## Verification count

- Entries (tokens): 29
- `verified`: **0**
- `unverified`: **29**
- Distinct Almaany URLs: 24 (one per lookup term; repeated lemmas reuse the same URL)

On 2026-12-27 every Almaany URL failed with webfetch (`Unable to fetch`), including a retry
and the site's root URL. A shell `curl` to `https://www.almaany.com/` returned HTTP 403 while
`https://example.com/` returned 200, which suggests the site refuses automated requests.
No Almaany sense is therefore recorded. All `contextual_meaning_bn` and `alternative_meanings_bn`
values are editorial readings from grammar and context, not Almaany-backed.

## Unverified lookup terms

`اسم`, `الله`, `رحمن`, `رحيم`, `حمد`, `ل`, `رب`, `عالم`, `مالك`, `يوم`, `دين`, `إياك`,
`عبد`, `استعان`, `هدى`, `صراط`, `مستقيم`, `الذي`, `أنعم`, `على`, `غير`, `مغضوب`, `لا`, `ضال`.

## Same-form, different-lemma notes

- `لِ` (1:2) is a lam of ownership/benefit, not an imperative lam; no root.
- `عالَم` (1:2, fatha on lam = "worlds") is not `عالِم` (kasra = "knower").
- `دِين` (1:4, kasra on dal = religion/judgement) is not `دَيْن` (fatha = debt).
- `مَالِك` (1:4) is not `مَلِك` (king), a reading noted in some recitations only (not checked here).
- `صِرَاط` may be read with `س` in some recitations; the spelling here is `ص`.
- `هَدَى` (form I, used here) is not `أَهْدَى` (form IV).

## Word 1:7-1 (`صِرَٰطَ`): resolved

`data/surahs/001.json` now uses the canonical reader gloss `(সেই) পথে`, the same text the app shows. The lexicon keeps the fuller reading `সেই পথ, যাদের পথ` as the contextual meaning, with the reader gloss stated as the short form in `contextual_reasoning_bn`. The canonical file `quran/60d0194731042b0b/1.json` was not changed.

## Almaany যাচাইয়ের চেষ্টা (2026-12-27)

- webfetch ও curl: `almaany.com` থেকে HTTP 403 এসেছে।
- ব্রাউজার (playwright): একটি এন্ট্রি (`দীন`) খোলার চেষ্টায় Cloudflare-এর bot-verification পাতা এসেছে ("Performing security verification")।
- এই বাধা এড়ানোর কোনো চেষ্টা করা হয়নি। অতএব কোনো এন্ট্রি `verified` হয়নি; সব ২৯টি এখনো `unverified`।
- robots.txt: `almaany.com` `Allow: /`, তবে `ai-train=no`। এই ডেটাসেট কোনো AI মডেল প্রশিক্ষণে ব্যবহৃত হয় না।

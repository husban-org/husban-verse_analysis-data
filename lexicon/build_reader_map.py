"""Build the word-to-lemma map that the Quran reader app itself uses.

The reader stores every word as a token "SIG.LEM" (base 36) in the surah file's "g" list.
SIG indexes Q_SIGS (tag, stem features, prefixes, suffixes) and LEM indexes Q_LEMS
(lemma, tag, root index, occurrence count). Q_ROOTS holds the root and its count.
These three tables live in the app's assets/app.js, so this script reads them from there.

Input : <app repo>/assets/app.js and <app repo>/quran/60d0194731042b0b/N.json
Output: lexicon/reader/words/NNN.json   per surah, per ayah, per word
        lexicon/reader/lemmas.json      one entry per reader lemma, with the Almaany link
        lexicon/reader/checks.json      counts and consistency checks

Standard library only. Run:  python3 -I lexicon/build_reader_map.py <app repo path>
The lemma text is written without harakat, using the same normalisation as the app's arNorm,
so the Almaany link matches the one the app builds. Meanings are not added; status stays "unverified".
"""
import collections
import json
import pathlib
import re
import sys
import urllib.parse

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "reader"


def arnorm(s):
    s = re.sub(r"[\u064B-\u065F\u0670\u06D6-\u06ED\u0640]", "", str(s))
    s = re.sub(r"[\u0622\u0623\u0625\u0671]", "\u0627", s)
    s = s.replace("\u0649", "\u064A").replace("\u0629", "\u0647")
    return re.sub(r"\s+", " ", s).strip()


def almaany(lemma):
    return "https://www.almaany.com/en/dict/ar-en/" + urllib.parse.quote(lemma) + "/"


def app_table(js, name):
    m = re.search(r"const " + name + r" = (\[.*?\]);\s*\n", js, re.S)
    if not m:
        raise SystemExit(f"table {name} not found in app.js")
    return json.loads(m.group(1))


def main(app_repo):
    app = pathlib.Path(app_repo)
    js = (app / "assets" / "app.js").read_text(encoding="utf-8")
    q_lems = app_table(js, "Q_LEMS")
    q_roots = app_table(js, "Q_ROOTS")
    q_sigs = app_table(js, "Q_SIGS")
    quran = app / "quran" / "60d0194731042b0b"
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "words").mkdir(exist_ok=True)

    used = collections.Counter()
    tokens_total = 0
    mismatch = []
    for surah in range(1, 115):
        data = json.loads((quran / f"{surah}.json").read_text(encoding="utf-8"))
        ayahs = {}
        for ayah_no, tokens in enumerate(data["g"], 1):
            words = tokens.split()
            if len(words) != len(data["w"][ayah_no - 1]) // 2:
                mismatch.append(f"{surah}:{ayah_no}")
            rows = []
            for i, tok in enumerate(words, 1):
                sig_s, lem_s = tok.split(".")
                sig = q_sigs[int(sig_s, 36)]
                li = int(lem_s, 36)
                lemma_v, tag, root_i, _count = q_lems[li][:4]
                used[li] += 1
                tokens_total += 1
                root = q_roots[root_i][0] if root_i >= 0 else None
                rows.append({
                    "i": i,
                    "tag": sig.split("~")[0],
                    "lemma": arnorm(lemma_v),
                    "root": arnorm(root) if root else None,
                })
            ayahs[str(ayah_no)] = rows
        (OUT / "words" / f"{surah:03d}.json").write_text(
            json.dumps({"surah": surah, "source": "app quran data (g, Q_LEMS, Q_ROOTS, Q_SIGS)",
                        "ayahs": ayahs}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    lemma_rows = []
    count_mismatch = []
    for li, (lemma_v, tag, root_i, count, *_rest) in enumerate(q_lems):
        lemma = arnorm(lemma_v)
        if used[li] != count:
            count_mismatch.append([li, lemma_v, count, used[li]])
        lemma_rows.append({
            "lemma": lemma,
            "lemma_vocalised": lemma_v,
            "tag": tag,
            "root": arnorm(q_roots[root_i][0]) if root_i >= 0 else None,
            "count": used[li],
            "almaany": almaany(lemma),
            "meaning_bn": None,
            "status": "unverified",
        })
    lemma_rows.sort(key=lambda r: -r["count"])
    (OUT / "lemmas.json").write_text(json.dumps(
        {"source": "app quran data", "count": len(lemma_rows), "lemmas": lemma_rows},
        ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    checks = {
        "tokens": tokens_total,
        "ayah_word_count_mismatch": mismatch,
        "lemma_table_rows": len(q_lems),
        "lemma_count_mismatch": len(count_mismatch),
        "lemma_count_mismatch_examples": count_mismatch[:20],
    }
    (OUT / "checks.json").write_text(json.dumps(checks, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in checks.items() if not isinstance(v, list)}, ensure_ascii=False))
    print("ayah mismatches", len(mismatch), "lemma count mismatches", len(count_mismatch))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "/tmp/opencode/husban-cache-fix")

"""Build the word-level lemma and root lexicon for the Quran reader word list.

Input:  lexicon/qac/quranic-corpus-morphology-0.4.txt  (Quranic Arabic Corpus, GNU GPL)
        husban Quran data: quran/60d0194731042b0b/N.json (word list, pairs of [arabic, gloss])
Output: lexicon/words/NNN.json     per surah, per ayah, per word
        lexicon/lemmas.json        one entry per unique lemma, with the Almaany search link

Only standard library is used. Run with:  python3 -I lexicon/build_qac_lexicon.py <husban-private repo path>

Meanings are not added here. The meaning field stays empty and the status stays "unverified".
"""
import collections
import json
import pathlib
import sys
import urllib.parse

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from bw import bw_to_ar, skeleton_ar  # noqa: E402

ALMAANY = "https://www.almaany.com/en/dict/ar-en/"
QAC = HERE / "qac" / "quranic-corpus-morphology-0.4.txt"


def parse_qac():
    words = collections.defaultdict(lambda: collections.defaultdict(list))
    for line in QAC.read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#") or line.startswith("LOCATION"):
            continue
        loc, form, tag, feat = line.split("\t")
        surah, ayah, word, seg = map(int, loc.strip("()").split(":"))
        words[(surah, ayah)][word].append({"form": form, "tag": tag, "features": feat})
    return words


def stem_info(segments):
    """Lemma, root and part of speech come from the STEM segment, if there is one."""
    stem = next((s for s in segments if "STEM" in s["features"].split("|")), None)
    use = stem or (segments[-1] if segments else None)
    if use is None:
        return None
    fields = {}
    for part in use["features"].split("|"):
        if ":" in part:
            key, value = part.split(":", 1)
            fields[key] = value
    lem_bw = fields.get("LEM")
    root_bw = fields.get("ROOT")
    pos = fields.get("POS") or use["tag"]
    return {
        "pos": pos,
        "lemma_bw": lem_bw,
        "lemma_ar": bw_to_ar(lem_bw) if lem_bw else None,
        "root_bw": root_bw,
        "root_ar": bw_to_ar(root_bw) if root_bw and root_bw != "?" else None,
    }


def almaany_url(lemma_ar):
    return ALMAANY + urllib.parse.quote(lemma_ar) + "/"


def main(husban_repo):
    qac = parse_qac()
    quran = pathlib.Path(husban_repo) / "quran" / "60d0194731042b0b"
    out_words = HERE / "words"
    out_words.mkdir(exist_ok=True)
    lemmas = {}
    checked = 0
    mismatched = []
    total = 0
    with_lemma = 0
    for surah in range(1, 115):
        data = json.loads((quran / f"{surah}.json").read_text(encoding="utf-8"))
        surah_out = {"surah": surah, "source": "qac-morphology-0.4", "ayahs": {}}
        for ayah_no, entry in enumerate(data["w"], 1):
            arabic_words = entry[::2]
            qac_words = qac[(surah, ayah_no)]
            if len(arabic_words) != len(qac_words):
                raise SystemExit(f"word count mismatch at {surah}:{ayah_no}")
            rows = []
            for i, arabic in enumerate(arabic_words, 1):
                segments = qac_words[i]
                joined = "".join(s["form"] for s in segments)
                checked += 1
                if skeleton_ar(arabic) != skeleton_ar(bw_to_ar(joined)):
                    mismatched.append(f"{surah}:{ayah_no}:{i}")
                info = stem_info(segments) or {"pos": None, "lemma_bw": None, "lemma_ar": None,
                                              "root_bw": None, "root_ar": None}
                total += 1
                row = {"i": i, "pos": info["pos"], "lemma": info["lemma_ar"], "root": info["root_ar"]}
                if info["lemma_ar"]:
                    with_lemma += 1
                    key = info["lemma_ar"]
                    rec = lemmas.setdefault(key, {
                        "lemma": key, "lemma_bw": info["lemma_bw"], "pos": info["pos"],
                        "roots": [], "count": 0, "almaany": almaany_url(key),
                        "meaning_bn": None, "status": "unverified",
                    })
                    rec["count"] += 1
                    if info["root_ar"] and info["root_ar"] not in rec["roots"]:
                        rec["roots"].append(info["root_ar"])
                rows.append(row)
            surah_out["ayahs"][str(ayah_no)] = rows
        (out_words / f"{surah:03d}.json").write_text(
            json.dumps(surah_out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (HERE / "lemmas.json").write_text(
        json.dumps({"source": "qac-morphology-0.4", "count": len(lemmas),
                    "lemmas": sorted(lemmas.values(), key=lambda r: -r["count"])},
                   ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    # Spelling differences between the two texts are recorded for human review, not hidden.
    (HERE / "checks.json").write_text(json.dumps({
        "words": total, "with_lemma": with_lemma, "unique_lemmas": len(lemmas),
        "skeleton_checked": checked, "skeleton_mismatch": mismatched,
        "note": "skeleton_mismatch lists words where the QAC spelling differs from the Husban spelling "
                "after removing diacritics. Word counts match in every ayah, so the position mapping holds.",
    }, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"words {total}, with lemma {with_lemma}, unique lemmas {len(lemmas)}")
    print(f"skeleton checked {checked}, spelling differences {len(mismatched)} {mismatched}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "/home/shaan/Projects/husban-private")

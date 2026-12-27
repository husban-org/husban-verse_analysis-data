# husban-verse_analysis-data

Husban Quran-only Tadabbur: প্রতি আয়াতের বিশ্লেষণ (M01–M08), গবেষণা রেকর্ড, শব্দ-অভিধান রেকর্ড ও প্রমাণের span।

**বর্তমান অবস্থা:** editorial draft। সূরা ১ (আল-ফাতিহা), আয়াত ১:১–১:৭। কোনো কনটেন্ট অনুমোদিত বা যাচাইকৃত নয়। বিস্তারিত অবস্থা ও খোলা সমস্যা `MASTER_PROMPT.md`-এ আছে।

## কোন নথি কী

| ফাইল | কাজ |
|---|---|
| `MASTER_PROMPT.md` | **মূল brief (v3.1 Final)।** নতুন সূরা বা আয়াত তৈরির নিয়ম, schema, workflow, খোলা সমস্যা। এটিই প্রযোজ্য |
| `manifest.json` | Dataset version, source, counts |
| `validate.py` | Structure, reference, reverse-index ও evidence যাচাই |
| `INTEGRATION_HANDOFF.md`, `EDITORIAL_REVIEW.md` | পুরোনো নোট। `MASTER_PROMPT.md`-এর সঙ্গে না মিললে `MASTER_PROMPT.md` প্রযোজ্য |
| `integration.mjs`, `staging.mjs`, `preview.html`, `staging.html` | পুরোনো integration প্রোটোটাইপ। Husban app এখন নিজের `#/analysis/{সূরা}/{আয়াত}` route ব্যবহার করে |

## Data

- `data/surahs/001.json`: সূরা ১-এর ৭টি আয়াত, শব্দ, মডিউল।
- `data/research/001/`: ৪৩টি গবেষণা রেকর্ড।
- `data/lexicon/fatiha-1-1-7.json`: ২৯টি token-এর অভিধান রেকর্ড। যাচাই হয়নি (Almaany বট-সুরক্ষায় আটকে)।
- `data/evidence/selected-spans.json`: আরবি প্রমাণের word span।
- `data/index/`: গবেষণার registry, reverse index, counts।

## যাচাই

```bash
python3 -I validate.py
python3 -I validate.py /path/to/husban-private   # canonical source মিলিয়ে দেখে
```

বর্তমানে প্রথম কমান্ড পাস। দ্বিতীয়টি ১:৭-এর একটি gloss-এ ব্যর্থ। কারণ `MASTER_PROMPT.md` অংশ ১৪-তে আছে।

## মূল অ্যাপের সঙ্গে সংযোগ

Husban app-এ "পূর্ণ বিশ্লেষণ" পেজ ready আয়াতে সব host-এ দেখা যায়। এই data `tools/build_tadabbur_preview.py` দিয়ে app repo-র `tadabbur/` ফোল্ডারে কপি হয় এবং সেখান থেকে commit হয়। বিস্তারিত `MASTER_PROMPT.md`-এর ৮ ও ৯.৩ অংশে।

## Publication

- Quran-only religious evidence। হাদিস, তাফসির, বাহ্যিক শানে নুযুল, ধর্মীয় ব্যক্তির মতামত ব্যবহার হয় না।
- `editorial_draft` থেকে কোনো status স্বয়ংক্রিয়ভাবে বদলায় না। মানুষের review ও অনুমোদন আলাদা রেকর্ডে হবে।
- সূরা ফাতিহা ২৭ ডিসেম্বর ২০২৬-এ মালিকের নির্দেশে live অ্যাপে প্রকাশের জন্য প্রস্তুত। তবে lexicon এখনো unverified, এবং `status` ফিল্ড `editorial_draft`-ই থাকে।
- পরবর্তী প্রতিটি push বা live deploy-এর জন্য আলাদা অনুমতি নিতে হবে।

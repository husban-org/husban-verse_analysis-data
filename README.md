# husban-verse_analysis-data

# Husban Quran-Only Tadabbur — Extended Dataset v0.1.3

সম্পাদকীয় খসড়া। সূরা আল-ফাতিহার সাতটি আয়াত, আটটি মডিউল, ৪৩টি pre-generated গবেষণা উত্তর। মূল Husban সাইটে কোনো পরিবর্তন করা হয়নি। প্রথম চারটি আয়াত আগের চ্যাটের বিষয়গুলোর পুনর্গঠিত সংস্করণ; আগের দীর্ঘ উত্তর হুবহু প্রতিলিপি নয়। শেষ তিনটির বিশ্লেষণ নতুন ও বিস্তৃত।

## দেখার উপায়

`preview.html` ব্রাউজারে খুলুন। এটি self-contained; স্থানীয় ফাইল হিসেবে চলবে, কোনো AI বা server লাগে না। গবেষণার প্রশ্নে চাপ দিলে `<details>` খুলবে। সব উত্তর pre-generated। `AL_FATIHA_COMPLETE.md` হলো পাঠযোগ্য সম্পূর্ণ Markdown।

## ডেটা কাঠামো

- `manifest.json`: schema version, dataset revision, coverage, source provenance, review status।
- `data/surahs/001.json`: ৭টি আয়াত, আরবি, IF বাংলা, word-by-word এবং M01–M08। ভবিষ্যতে 002.json ইত্যাদি যোগ করুন।
- `data/research/001/*.json`: এক গবেষণা = এক স্থায়ী ID = এক পূর্ণ উত্তর। `sections`-এ উত্তর, `refs`-এ canonical ID, `evidence_refs`-এ নির্বাচিত আরবি word-span।
- `data/index/research.json`: ID থেকে file path, question ও source refs।
- `data/index/by-ayah.json`: মূল ও সংশ্লিষ্ট যেকোনো canonical আয়াত থেকে গবেষণা এবং মডিউলের reverse lookup। `relation: cited` মানে উল্লেখ বা প্রাসঙ্গিক সংযোগ, exact phrase match নয়।
- `data/index/canonical-counts.json`: ১১৪ সূরার reference bounds।
- `data/evidence/selected-spans.json`: ১-ভিত্তিক inclusive word span ও মূল উৎসের আরবি।
- `integration.mjs`: read-only JS adapter, default-এ draft লুকায়।
- `validate.py`: structure, reference, reverse link, module, research ও evidence integrity checks।

## মূল অ্যাপের সঙ্গে সংযোগ

১. নতুন repository থেকে অনুমোদিত release-এর data/ ও manifest.json build-time-এ মূল Husban-এর আলাদা static directory-তে copy করুন (যেমন `tadabbur-data/`)। private GitHub token browser-এ প্রকাশ করবেন না। Public static site হলে private repo থেকে অনুমোদিত subset CI/build-time-এ copy করুন।
২. app.js-এর existing reader ও study-sheet-এ add-only feature flag ব্যবহার করুন। প্রাথমিকভাবে draft preview শুধু local/admin পরিবেশে। মূল Quran database, study.json, qtopics, পুরোনো feature বা routing বদলাবেন না।
৩. `integration.mjs` import করে `client.getAyah('1:5')`, `client.researchSummaries('4:69')` ও `client.getResearch(id)` ব্যবহার করুন। গবেষণার তালিকা collapse থাকবে। Expand event-এ JSON load করে উত্তর দেখান; API/LLM generation নয়।
৪. source ref-এ চাপ দিলে মূল reader-এর canonical navigation ব্যবহার করুন। আরবি রেন্ডারের সময় `resolveEvidence(e, canonicalWords)` দিয়ে host-এর Quran text ব্যবহার করুন। পুরোনো Qur'an version বদলালে source comparison চালিয়ে নিন।
৫. service worker, asset hashing, offline-cache policy বিদ্যমান Husban agent.md অনুযায়ী; নতুন ডেটা lazy-load করুন। একবারে পুরো Quran research corpus fetch করবেন না। গবেষণার root index বড় হলে ভবিষ্যতে সূরা অনুযায়ী shard করুন।
৬. UI: existing navy/cyan/lime tokens, Arabic RTL / Bengali LTR, accessible keyboard-expand, native details/summary, light/dark mode, 44px tap target। সমস্ত generated prose `textContent` দিয়ে রেন্ডার করুন, untrusted HTML নয়।

```js
import {createTadabburClient} from './tadabbur-data/integration.mjs';
const client = createTadabburClient('./tadabbur-data'); // approved-only default
const related = await client.researchSummaries('4:69');
// Editorial/local-only preview: createTadabburClient('./tadabbur-data', {allowDrafts:true});
```

## Publication policy

- Quran-only religious evidence; Corpus শুধুমাত্র morphology/linguistics। কোনো হাদিস, তাফসির, বাহ্যিক শানে নুযুল নয়।
- আয়াত, সারকথা, তাদাব্বুর, কাল্পনিক উদাহরণ এবং বৈজ্ঞানিক গবেষণার সম্ভাব্য বিষয় পৃথক রাখতে হবে।
- বিজ্ঞান মডিউলে কোনো অযাচাইকৃত পরীক্ষালব্ধ ফল নেই। পরবর্তী বৈজ্ঞানিক দাবির জন্য যাচাইকৃত উৎস বাধ্যতামূলক।
- ৭টি মূল আয়াতের canonical text ও translation পুনরায় GitHub থেকে পড়া হয়েছে। অন্যান্য reference ID bounds এবং নির্বাচিত ৩০টি span পরীক্ষা করা হয়েছে; সব উদ্ধৃতি ও ধর্মীয় ব্যাখ্যার পূর্ণ সম্পাদকীয় যাচাই বাকি।
- `editorial_draft` কখনো `approved`-এ স্বয়ংক্রিয় রূপান্তর করবেন না। প্রথমে source verification, বাংলা ও আরবি review, Quran-only compliance এবং human approval।
- Cross-reference মানে এই আয়াত সম্পর্কে গবেষণা লেখা হয়েছে বা উল্লেখ আছে; সব সংযোগ সমান শক্তিশালী নয়। প্রকাশের সময় direct/related editorial ranking যোগ করা যেতে পারে।

## Validation

```bash
python3 validate.py
python3 validate.py /path/to/husban-private
```

দ্বিতীয় কমান্ডের জন্য আসল local Husban checkout প্রয়োজন। এটি Arabic spans, IF translation, word glosses ও সব index refs যাচাই করে।

## নতুন private GitHub repository

প্রস্তাবিত নাম: `husban-org/husban-tadabbur-data`। নতুন repo create করার অনুমতিসম্পন্ন GitHub action এই সেশনে ছিল না; তাই remote তৈরি হয়নি। GitHub-এ organization নির্বাচন করে **New repository**, name `husban-tadabbur-data`, visibility **Private**, empty repo তৈরি করুন। তারপর ZIP extract করা directory থেকে:

```bash
cd husban-tadabbur-data
git init -b main
git add .
git commit -m "Add Quran-only Al-Fatiha extended draft dataset"
git remote add origin https://github.com/husban-org/husban-tadabbur-data.git
git push -u origin main
```

অথবা Git bundle থেকে `git clone -b main Husban_Tadabbur_Data_v0.1.3.bundle husban-tadabbur-data` তারপর `git remote set-url origin https://github.com/husban-org/husban-tadabbur-data.git` এবং push করুন। repo-টি আগে তৈরি করুন।

## Future generation

IDs অপরিবর্তিত; verse ID `surah:ayah`, M01–M08, research IDs surah-specific stable slug। নতুন সূরা যোগ করার সময় registry-তে path, research index, reverse index এবং counts update করুন; পুরোনো approved record overwrite নয়। এক research record বহু আয়াতে link করা যাবে; একই উত্তর পুনরায় generate নয়। 30,31,32,34,35 পুরোনো framework-এর পৃথক মডিউল ফিরিয়ে আনা হবে না।

## v0.1.1 staging update

`staging.mjs` exports `mountTadabbur(root, options)` for an independent reader panel. Use `onNavigate(ref)` to bridge into the existing Husban navigation; production defaults to approved-only. This does not modify the live reader or service worker. The local `staging.html` is explicitly editorial-only. Start a server from this directory (`python3 -m http.server 8765`), then open `/staging.html`. Do not publish this draft staging page.

`SOURCE_AUDIT.json` records the source revision and checked hashes. `test_browser.py` and `test_staging.py` exercise the actual browser DOM and dataset. The staging test uses an in-memory fetch fixture because browser navigation is blocked in the test environment; real static hosting and live-host regression remain untested. Human editorial review remains required.

## v0.1.2 — Extended content and embedded ayah links

- Main module prose expanded from 6,069 to 9,749 whitespace-delimited words (see release validation for measured counts). The four earlier drafts were expanded editorially rather than copied verbatim from the original chat. Research record IDs and full saved answers remain unchanged.
- All renderable verse references are ordinary inline anchors, not separate buttons. Bengali, ASCII and Arabic-Indic digits and same-surah ranges are supported. Range links open their first verse. Source metadata remains canonical ASCII `surah:ayah`; missing citations appear as a parenthetical inline list, without repeating references already written in the prose.
- Quran Reader route verified against `assets/app.js`: `https://husban.org/#/quran/<surah>/<ayah>`. Standalone pages use real links; the host may supply `onNavigate(ref)` to use its own same-app router. No client-side AI calls are needed. Link construction uses text nodes, strict canonical bounds in both supplied renderers and safe DOM APIs.
- Expanded content is editorial draft, not production approval. Exact full-repository validation and human review are still required. New references increase reverse-index coverage; no changes to the existing Husban repository or live app were made.
- `python test_inline.py` verifies inline anchor targets and host callback; the browser test intercepts navigation locally (no live site navigation asserted).


## v0.1.3 — Editorial audit and precision corrections

- Added `EDITORIAL_REVIEW.md` and `INTEGRATION_HANDOFF.md`.
- Rechecked all seven primary ayahs and translations against the existing Husban source.
- Rechecked all 30 selected Arabic evidence spans against the source blob hashes and word arrays; all 30 matched exactly.
- Checked all 43 research records for Quran-only source policy and canonical reference integrity.
- Corrected the grammatical description of الصِّرَاطَ in 1:6.
- Added 57:27 as direct Quranic evidence for رَأۡفَةٗ وَرَحۡمَةٗ in the related research record; 57:9 remains for رَءُوفٌ رَّحِيمٌ.
- All records remain editorial drafts. Human scholarly approval remains required.
- Integration is prepared and tested in isolation only. No changes have been made to the live Husban app.
- The GitHub connector available in this environment can read/write files and Git objects in existing repositories but does not expose the repository-creation endpoint. The target `husban-org/husban-tadabbur-data` does not yet exist, so this package remains ready-to-push; no unrelated existing repository was modified.

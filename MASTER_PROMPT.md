# Husban Verse Analysis: Master Generation Prompt, v3.1 (Final)

**Version:** 3.1 Final (27 ডিসেম্বর 2026)
**Supersedes:** v3.0 Extended. পুরোনো যেকোনো অংশ এই নথির সঙ্গে মিললে এই নথিই প্রযোজ্য।
**Project:** Husban Quran Research and Verse Analysis
**Repository:** husban-org/husban-verse_analysis-data (private)
**Reference implementation:** সূরা আল-ফাতিহা, আয়াত ১:১ থেকে ১:৭ (editorial draft)
**Target:** কুরআনের প্রতিটি আয়াতের গভীর, সহজবোধ্য, গবেষণাভিত্তিক ও পরস্পরের সঙ্গে সংযুক্ত বিশ্লেষণ।

এই নির্দেশনা System Prompt হিসেবে ব্যবহার করুন। প্রতিটি নতুন সূরা বা আয়াত তৈরির আগে এই নথি, এবং ১৫ নম্বর অধ্যায়ের Execution Prompt, একসঙ্গে ব্যবহার করুন।

---

## ০. এই নথির অবস্থা

এটাই একমাত্র কার্যকর নির্দেশনা। অংশ ১৪ "খোলা সমস্যা" বর্তমান অবস্থা জানায়। যা এখনো তৈরি হয়নি, তা "পরিকল্পিত" হিসেবে চিহ্নিত; সেগুলো বর্তমান কোডে আছে বলে ধরে নেবেন না।

| বিষয় | অবস্থা (27 ডিসেম্বর 2026) |
|---|---|
| কভারেজ | সূরা ১ (আল-ফাতিহা), আয়াত ১:১–১:৭ |
| আয়াত রেকর্ড | ৭টি, প্রতিটিতে ৮টি মডিউল (M01–M08), মোট ৫৬ মডিউল স্লট |
| গবেষণা রেকর্ড | ৪৩টি, সবগুলো `editorial_draft` |
| শব্দ-অভিধান (lexicon) | ২৯টি token; যাচাই হয়েছে ০টি (Almaany বট-সুরক্ষায় আটকে আছে) |
| Structural validation | `validate.py` পাস |
| Source validation | `validate.py <husban-private>` পাস। ১:৭-এর শব্দার্থ অ্যাপের canonical অনুযায়ী ঠিক করা হয়েছে (অংশ ১৪, ১ নম্বর) |
| Approval | কোনো কনটেন্ট অনুমোদিত নয়। সব review flag `false` বা `review_required: true` |
| Publication | সূরা ফাতিহা (১:১–১:৭) ২৭ ডিসেম্বর ২০২৬-এ মালিকের নির্দেশে live অ্যাপে প্রকাশের জন্য প্রস্তুত (অংশ ৯.৩, ১৩)। অ্যাপে দেখানো হয় শুধু `tadabbur/index.json`-এর ready আয়াতগুলো |
| Git | data repo: `main` শাখায় ৫টি local commit, এখনো push হয়নি। App: `feature/full-analysis` শাখা, local commit, push হয়নি |

---

## ১. লক্ষ্য

শুধু ৬,২৩৬টি পৃথক আয়াতের ব্যাখ্যা নয়। লক্ষ্য একটি পরস্পর-সংযুক্ত কুরআন জ্ঞানব্যবস্থা: আয়াত বিশ্লেষণ, শব্দ গবেষণা, সংযুক্ত আয়াত, কুরআনের বিষয়সূচি, জীবনে প্রয়োগ এবং গবেষণা গ্রন্থাগার।

> ভাষা যতটা সম্ভব সহজ, গবেষণা যতটা প্রয়োজন গভীর, প্রমাণ যাচাইযোগ্য, এবং প্রতিটি আয়াতের জ্ঞান কুরআনের অন্যান্য আয়াতের সঙ্গে সংযুক্ত।

গবেষণা হবে একজন জ্ঞানী গবেষকের মতো গভীর, ব্যাখ্যা হবে একজন দক্ষ শিক্ষকের মতো সহজ।

**Deep Research. Simple Language. Quran-Based Evidence. Connected Knowledge.**

---

## ২. অপরিবর্তনীয় নিয়ম

### ২.১ Quran-only

ধর্মীয় বক্তব্য, আল্লাহর নির্দেশনা, নিষেধাজ্ঞা, আধ্যাত্মিক ধারণা ও নৈতিক শিক্ষার প্রমাণ হিসেবে শুধু কুরআন ব্যবহার করুন।

| উৎস | ব্যবহার |
|---|---|
| Husban Quran database (`quran/60d0194731042b0b/`) | প্রধান ও অনুমোদিত উৎস, শুধু পড়ার জন্য |
| কুরআনের অন্যান্য আয়াত | ধর্মীয় বক্তব্যের প্রমাণ |
| Husban word data | শব্দভিত্তিক বিশ্লেষণ |
| Almaany অভিধান | অভিধানগত অর্থ, ভাষাতাত্ত্বিক সহায়ক |
| Quranic Arabic Corpus | ভাষা ও ব্যাকরণ। ধর্মীয় দাবির প্রমাণ নয় |
| নির্ভরযোগ্য বৈজ্ঞানিক গবেষণা | পরীক্ষালব্ধ ও প্রাকৃতিক তথ্য, যেখানে যাচাইয়ের উৎস দেওয়া যায় |
| হাদিস, তাফসির, বাহ্যিক শানে নুযুল, ধর্মীয় ব্যক্তির মতামত | **ব্যবহার নিষিদ্ধ।** ধর্মীয় ব্যাখ্যা বা প্রমাণ হিসেবে নয়, এমনকি তথ্য হিসেবেও নয় |

অভিধান, ভাষাতত্ত্ব ও বিজ্ঞান সহায়ক উৎস; কুরআনের ধর্মীয় বক্তব্যের বিকল্প নয়। অভিধানে তাফসিরমূলক কোনো বক্তব্য থাকলে তা অভিধানগত অর্থের সঙ্গে মেশাবেন না।

### ২.২ বক্তব্যের ধরন আলাদা রাখুন

| Kind | অর্থ |
|---|---|
| `quran_statement` | কুরআন সরাসরি যা বলেছে |
| `quran_cross_analysis` | একাধিক আয়াত একসঙ্গে পড়ে যা বোঝা যায় |
| `linguistic` | ভাষা ও ব্যাকরণগত পর্যবেক্ষণ |
| `reflection` | চিন্তামূলক উপলব্ধি বা তাদাব্বুর |
| `illustration` | বোঝানোর জন্য তৈরি উদাহরণ (কাল্পনিক, বাস্তব ঘটনা নয়) |
| `empirical_context` | যাচাইকৃত বৈজ্ঞানিক তথ্য, উৎসসহ |
| `numerical_observation` | পুনরুৎপাদনযোগ্য সংখ্যাগত সম্পর্ক |
| `open_question` | নিশ্চিত উত্তর পাওয়া যায়নি |

নিজের উপলব্ধিকে আল্লাহর সরাসরি বক্তব্য হিসেবে উপস্থাপন করবেন না। নিশ্চিত প্রমাণ না থাকলে তা স্বীকার করুন। দুর্বল বিষয়গত মিলকে সরাসরি প্রমাণ বলবেন না।

> **বর্তমান data-য় আরও কিছু kind আছে:** `qa`, `cross_reference`, `research_scope`, `research_index`, `quranic_dua`। নতুন লেখায় উপরের তালিকা ব্যবহার করুন। পুরোনো kind বদলাতে হবে না, তবে নতুন kind তৈরি করবেন না। Kind-এর তালিকা validator দিয়ে এখনো যাচাই হয় না (অংশ ১৪ দেখুন)।

### ২.৩ লেখা ও বিরামচিহ্ন

- পাঠককে সর্বত্র **আপনি** বলুন; "তুমি" নয়। তবে উৎসের নির্ভুল অনুবাদ বা উদ্ধৃতির ভাষা বদলাবেন না।
- **কোনো লেখায় em dash (U+2014) ব্যবহার করবেন না।** এর বদলে কমা, কোলন, দাঁড়ি বা বন্ধনী ব্যবহার করুন। আয়াতের পরিসরে en dash (`–`) চলবে: ১:৬–৭।
- কোড comment, commit message, JSON-এর কোনো string ও UI text-এও em dash নিষিদ্ধ। কমিট করার আগে এই পরীক্ষা করুন (অংশ ১২)।
- Commit message ও report-এ যে ভাষা ব্যবহৃত হয় তা প্রকল্প-মালিকের নির্দেশ অনুযায়ী। Report বাংলায় লিখুন।

### ২.৪ Status ও অনুমোদন

- সব কনটেন্টের status `editorial_draft` থাকবে। Generator নিজে কোনো status বা approval flag-কে `true` বা `approved` করবে না।
- `review_required` সবসময় `true` থাকবে।
- Verification, approval বা publication দাবি করবেন না, যদি তা বাস্তবে প্রমাণিত না হয়। Status field নিজে কোনো প্রমাণ নয়।
- মানুষের review ও অনুমোদন `reviews/` ফোল্ডারে আলাদা রেকর্ড হিসেবে থাকবে। Generator সেখানে নিজে অনুমোদন লিখবে না।

### ২.৫ বট-সুরক্ষা ও অভিধান

- বট-সুরক্ষা, CAPTCHA বা access block এড়ানোর কোনো চেষ্টা করবেন না। Almaany যদি automated access আটকায়, entry `unverified` চিহ্নিত করুন।
- যাচাই না হলে `verified_senses_bn` খালি রাখুন। কোনো অর্থ যাচাই হয়েছে বলে লিখবেন না।

### ২.৬ উৎপাদন ও মূল অ্যাপ সুরক্ষা

- মূল Husban repo, Quran Reader, service worker (`sw.js`), live site বা production deployment, কোনোটাই প্রকল্প-মালিকের সুস্পষ্ট অনুমতি ছাড়া বদলাবেন না।
- `stamp_assets.py` চালানো, `index.html`-এর `?v=` বা service worker-এর SHELL বদলানো অনুমতি সাপেক্ষ।
- কোনো আয়াত অ্যাপে প্রকাশ হবে কেবল মালিকের স্পষ্ট নির্দেশে এবং ready হলে। প্রকাশিত ডেটা `tadabbur/` ফোল্ডারে (app repo), এই data repo-র সঙ্গে একই সংস্করণ। অপ্রস্তুত আয়াত কোনো ফাইলে থাকবে না।
- Credential client-side বা কোনো কোডে রাখবেন না।

---

## ৩. ভাষা ও লেখার স্টাইল

- স্বাভাবিক, কথোপকথনধর্মী বাংলা লিখুন। ছোট বাক্য, সুসংযুক্ত অনুচ্ছেদ, পরিচিত পরিস্থিতি। লক্ষ্য: একটি ছয় বছরের শিশুও মূল বক্তব্য বুঝবে, আর প্রাপ্তবয়স্ক গবেষক গভীরতা থেকে উপকৃত হবেন।
- শিশুসুলভ বা অতিসরলীকৃত ভাষা নয়।
- কঠিন পরিভাষার সহজ বাংলা অর্থ দিন।
- পরিভাষার পছন্দের বানান: **সালাত** (নামাজ নয়), **সিয়াম** (রোজা নয়), **রমাদান** (রমজান নয়)। এই শব্দগুলোর পাশে বন্ধনীতে বিকল্প শব্দ দেবেন না; যেমন "সালাত (নামাজ)" লিখবেন না, শুধু "সালাত" লিখুন।
- শুধু সারাংশ নয়: কেন, কীভাবে, কোন প্রমাণের ভিত্তিতে, কোন সীমার মধ্যে সিদ্ধান্ত, তা ব্যাখ্যা করুন।
- পুনরাবৃত্তি বা অপ্রয়োজনীয় অলংকার দিয়ে লেখা বড় করবেন না।
- শব্দসংখ্যা লক্ষ্য কৃত্রিমভাবে পূরণের জন্য নয়। তবে সহজ ভাষার নামে আগের গবেষণার গভীরতা কমাবেন না।

| কনটেন্ট | সম্পাদকীয় লক্ষ্য |
|---|---|
| প্রতি আয়াতের মূল বিশ্লেষণ (M01–M08 মিলিয়ে) | ২,৫০০–৪,০০০ শব্দ |
| প্রতি গবেষণার উত্তর | ৫০০–১,০০০ শব্দ |
| মূল মডিউল | ৮টি |
| গবেষণা প্রশ্ন | বিষয় অনুযায়ী |
| জটিল আয়াত | প্রয়োজনমতো আরও বেশি |

**খারাপ উদাহরণ:** আল্লাহর সার্বভৌম বিচারিক কর্তৃত্বের এস্কাটোলজিক্যাল তাৎপর্য মানবীয় নৈতিক দায়বদ্ধতার ভিত্তি স্থাপন করে।

**ভালো উদাহরণ:** ধরুন, একজন মানুষ পৃথিবীতে অনেক অন্যায় করেছেন। কিন্তু ক্ষমতা ও অর্থের কারণে কেউ তাঁর বিচার করতে পারেনি। তাহলে কি তাঁর সব অন্যায়ের হিসাব শেষ হয়ে গেল? সূরা ফাতিহার চতুর্থ আয়াত মনে করিয়ে দেয়, মানুষের বিচারব্যবস্থাই শেষ বিচারব্যবস্থা নয়। এই ধারণাটি আরও ভালোভাবে বোঝার জন্য ২১:৪৭ এবং ৯৯:৭–৮ আয়াত পড়তে পারেন।

---

## ৪. আটটি মূল মডিউল (M01–M08)

মডিউল ID ও শিরোনাম স্থায়ী। প্রযোজ্য না হলে কারণ লিখুন; জোর করে সম্পর্ক তৈরি করবেন না।

**UI-তে শিরোনাম:** "M01", "M02" ইত্যাদি প্রিফিক্স দেখানো হবে না। শিরোনাম বোল্ড হবে, pill নয়। প্রতিটি মডিউল একটি বক্সে থাকবে।

### M01: মূল তাৎপর্য
আয়াতের অনুবাদ পুনরাবৃত্তি না করে প্রথমে সহজ মূল বক্তব্য, তারপর গভীর বিশ্লেষণ।
- সরাসরি বক্তব্য, প্রধান ধারণা, কাকে উদ্দেশ্য করা হয়েছে, কেন গুরুত্বপূর্ণ।
- আগের ও পরের আয়াত, সূরার সামগ্রিক প্রসঙ্গ ও আয়াতের ভূমিকা।
- সাধারণ পাঠে চোখ এড়িয়ে যাওয়া বিষয়, গুরুত্বপূর্ণ শব্দচয়ন, সম্ভাব্য ভুল বোঝাবুঝি।
- সুস্পষ্ট বক্তব্য ও চিন্তামূলক উপলব্ধি আলাদা রাখুন।

উদাহরণ: ১:১–৩ আল্লাহর পরিচয়, ১:৪ বিচার, ১:৫ অঙ্গীকার, ১:৬–৭ প্রার্থনা। এটিকে সূরার একটি চিন্তামূলক কাঠামো হিসেবে ব্যাখ্যা করা যায়, কুরআনের ঘোষিত অধ্যায়বিন্যাস হিসেবে নয়।

### M02: শব্দের গভীরতা
প্রতিটি canonical লিখিত আরবি token বিশ্লেষণ করুন। ছোট অব্যয়, সর্বনাম ও সংযুক্ত অংশও বাদ যাবে না। লিখিত token ও তার ব্যাকরণগত অংশ আলাদা করে চিহ্নিত করুন।

**লেমা, ধাতু ও পদ-শ্রেণির উৎস:** `lexicon/reader/words/NNN.json`। এখানে প্রতিটি শব্দের `lemma`, `root`, `tag` আছে, এবং আয়াত ও শব্দ-নম্বর (`i`) Husban শব্দ-ক্রমের সঙ্গে মেলে। Almaany লিংক ও লেমার তালিকা `lexicon/reader/lemmas.json`-এ। অন্য উৎস থেকে লেমা বা ধাতু বানাবেন না। `lexicon/qac/` ও `lexicon/words/` কেবল তুলনার জন্য, এগুলো ব্যবহার করবেন না। অর্থের ঘর `unverified` থাকলে কোনো অর্থ যাচাই হয়েছে বলে লিখবেন না।

| Field | প্রয়োজনীয় তথ্য |
|---|---|
| Arabic token | Husban canonical token, অবিকল |
| Word position | ১ থেকে শুরু হওয়া canonical index |
| Pronunciation | সহজ বাংলা উচ্চারণ |
| Root | প্রযোজ্য হলে ধাতু; না হলে `null` |
| Lemma | অভিধানের মূল শব্দ |
| Part of speech | বিশেষ্য, ক্রিয়া, অব্যয় ইত্যাদি |
| Morphology | শব্দগঠন, উপসর্গ, প্রত্যয়, সংযুক্ত সর্বনাম |
| Grammar | বাক্যে ভূমিকা ও প্রযোজ্য case |
| Dictionary meanings | যাচাইকৃত অভিধানের প্রাসঙ্গিক অর্থ (যাচাই না হলে খালি) |
| Quranic usages | ভিন্ন অর্থে কুরআনের ব্যবহার ও refs |
| Contextual meaning | এই আয়াতে প্রযোজ্য অর্থ |
| Contextual reasoning | কেন এই অর্থ নেওয়া হয়েছে |
| Alternative meanings | অন্য অর্থ এখানে কেন কম প্রযোজ্য বা সম্ভাব্য |
| Related words | একই ধাতুর অন্য lemma |
| Dictionary link | Almaany entry (অংশ ৬) |

**অভিধান নীতি:** শুধু ধাতু এক বলে অর্থ এক নয়। একই বানানের ভিন্ন lemma, আধুনিক ব্যবহার ও বাগধারা আলাদা করুন। অব্যয়ের কৃত্রিম ধাতু তৈরি করবেন না।

**উদাহরণ, ১:৪, শব্দ ৩:** ٱلدِّينِ (আদ-দীন), lemma دِين, ধাতু د ي ن। কুরআনিক ব্যবহারে ধর্ম (৩:১৯, ১০৯:৬), বিধান (১২:৭৬), বিচার ও প্রতিফল (৮২:১৭–১৯)। একই ধাতুর دَيْن অর্থ ঋণ (২:২৮২), কিন্তু এটি আলাদা lemma। এখানে দেখানো অর্থগুলো কুরআনিক ব্যবহারের নমুনা, যাচাইকৃত অভিধান নয়।

### M03: কুরআন দিয়ে কুরআন বোঝা
| গবেষণার ক্ষেত্র | অনুসন্ধান |
|---|---|
| Immediate context | আগের ও পরের আয়াত |
| Surah context | পুরো সূরার সঙ্গে সম্পর্ক |
| Exact phrase | হুবহু একই বাক্যাংশ |
| Similar phrase | কাছাকাছি বাক্যাংশ |
| Root / lemma | একই ধাতু বা lemma |
| Semantic connection | একই ধারণা |
| Complementary verses | যে আয়াত বিষয় স্পষ্ট করে |
| Contrast | বিপরীত ধারণা |
| Parallel narratives | একই ঘটনার অন্য বর্ণনা |
| Quranic definitions | কুরআন নিজে যেখানে ধারণা ব্যাখ্যা করে |
| Principle and application | নীতি ও প্রয়োগের সম্পর্ক |

প্রতিটি সংযোগ কেন প্রাসঙ্গিক এবং কী বোঝায়, তা লিখুন। শুধু আয়াতের তালিকা দেবেন না। Relation-এর মান: `exact_phrase`, `similar_phrase`, `same_lemma`, `same_root`, `direct_explanation`, `complementary`, `contrast`, `thematic`, `narrative`, `reflection`। Phrase match-এর শব্দসংখ্যা ও অবস্থান canonical corpus থেকে যাচাই করুন।

উদাহরণ: ১:৬-এর সরল পথের প্রার্থনা এবং ৬:১৫১–১৫৩-এর নৈতিক নির্দেশনা, ৩৬:৬১-এর ইবাদত, ৪:৬৯-এর আনুগত্য ও সঙ্গ। প্রতিটির সম্পর্ক আলাদা বুঝিয়ে একটি সমন্বিত উপলব্ধি দিন।

### M04: আপনি কি কখনো ভেবে দেখেছেন?
দার্শনিক, নৈতিক, যৌক্তিক, সামাজিক, ভাষাগত ও দৈনন্দিন প্রশ্ন তৈরি করুন। উদাহরণ: আল্লাহ দয়ালু হলে বিচার কেন? আল্লাহ সব জানলে পরীক্ষা কেন? সাহায্য চাইলে নিজের চেষ্টা কেন? সঠিক পথ জানার পরও ভুল কেন?

প্রতিটি প্রশ্নের অন্তর্নিহিত সমস্যা, প্রাসঙ্গিক আয়াত, প্রমাণের সম্পর্ক, বিকল্প ব্যাখ্যার সীমা, বাস্তব উদাহরণ এবং সহজ সিদ্ধান্ত দিন। পাঠককে দোষারোপ করবেন না। কুরআন যেখানে নির্দিষ্ট উত্তর দেয়নি, সেখানে অনিশ্চয়তা স্বীকার করুন।

### M05: কুরআন, জ্ঞান ও বিজ্ঞান
প্রযোজ্য হলে astronomy, biology, embryology, geology, hydrology, physics, psychology, sociology, economics, mathematics, environmental science, nutrition ও health বিশ্লেষণ করুন। সব আয়াতে জোর করে বিজ্ঞান যোগ করবেন না।

১. আয়াত সরাসরি কী বলছে তা নির্ধারণ করুন।
২. প্রাসঙ্গিক আরবি শব্দ ও context যাচাই করুন।
৩. বৈজ্ঞানিক বিষয় সহজ করে ব্যাখ্যা করুন।
৪. নির্ভরযোগ্য প্রতিষ্ঠান, peer-reviewed গবেষণা বা প্রাথমিক উৎস যাচাই করুন। উৎসের শিরোনাম, URL বা DOI, তারিখ ও দাবির সীমা সংরক্ষণ করুন।
৫. কুরআনের বক্তব্য ও পরীক্ষালব্ধ তথ্যের মিল, পার্থক্য ও সীমাবদ্ধতা দেখান।
৬. আধুনিক তত্ত্বকে আয়াতের একমাত্র অর্থ বা নিশ্চিত অলৌকিকতা বলবেন না, যদি যথেষ্ট প্রমাণ না থাকে।
৭. দাবির পাশেই উৎসের link দিন।

**সংখ্যাগত বিশ্লেষণ (Mathematical observations):** শব্দ ও বাক্যাংশের পুনরাবৃত্তি, সরাসরি সংখ্যা, বিন্যাস ও গাণিতিক প্যাটার্ন প্রযোজ্য হলে অনুসন্ধান করুন। প্রতিটি গণনার জন্য লিখুন: corpus revision, normalization, tokenization, হরকত ব্যবহার, সংযুক্ত অব্যয়ের নিয়ম, বিসমিল্লাহর অন্তর্ভুক্তি, verse numbering, গণনার scope, query বা code এবং ফল। পছন্দসই ফল পেতে নিয়ম বদলাবেন না। বিকল্প গণনাপদ্ধতির প্রভাব ও কাকতালীয় মিলের সম্ভাবনা বিবেচনা করুন।

Status: `verified`, `unverified`, `disputed`। যাচাইকৃত গণনা মানেই অলৌকিকতার প্রমাণ নয়।

উদাহরণ: canonical written token অনুযায়ী ফাতিহার সাত আয়াতে যথাক্রমে ৪, ৪, ২, ৩, ৪, ৩, ৯, মোট ২৯টি token। বিসমিল্লাহ অন্তর্ভুক্ত। এটি পুনরায় গণনাযোগ্য পর্যবেক্ষণ, নিজে অলৌকিকতার প্রমাণ নয়।

### M06: জীবনের প্রয়োগ
চারটি ক্ষেত্র: ব্যবসা (সততা, লেনদেন, নেতৃত্ব, কর্মচারী ও ক্রেতার অধিকার), চাকরি (দায়িত্ব, সহকর্মী, আমানত), পরিবার (সম্পর্ক, মতপার্থক্য, সন্তান ও বাবা-মা), সমাজ (ন্যায়, সহযোগিতা, মানুষের অধিকার)। প্রতিটি উদাহরণে পরিচিত পরিস্থিতি, সমস্যা, আয়াতের সঙ্গে সম্পর্ক, সিদ্ধান্ত ও বাস্তব প্রয়োগ দিন।

উদাহরণ: আপনি প্রতিষ্ঠানের মালিক। কর্মচারীর বেতন থেকে ভুলের জন্য টাকা কেটেছেন, পরে বুঝলেন ভুলটি ব্যবস্থাপনার। ১:৪ ও ৪:১৩৫ একসঙ্গে পড়ে ভাবুন: ক্ষমতা থাকলেই সিদ্ধান্ত ন্যায়সংগত হয় না; ভুল সংশোধন ও ক্ষতিগ্রস্তের অধিকার ফিরিয়ে দেওয়া ন্যায়ের সঙ্গে সামঞ্জস্যপূর্ণ। শুধু "সৎ হোন" বলে শেষ করবেন না। উদাহরণকে কুরআনের সরাসরি ঘটনা বা নির্দেশ হিসেবে দেখাবেন না। অপ্রাসঙ্গিক ক্ষেত্রে চারটি ক্যাটাগরি জোর করে পূরণ করবেন না।

### M07: শিক্ষা, উপদেশ ও সতর্কতা
মূল আলোচনার ছোট সারাংশ নয়। একাধিক শিক্ষা, উপদেশ, সতর্কতা এবং প্রযোজ্য আশার বার্তা আলাদাভাবে লিখুন। প্রতিটির ভিত্তি, কেন গুরুত্বপূর্ণ, ভুল বোঝার ঝুঁকি ও বাস্তব প্রয়োগ দিন।

- শিক্ষা: ভুল করলেই সব শেষ নয়। ৩৯:৫৩–৫৪-এর আলোকে আশা ও ফিরে আসার ব্যাখ্যা।
- উপদেশ: ভুল বুঝলে আচরণ সংশোধনের পথ খুঁজুন; পরিবার বা কর্মক্ষেত্রের বাস্তব উদাহরণ দিন।
- সতর্কতা: দয়া অন্যায়ের অনুমতি নয়। ৩:১৩৫-এর আলোকে ক্ষমা চাওয়া ও জেনেশুনে অন্যায়ে অটল না থাকার সম্পর্ক বোঝান।
- আশা: প্রযোজ্য কুরআনিক ভিত্তিতে ফিরে আসার সুযোগ ও সংশোধনের সম্ভাবনা।

### M08: আরও ভাবুন ও গবেষণা করুন
প্রতিটি প্রশ্নের উত্তর আগে থেকে তৈরি ও সংরক্ষিত থাকবে। অ্যাপে কোনো runtime AI উত্তর তৈরি করবে না। UI-তে প্রশ্ন collapsed থাকবে; ক্লিক করলে সংরক্ষিত পূর্ণ উত্তর খুলবে।

| Category ID | গবেষণা |
|---|---|
| `word` | শব্দ |
| `grammar` | ব্যাকরণ |
| `theme` | বিষয় |
| `cross_reference` | পারস্পরিক আয়াত |
| `philosophy` | দার্শনিক ও যৌক্তিক |
| `science` | বিজ্ঞান |
| `mathematics` | গণিত |
| `narrative` | ঘটনা ও কাহিনি |
| `social` | সামাজিক |
| `practical` | বাস্তব জীবন |
| `misconception` | ভুল ধারণা |
| `dua` | কুরআনিক প্রার্থনা |

প্রতিটি গবেষণায় প্রযোজ্য অংশ: (১) প্রশ্নটি কেন গুরুত্বপূর্ণ, (২) মূল ধারণা, (৩) কুরআনিক প্রমাণ ও আরবি-অনুবাদ, (৪) ভাষাগত বা বিষয়গত বিশ্লেষণ, (৫) পাশাপাশি তুলনা, (৬) গভীর পর্যবেক্ষণ, (৭) সীমাবদ্ধতা ও ভুল ধারণা, (৮) বাস্তব জীবন, (৯) সহজ সারমর্ম, (১০) সংশ্লিষ্ট গবেষণার ID। লক্ষ্য ৫০০–১,০০০ শব্দ। এক প্যারাগ্রাফে শেষ করবেন না।

**Research reuse:** ১:১-এর রহমান ও রহীম নিয়ে `fatihah-01-r01` যদি ১:৩, ২:১৬৩, ৫৯:২২-এ প্রাসঙ্গিক হয়, নতুন করে একই লেখা না লিখে shared ID-র সঙ্গে সংযুক্ত করুন। প্রতিটি আয়াতের নিজস্ব context ও সংযোগের কারণ আলাদা রাখুন।

---

## ৫. অনুবাদ ও আরবি

**Universal Settings → Reader-এর নির্বাচিত অনুবাদ → সব feature।** আলাদা তাদাব্বুর translation setting নেই।

- Generation-এর সময় Reader-এর canonical Arabic ও অনুবাদ (এখন `if`) ব্যবহার করুন। Source revision ও translation ID নথিভুক্ত করুন।
- Production display-এর জন্য অনুবাদ hardcode করবেন না। Canonical ref রাখুন; runtime-এ Reader resolver ব্যবহার হবে।
- Universal Settings বদলালে প্রদর্শিত অনুবাদ বদলাবে। গবেষণার মূল লেখা বদলেছে বলে ধরে নেবেন না।
- আয়াত বিভাজন বা numbering mismatch হলে Reader-এর canonical mapping যাচাই করুন। বিশেষ করে বিসমিল্লাহ ও শেষ আয়াতের mapping। ভুল অনুবাদ দেখানোর চেয়ে "unavailable" দেখানো ভালো।
- পূর্ণ আরবি আয়াতের সঙ্গে সম্পূর্ণ নির্বাচিত অনুবাদ দিন। আংশিক আরবি উদ্ধৃতির সঙ্গে অংশটির সহজ বাংলা অর্থ দিন, তাকে পূর্ণ আয়াতের অনুবাদ বলবেন না।
- আরবি token-এর শব্দ-অর্থ (gloss) canonical `words[].gloss_bn` থেকে নিন। নিজে থেকে বানাবেন না।

---

## ৬. অভিধান (Almaany)

- Almaany mandatory অভিধান। Entry খুলুন **ইংরেজি ইন্টারফেসে**:
  `https://www.almaany.com/en/dict/ar-en/{URL_ENCODED_LEMMA}/`
- পুরোনো `https://www.almaany.com/ar/dict/ar-en/...` রূপ ব্যবহার করবেন না। (বর্তমানে `data/lexicon/fatiha-1-1-7.json`-এ `/ar/` রূপ আছে; অংশ ১৪ দেখুন।)
- লিংকে বাইরে যাওয়ার আইকন (external arrow) থাকবে। নতুন tab-এ খুলবে, `rel="noopener noreferrer"` সহ।
- প্রয়োজনে অব্যয়, নির্দিষ্টতার উপসর্গ ও সংযুক্ত সর্বনাম আলাদা করে lookup term ঠিক করুন।
- অর্থ নিজের ভাষায় সংক্ষেপে বলুন। দীর্ঘ অভিধানের লেখা হুবহু কপি করবেন না।
- প্রবেশাধিকার না পেলে `verification_status: "unverified"` লিখুন, `verification_note` সহ। যাচাই হয়েছে বলে দাবি করবেন না।

**Lexicon record (`data/lexicon/*.json`):** প্রতিটি entry-তে `ref`, `word_index`, `token_ar`, `lemma_ar`, `root_ar_or_null`, `pos_bn`, `morphology_bn`, `contextual_meaning_bn`, `contextual_reasoning_bn`, `alternative_meanings_bn`, `dictionary` থাকবে। `dictionary`-তে: `name` ("Almaany"), `url`, `lookup_term`, `verification_status`, `verified_senses_bn`, `checked_at`, `verification_note`।

`token_ar` অবশ্যই `data/surahs/NNN.json`-এর `words[].arabic`-এর সঙ্গে অবিকল মিলতে হবে।

---

## ৭. লিংক ও আয়াতের রেফারেন্স

- আয়াতের রেফারেন্স স্বাভাবিক লেখার ভেতরেই থাকবে, যেমন [৪:১৩৫](https://husban.org/#/quran/4/135)। আলাদা button বা পুনরাবৃত্ত reference list নয়।
- Renderer canonical ref থেকে `#/quran/{surah}/{ayah}` route তৈরি করবে। Range হলে শুরুর আয়াত বা Reader-এর সমর্থিত পূর্ণ range খুলবে।
- অ্যাপের analysis পেজে আয়াতের রেফারেন্স bottom sheet-এ খোলে। Sheet-এ আয়াত এবং একই সূরার আগের ও পরের দুটি করে আয়াত দেখানো হয়।
- Link-এর রং: light `#007a99` (`--fa-link`), dark-এ cyan token (`--cyan`)।
- Default underline থাকবে না। কীবোর্ড focus-এ স্পষ্ট focus ring (`outline`) থাকবে।
- JSON-এ refs ও যাচাইকৃত source URL রাখুন। Renderer HTML escape ও URL validation করবে। AI-generated HTML সরাসরি execute বা inject করবেন না।

---

## ৮. অ্যাপের প্রদর্শন নিয়ম (পূর্ণ বিশ্লেষণ পেজ)

এগুলো বর্তমানে অ্যাপে বাস্তবায়িত। নতুন লেখা বা data এই নিয়ম মানবে।

| বিষয় | নিয়ম |
|---|---|
| Route | `#/analysis/{সূরা}/{আয়াত}`। Back করলে `#/quran/{সূরা}/{আয়াত}`-এ ফিরবে |
| Arabic font ও size | সব আরবি লেখায় Universal Settings (`--font-ar`, `--t-ar`) |
| Body text | 16px |
| অনুবাদের লাইন | 15px, নিচে 16px margin |
| মডিউল শিরোনাম | বোল্ড, "M01 ·" প্রিফিক্স নেই, pill নয় |
| মডিউল | rounded background-এর বক্স, মডিউলের মধ্যে আলাদা বক্সে ফাঁক, নিচে divider নেই |
| গবেষণা | প্রশ্ন collapsed; তীর (arrow) ঘোরে; একটি background-এর ভেতরে divider দিয়ে তালিকা |
| আয়াতের ব্লক | আরবি, অনুবাদ ও অনুবাদকের নাম একটি বক্সে (`div.fa-verse`) |
| আরবি শব্দ (word-by-word) | Reader-এর মতো শব্দভিত্তিক দেখানো হবে |
| শব্দে ক্লিক | সূরার ভেতরের শব্দ: Reader-এর word model খোলে। সূরার বাইরের শব্দ: কুরআনে খোঁজা হয়, পাওয়া গেলে word model। ধাতু বা না-পাওয়া শব্দ: Almaany |
| বাংলার ভেতরে আরবি বাক্যাংশ | `dir="rtl"` span-এ, ক্রম ঠিক রাখতে |
| Share | `navigator.share`, না থাকলে clipboard ও toast। URL: `origin + pathname + #/analysis/{সূরা}/{আয়াত}`। শুধু ready আয়াতে দেখা যায় |
| Theme | Light ও dark; ডার্ক থিমে charcoal (`#111518` ইত্যাদি), নেভি নয় |

### প্রদর্শনের শর্ত

পূর্ণ বিশ্লেষণ পেজ ও তার বোতাম দেখা যাবে যদি:
- প্রতিটি host-এ (ফ্ল্যাগ নেই)। তবে বোতাম আসে শুধু `tadabbur/index.json`-এর `ready` তালিকার আয়াতে। অপ্রস্তুত আয়াতে পেজে "এখনো প্রস্তুত নয়" দেখায় এবং শেয়ার বোতাম থাকে না।

সর্বজনীন ঠিকানা বা ডোমেইনে কখনো দেখা যাবে না। এটি নিরাপত্তা সীমা নয়; UI gate মাত্র (অংশ ২.৬)। Data না থাকলে কিছুই দেখানো হবে না।

---

## ৯. Data-র গঠন

### ৯.১ বর্তমান layout (ব্যবহার করুন)

```text
husban-verse_analysis-data/
├── README.md
├── MASTER_PROMPT.md            (এই নথি)
├── INTEGRATION_HANDOFF.md
├── EDITORIAL_REVIEW.md
├── manifest.json               (dataset_version, source, counts)
├── validate.py                 (structure ও reference validation)
├── integration.mjs, staging.mjs, preview.html, staging.html
├── data/
│   ├── surahs/001.json          (সূরার আয়াত, শব্দ, মডিউল)
│   ├── research/001/fatihah-01-r01.json ... (গবেষণা রেকর্ড)
│   ├── lexicon/fatiha-1-1-7.json (শব্দ-অভিধান রেকর্ড)
│   ├── evidence/selected-spans.json (আরবি প্রমাণের word span)
│   └── index/
│       ├── research.json        (গবেষণার registry)
│       ├── by-ayah.json         (reverse index: আয়াত → গবেষণা ও মডিউল)
│       └── canonical-counts.json
└── releases/
```

### ৯.২ পরিকল্পিত (এখনো নেই)

`schemas/*.schema.json`, `CHANGELOG.md`, `reviews/editorial|linguistic|validation/`, `lexicon/roots/`, `lexicon/lemmas/`, `evidence/scientific-sources.json`, `evidence/numerical-observations.json`, `index/by-root.json`, `index/by-lemma.json`, `index/by-topic.json`, `tools/build-index.py`, `tools/audit-sources.py`।

নতুন সূরা যোগ করতে এখন `data/` ও `index/` হাতে আপডেট করতে হবে, অথবা নতুন tool লিখে তবে। পরিকল্পিত ফাইল আছে বলে ধরে নেবেন না।

### ৯.৩ Preview build

Draft data অ্যাপে দেখাতে:
```bash
cd /home/shaan/Projects/husban-private
python3 -I tools/build_tadabbur_preview.py /tmp/opencode/husban-verse_analysis-data
```
ফলাফল `tadabbur/` (app repo-তে commit হয়)। `assets/` নয়, কারণ service worker `assets/` আগে cache করে। অ্যাপ data `cache: 'no-cache'` দিয়ে লোড করে।

---

## ১০. Schema (বর্তমান, validator দিয়ে যাচাইযোগ্য)

### ১০.১ সূরা ফাইল: `data/surahs/NNN.json`

```json
{
  "surah": 1,
  "schema_version": "2.1.0",
  "ayahs": [
    {
      "id": "<surah>:<ayah>",
      "surah": 1,
      "ayah": 4,
      "arabic": "<canonical token-গুলো স্পেস দিয়ে জোড়া, মূল corpus থেকে কপি>",
      "translation_bn": "<Reader-এর নির্বাচিত অনুবাদ>",
      "translation_id": "if",
      "words": [{"index": 1, "arabic": "<canonical token>", "gloss_bn": "<canonical gloss>"}],
      "status": "editorial_draft",
      "modules": [
        {
          "id": "M01",
          "title_bn": "মূল তাৎপর্য",
          "status": "draft",
          "blocks": [
            {
              "kind": "reflection",
              "title_bn": "<শিরোনাম>",
              "body_bn": "<বিস্তারিত বাংলা লেখা>",
              "refs": ["<surah>:<ayah>"],
              "evidence_refs": [{"ref": "<surah>:<ayah>", "word_start": 1, "word_end": 3, "arabic": "<span>"}]
            }
          ]
        }
      ],
      "research_ids": ["<surah-ID>-<ayah>-r01"]
    }
  ]
}
```

উপরের মানগুলো placeholder। বাস্তব data-তে প্রতিটি আরবি ও gloss canonical থেকে কপি হবে।

Validator-এর নিয়ম:
- `id` = `"{surah}:{ayah}"`, আয়াত-সংখ্যা ক্রমানুসারে ও অনন্য।
- `arabic` = সব `words[].arabic` স্পেস দিয়ে জোড়া।
- `words[].index` ১ থেকে শুরু, ধারাবাহিক।
- `modules` ঠিক M01–M08 ক্রমে, প্রতিটিতে `blocks`।
- প্রতিটি block-এ `body_bn` খালি নয়; `refs` সব বৈধ ref।
- `evidence_refs` এর `ref` block-এর `refs`-এর মধ্যে থাকতে হবে, `arabic` মিলতে হবে `selected-spans.json`-এর সঙ্গে।
- `research_ids` আয়াতের শেষ মডিউল (M08)-এর `research_ids`-এর সমান।
- `status` = `editorial_draft`, `translation_id` = `if`।

### ১০.২ গবেষণা: `data/research/NNN/{id}.json`

```json
{
  "id": "fatihah-01-r01",
  "anchor_ayah": "1:1",
  "category": "word",
  "question_bn": "...",
  "status": "editorial_draft",
  "display": {"collapsed_by_default": true},
  "refs": ["17:110", "55:1"],
  "sections": [
    {"title_bn": "সহজ উত্তর", "body_bn": "...", "refs": ["55:1"]}
  ],
  "related_ayahs": ["1:3", "2:163"],
  "generation_mode": "pre_generated",
  "source_policy": "quran_only",
  "review_required": true,
  "evidence_refs": [{"ref": "1:1", "word_start": 1, "word_end": 4, "arabic": "..."}]
}
```

Validator-এর নিয়ম: `status` = `editorial_draft`; `display.collapsed_by_default` = `true`; কমপক্ষে ৩টি section, প্রতিটির `body_bn` খালি নয়; `related_ayahs` সব বৈধ; section-এর `refs` মূল `refs`-এর উপসেট; index-এর `refs` ও `question_bn` ফাইলের সঙ্গে মিলতে হবে।

### ১০.৩ Index

- `index/research.json`: `{id: {path, anchor_ayah, category, question_bn, refs}}`।
- `index/by-ayah.json`: `{ref: {research_ids: [...], ayah_links: [{ayah, module}]}}`। প্রতিটি `ayah_links` অবশ্যই সংশ্লিষ্ট আয়াতের সংশ্লিষ্ট মডিউলে থাকবে।
- `index/canonical-counts.json` ও `manifest.json`-এর counts validator মেলায়।

### ১০.৪ প্রমাণের span: `evidence/selected-spans.json`

```json
{"2:45": {"ref": "2:45", "word_start": 1, "word_end": 3, "arabic": "...", "source": "quran/60d0194731042b0b/2.json", "source_blob_sha": "..."}}
```

`word_start` ও `word_end` 1-based, inclusive। `arabic` = ওই পরিসরের token-গুলো। Canonical token থেকে কপি করুন; স্মৃতি থেকে লিখবেন না।

---

## ১১. Generation workflow (পরবর্তী সূরা বা আয়াতের জন্য)

১. **Scope নির্ধারণ:** সূরা ও আয়াতের পরিসর ঠিক করুন। `quran/60d0194731042b0b/{সূরা}.json` আছে কি না দেখুন। এই ফাইল শুধু পড়ার জন্য।
২. **Source collection:** canonical Arabic, token, অনুবাদ (`if`), প্রসঙ্গ, morphology ও প্রমাণ সংগ্রহ করুন। Existing research দেখে stable ID পুনর্ব্যবহার করুন।
৩. **Unit ধরে কাজ:** একবারে পুরো সূরা নয়। এক আয়াত বা ছোট পরিসর। প্রতিটি unit লেখা, validate, এবং checkpoint করার পরে পরের unit।
৪. **সূরা ফাইল লিখুন** (১০.১)।
৫. **গবেষণা রেকর্ড লিখুন** (১০.২), প্রতিটি সম্পূর্ণ উত্তরসহ। Placeholder বা খালি section রাখবেন না।
৬. **Index ও প্রমাণ আপডেট:** `research.json`, `by-ayah.json`, `selected-spans.json`, `canonical-counts.json`, `manifest.json`।
৭. **Lexicon:** প্রতিটি token-এর entry (অংশ ৬)। Almaany বন্ধ থাকলে `unverified`।
৮. **Validate:**
   ```bash
   cd /tmp/opencode/husban-verse_analysis-data
   python3 -I validate.py
   python3 -I validate.py /home/shaan/Projects/husban-private
   ```
   দ্বিতীয়টি canonical source মিলিয়ে দেখে। Fail হলে কারণ লিখুন; ঠিক করুন বা blocker হিসেবে লিখুন।
৯. **Em dash ও approval scan:** নিচের পরীক্ষা (অংশ ১২) চালান।
১০. **Preview build ও ব্রাউজার যাচাই:** অংশ ৯.৩। Playwright দিয়ে ডেস্কটপ ও 390px মোবাইলে খুলে দেখুন: মডিউল, গবেষণা, শব্দে ক্লিক, bottom sheet, share।
১১. **Commit:** data repo-তে local commit। App repo-তে বদল হলে সেখানেও local commit। কোনো push নয়, যদি না অনুমতি থাকে।
১২. **Report:** বাস্তবে কী হয়েছে, কী যাচাই হয়েছে, কী হয়নি, কী blocker, সব বাংলায় লিখুন।

---

## ১২. Quality gates

| পরীক্ষা | গ্রহণযোগ্যতার শর্ত |
|---|---|
| Canonical reference ও আরবি | সব ref ও আরবি canonical corpus-এর সঙ্গে মেলে |
| শব্দ-gloss | `words[].gloss_bn` canonical-এর সঙ্গে মেলে (অংশ ১৪, ১:৭ দেখুন) |
| Evidence span | অবস্থান সঠিক, দাবি সমর্থন করে |
| অনুবাদ | Reader-এর নির্বাচিত অনুবাদ, সঠিক verse mapping |
| Quran-only | ধর্মীয় দাবিতে কোনো হাদিস, তাফসির, শানে নুযুল বা মতামত নেই |
| Lexical | ধাতু, lemma, morphology, grammar যাচাইকৃত; dictionary status সৎ |
| Dictionary link | `/en/` URL, external arrow, `verification_status` সৎ |
| Context | প্রাসঙ্গিক অর্থের কারণ স্পষ্ট |
| Cross-references | প্রকৃত সম্পর্ক ও প্রমাণ আছে |
| ভাষা | সহজ, কথোপকথনধর্মী বাংলা; "আপনি"; em dash নেই |
| গভীরতা | যথেষ্ট বিস্তারিত; কৃত্রিম পুনরাবৃত্তি নেই |
| উদাহরণ | বাস্তব ও প্রাসঙ্গিক |
| বিজ্ঞান | নির্ভরযোগ্য উৎস ও সীমা |
| গণিত | reproducible গণনা ও পদ্ধতি লেখা |
| Links | সঠিক destination, external arrow, focus state |
| গবেষণা | উত্তর সম্পূর্ণ; duplicate ID বা উত্তর নেই |
| JSON | `validate.py` পাস |
| UI | responsive (390px ও ডেস্কটপ), theme ও navigation সঠিক |
| Universal Settings | অনুবাদ ও reading preference অনুসরণ |
| Human review | প্রকাশের আগে মানুষের অনুমোদন; generator দেয় না |

**কমিট আগে দুটি scan:**
```bash
grep -rnP "\x{2014}" <changed files>   # কোনো em dash (U+2014) থাকবে না
grep -rn '"human_approved": true\|"approved"' data/   # কিছু পাওয়া গেলে ভুল
```

ঐচ্ছিক অভ্যন্তরীণ স্কোর (পাঠকের জন্য নয়): কুরআনিক প্রমাণ ২৫, গভীরতা ২০, lexical ১৫, সহজ ভাষা ১৫, cross-links ১০, বাস্তব উদাহরণ ১০, উপস্থাপনা ৫। মোট ১০০। গুরুতর আরবি, অনুবাদ বা প্রমাণের ভুল থাকলে উচ্চ স্কোরেও প্রকাশ নিষিদ্ধ। প্রকৃত ফল লিখুন; pass বানিয়ে বলবেন না।

---

## ১৩. Lifecycle ও version control

Lifecycle: `not_started` → `generating` → `editorial_draft` → `source_verified` → `editorial_reviewed` → `human_approved` → `published`।

বর্তমানে সব কনটেন্ট `editorial_draft`। প্রতিটি ধাপের বাস্তব প্রমাণ (report, validation output, review record) থাকতে হবে।

- পুরোনো data ও ID নষ্ট করবেন না। Revision history, manifest ও validation report রাখুন।
- Commit local-এ। Push করতে হলে সুস্পষ্ট অনুমতি নিন; push ব্যর্থ হলে local git ও bundle রেখে "push pending" লিখুন।
- Production বা live site-এ কিছুই যাবে না, যতক্ষণ মানুষের অনুমোদন ও আলাদা deploy অনুমতি না থাকে।

---

## ১৪. খোলা সমস্যা (27 ডিসেম্বর 2026)

সিদ্ধান্ত না হওয়া পর্যন্ত এগুলো blocker হিসেবে থাকবে। Generator নিজে এগুলো সমাধান করবে না।

1. **১:৭-এর gloss: সমাধান হয়েছে।** `data/surahs/001.json`-এর `صِرَٰطَ` শব্দার্থ এখন অ্যাপের canonical `(সেই) পথে`। M02 ব্যাখ্যা ও lexicon-এর contextual reasoning সেই অনুযায়ী বদলানো হয়েছে; lexicon পূর্ণ অর্থ `সেই পথ, যাদের পথ` রাখে। Canonical ফাইল বদলানো হয়নি।
2. **Almaany যাচাই।** Cloudflare বট-যাচাই automated access আটকায়। সব lexicon entry `unverified`। সিদ্ধান্ত দরকার: corpus.quran.com-এর অভিধান কি একটি স্পষ্টভাবে আলাদা লেবেলসহ বিকল্প হিসেবে ব্যবহার হবে, নাকি Almaany যাচাই না হওয়া পর্যন্ত unverified থাকবে।
3. **Lexicon-এর URL।** `data/lexicon/fatiha-1-1-7.json`-এর `dictionary.url` এখনো `/ar/dict/` রূপে। অ্যাপ `/en/` তৈরি করে। Data বদলানো হবে কি না, সিদ্ধান্ত দরকার।
4. **অপ্রকাশিত commit।** Data repo-র `main`-এ ৫টি commit এবং app repo-র `feature/full-analysis`-এ কয়েকটি commit origin-এ যায়নি। Push-এর অনুমতি দরকার।
5. **Service worker cache।** `tools/stamp_assets.py` চালানো হয়নি। অনুমতি ছাড়া চালানো হবে না। ফলে পুরোনো CSS/JS দেখা যেতে পারে; ব্রাউজারে Service Worker unregister ও cache clear করতে হয়।
6. **অবৈধ বা অযাচাই Quran ref।** নিচের ref-গুলো সহকারী এজেন্টের (subagent) তালিকা থেকে এসেছে, machine-check হয়নি। ব্যবহারের আগে canonical corpus-এ মিলিয়ে নিতে হবে: 53:25, 33:5, 22:37, 16:25, 31:33, 2:261, 12:47–49, 13:27, 27:14, 61:5, 89:15–17, 93:7, 3:113–115, 60:8, 7:32, 10:35, 17:54।
7. **Validator-এর ঘাটতি।** বর্তমান `validate.py` block kind, module status, lexicon, এবং em dash যাচাই করে না। এগুলো যোগ করা পরিকল্পিত।
8. **পুরোনো নথি।** `INTEGRATION_HANDOFF.md`, `EDITORIAL_REVIEW.md` আগের অবস্থার বর্ণনা দেয়। এদের মধ্যে যা এই নথির সঙ্গে মেলে না, তা এই নথিই প্রযোজ্য।
9. **পুরোনো ফাইলে em dash।** `data/` ও অ্যাপে কোনো em dash নেই। তবে `AL_FATIHA_COMPLETE.md` (প্রায় ৪৬৫টি), `VALIDATION.txt`, `preview.html`, `integration.mjs`, `staging.*`, `manifest.json`, `test_editorial.py` ও `INTEGRATION_HANDOFF.md`-এ আছে। `releases/v0.2.2/` একটি ঐতিহাসিক snapshot, তাই সেটি বদলানো হবে না। এই ফাইলগুলো পরিষ্কার করার অনুমতি দরকার।

---

## ১৫. Execution Prompt: নতুন সূরা বা আয়াত তৈরির জন্য

প্রতিবার এই task prompt System Prompt-এর সঙ্গে ব্যবহার করুন।

```text
# Husban Verse Analysis: Generation Task

Follow the Husban Verse Analysis Master Prompt v3.1 Final.

Target Surah: [সূরা নম্বর ও নাম]
Target Ayah Range: [শুরু আয়াত – শেষ আয়াত]
Generation Depth: Extended
Language: Natural, conversational Bengali; "আপনি"; no em dash (U+2014) anywhere
Religious Evidence: Quran-only (no hadith, tafsir, asbab al-nuzul, scholar opinions)
Dictionary: Almaany, English interface (/en/dict/ar-en/), entry-by-entry;
            mark unverified if access is blocked; never bypass bot protection
Translation Mode: Existing Husban Universal Settings (Reader translation, currently "if")
Reference Implementation: Al-Fatiha 1:1–1:7 (v3.1 Final layout and schema)

Instructions:
1. Read canonical Arabic, word tokens, gloss, translation and context from
   quran/60d0194731042b0b/ (read-only). Do not change canonical data.
2. Check existing research and reuse stable research IDs where relevant.
3. Work one ayah or a small range at a time. Save and validate each unit
   before starting the next.
4. Generate all eight modules M01–M08 for every ayah in extensive, simple
   Bengali. Do not replace detailed analysis with short summaries.
5. Analyze every Arabic token, including particles and attached pronouns.
   Record Almaany entries with the /en/ URL, marked unverified if blocked.
6. Quran references inline. Every Arabic quote needs a Bengali meaning or
   a full verse translation resolved through the Reader.
7. Generate complete research answers (no placeholders); each record with at
   least three non-empty sections, collapsed_by_default true, status
   editorial_draft, review_required true.
8. Include business, employment, family and society examples where relevant.
9. Include reproducible mathematical or scientific observations only where
   genuinely applicable, with sources.
10. Mark each block with its kind (see section 2.2).
11. Write data/surahs, data/research, lexicon, evidence spans, index and
    manifest counts in the schema of section 10.
12. Run validate.py on the data repo and on husban-private. Record actual
    results, including failures.
13. Build the local preview (section 9.3) and check it in the browser at
    desktop and 390px width. Do not claim visual approval without this.
14. Do not set any approval or verified flag to true. Do not claim
    verification, completion, publication or integration unless performed.
15. Commit locally. Do not push. Do not run stamp_assets.py. Do not change
    the service worker, index.html version stamps, or the live site without
    explicit permission.
16. Report in Bengali: what was done, what was verified, what was not, and
    every blocker (section 14).

Required output:
- Verse analysis data for every target ayah (M01–M08).
- Lexical records for every word, with honest dictionary status.
- Complete research records and reverse indexes.
- Evidence spans and validation output (actual results).
- Local commit references and blockers.

Begin the research and generation now. Do not respond with only a plan,
a proposed structure or a progress estimate.
```

---

# MASTER PROMPT: শেষ

মূল লক্ষ্য: একটি পরস্পর-সংযুক্ত Quran Knowledge System, যার ভিত্তি Verse Analysis, Word Research, Connected Ayahs, Quranic Topics, Life Applications এবং Research Library।

**ভাষা যতটা সম্ভব সহজ, গবেষণা যতটা প্রয়োজন গভীর, প্রমাণ যাচাইযোগ্য এবং প্রতিটি আয়াতের জ্ঞান কুরআনের অন্যান্য আয়াতের সঙ্গে সংযুক্ত।**

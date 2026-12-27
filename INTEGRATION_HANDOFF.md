# Husban Tadabbur Integration Handoff — No Live Changes

This package is integration-ready but **not installed, committed, or deployed in the live Husban app**.

## Existing components

- `integration.mjs`: read-only data client; `allowDrafts` defaults to `false`.
- `staging.mjs`: standalone renderer; requires an explicit host `onNavigate(ref)` callback for same-app navigation.
- `staging.html`: isolated staging preview only.
- `test_integration.mjs`, `test_staging.py`, `test_inline.py`: automated checks.

## Recommended future integration sequence (only after explicit approval)

1. Create a separate branch in the Husban application repository.
2. Copy only the approved dataset release into a versioned static asset directory. Do not expose a private GitHub token in browser code.
3. Add a feature-flagged, read-only Tadabbur panel to the reader. Do not alter existing Quran text, translation, bookmarks, audio, search, study data, routes or service worker behavior.
4. Bridge inline ayah links through the existing hash router using `onNavigate('surah:ayah')`. Do not add separate reference buttons. Example host callback:

   ```js
   onNavigate(ref) {
     const [surah, ayah] = ref.split(':').map(Number);
     window.location.hash = `#/quran/${surah}/${ayah}`;
   }
   ```

   The reader route pattern was verified in the current `assets/app.js`; confirm the exact host-side scroll/selection behavior during the future app PR.
5. Keep draft records hidden in production. `allowDrafts: true` is restricted to local editorial/staging use.
6. Test current reader route, mobile/desktop layout, keyboard accessibility, offline caching and all existing reader flows.
7. Open a PR for review. Do not merge or deploy without explicit approval.

## Current integration test status

- Adapter data lookup, research lookup, reverse lookup, invalid IDs and default draft gate: passed.
- Staging 390px and 1280px: passed using local JSON fixture.
- Inline references (Bengali/ASCII/Arabic-Indic digits and same-surah ranges): passed.
- Live app regression, production asset hosting, actual navigation inside the deployed site and offline/service-worker tests: not run.

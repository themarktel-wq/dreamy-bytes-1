# QA: PressKit Builder: Game Fact Sheet and One-Page Press Kit Generator

**Tested**
- Playwright (Chromium) suite tools/tests/d20261205_presskit.test.js: 44 checks pass (empty form, every sample field appears in the HTML, fact sheet text, sandboxed preview, download file equals the preview, no script in the output, copy, escaping of title, tagline and features, javascript:, data:, file: and attribute-breaking URLs dropped, valid links kept, only valid screenshots kept, checklist updates, invalid email warning, persistence, reset, corrupted data, no overflow at 390 px, no console errors). Image requests to the example sample URLs fail in the test environment (no network) and are ignored by the test.

**NOT tested**
- Chromium only: not tested in Safari, Firefox or a real phone
- Images are linked by URL, never uploaded: the kit looks right only if you host them somewhere public
- The checklist reflects common press-kit advice, not a guarantee of coverage
- Not tested with real journalists or creators

State: pass

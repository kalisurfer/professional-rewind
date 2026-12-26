# Verification record

Rerun for the public-distribution candidate in the available Linux ChatGPT execution environment. Versions appear in DEPENDENCIES.md.

| Check | Result |
|---|---|
| Synthetic example schema validation | Passed |
| Explicit demo approval and content-hash check | Passed |
| Actual Inkscape synthetic standard and high-resolution export | Passed, 1080 × 1035 and 2160 × 2070 |
| Demo glyph bounding boxes and text overlap | Passed |
| Visual inspection of both demo PNGs | Passed; readable, complete content, cutoff and synthetic label, no visible clipping or collision |
| Comparison with the prior approved reusable renderer | The original implementation passed a byte-for-byte SVG regression before public attribution was added. The public template now adds credit metadata only; the new synthetic renders are pixel-identical at both PNG resolutions |
| Reusable synthetic test suite | 12 tests passed on the v1.1 package |
| Git publishing allowlist and private-file ignore checks | Passed in a temporary local repository; all 21 package files staged, expected private patterns ignored; no commit or push |
| Public package integrity and targeted private-data scan | Passed; no personal review files, known private text or values, or credentials included |
| Fresh dependency installation and macOS/Windows execution | Not tested |

Inkscape emitted GTK/Pango initialization warnings in the tested environment; both exports completed and passed subsequent checks. No claims of cross-platform pixel equivalence are made.

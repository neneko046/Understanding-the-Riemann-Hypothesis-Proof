# Mobile reader

The `mobile-reading` branch adds a reading-first layout at widths of 860 CSS pixels or less. The desktop reader and mathematical content are unchanged.

- `docs/reader-base.html` is the unmodified upstream reader blob (also usable directly).
- `docs/index.html` and `docs/reader.html` load it at the original URL and add the stylesheet and navigation script. This avoids rewriting the multi-megabyte generated file through the GitHub connector.
- `docs/mobile-reader.css` and `docs/mobile-reader.js` contain the responsive enhancements.
- The existing scrollable reading pane is intentionally retained because continuous-reading navigation uses its scroll offsets.
- The original upstream build copies the generated site from an external source tree; a rebuild may replace these files. To regenerate direct HTML without the loader, run `python tools/materialize_mobile_reader.py` in the repository after obtaining the original generated reader. This preserves the upstream content and injects only the two asset references.

Manual browser checks: at 360/390/430/768/860 CSS px, verify Contents opens the radial/tree/outline and closes on a selection; Menu exposes language and mode controls; switching languages works; direct unit links, browser Back, named results, continuous mode, and wide roadmap scrolling work; at 1024 px or above confirm the original split layout. No browser/device testing was performed as part of this commit.

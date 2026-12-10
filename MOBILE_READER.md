# Mobile reader and Pages CI

The site is assembled in GitHub Actions. Generated HTML is no longer checked into this branch. The editable mobile UI is in `web/mobile-reader.css` and `web/mobile-reader.js`; `tools/build_site.py` assembles the complete site in the ignored `_site/` directory, injecting only two asset references into the original reader. There is no client-side HTML loader.

## Source boundary

The upstream repository's `tools/docs.py` copies an already-generated site from `$RH_ROOT/rh-work/site-v1`. The original authoring inputs and generator are not all present in the public repository. Therefore the CI uses the upstream **published snapshot**, pinned to commit `82aa45e4185429f4340ac6bca69b44f0d7262910`, as a build input. This preserves all proof text, Lean links, diagrams, vendor assets, and other pages; it is not a from-scratch mathematical exposition rebuild. To adopt upstream changes, review the new snapshot and update the pinned commit in the workflow and the local instructions together.

## Local build

From the root of this fork, with Python 3 and Git:

```sh
git clone --no-checkout https://github.com/JosephZZ/Understanding-the-Riemann-Hypothesis-Proof.git _upstream
git -C _upstream sparse-checkout init --cone
git -C _upstream sparse-checkout set docs
git -C _upstream checkout --detach 82aa45e4185429f4340ac6bca69b44f0d7262910
python -m unittest discover -s tools -p test_build_site.py
python tools/build_site.py --source _upstream/docs --output _site
python -m http.server 8000 --directory _site
```

Open http://localhost:8000/ in a browser. Remove the generated `_site/` directory before rebuilding. The original upstream regeneration scripts are retained for reference; running them with the external workspace can recreate tracked-style publication outputs but is not the fork's Pages build.

## GitHub Pages

1. In the fork, enable Actions if GitHub disabled them on creation.
2. In Settings → Pages → Build and deployment, select **GitHub Actions** (not Deploy from a branch).
3. Pushes to `mobile-reading` and `main` build and publish to the same GitHub Pages URL; pull requests build without publishing. To preview the mobile branch without merging, allow `mobile-reading` in Settings → Environments → github-pages → Deployment branches and tags. After merging, remove `mobile-reading` from the push/deploy conditions if only `main` should publish.
4. Check the Actions run and its deploy job for the published URL. No Pages settings are changed by this commit.

## Mobile checks

At 360/390/430/768/860 CSS pixels, verify Contents opens the radial/tree/outline and closes on selection; Menu exposes language and mode controls; switching languages works; direct unit links, browser Back, named results, continuous mode, and wide roadmap scrolling work. At 1024 pixels and above, confirm the original split layout. The original scrollable reading pane remains because continuous reading uses its scroll offsets.

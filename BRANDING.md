# GRIM Browse - branding layer

GRIM Browse is GRIMSTAC's fork of [anomalyco/browse](https://github.com/anomalyco/browse) (MIT, (c) the OpenCode authors - see `LICENSE`):
the MCP server + Chromium extension that lets agents (GRIM CODE, GRIMSTAC Agents, any MCP client) drive the user's real browser.

| Changed | Where |
|---|---|
| Extension name "GRIM Browse", toolbar title | `public/manifest.json`, `src/background/index.ts` |
| Extension icons + logo (GRIMSTAC "G" mark) | `public/icons/` |
| README banner (generated wordmark SVGs) | `assets/banner-*.svg`, `brand/` |
| **Auto-update defaults to OFF** | `rust/crates/browse/src/update.rs` (`stored_mode`) |

**Not renamed on purpose:** the `browse` command, the `browse` MCP server name, `OPENCODE_BROWSER_*` env vars and the `@opencode/*`
dependencies - agents and MCP configs already reference them.

## Taking upstream releases, fixes and features
All GRIM-only files live in `.grim/`, `brand/`, `BRANDING.md` and a few small edits listed above, so upstream merges are normally clean.
```
.grim/sync-upstream.sh --check        # what's new upstream, latest release tag, files likely to conflict (changes nothing)
.grim/sync-upstream.sh                # merge upstream into sync/upstream-<date>, then run .grim/brand-check.sh
.grim/sync-upstream.sh --tag vX.Y.Z   # merge one specific upstream release instead of the branch tip
```
- A weekly GitHub Action (`.github/workflows/grim-sync.yml`) does the same and opens a PR to `main`; on conflicts it opens an issue instead of guessing.
- `.gitattributes` keeps GRIM's brand binaries (icons, logo, theme) if upstream edits the same files; `brand-check.sh` fails the sync if a merge ever undoes the branding.
- GRIM work goes on `main`; upstream-tracking refs (`upstream/*`, and `dev` in the OpenCode/browse forks) are never committed to.

## Must be resolved before we ship builds
1. **Update channel.** The updater (`update.rs`, `RELEASE_SERVICE`) and installers (`install`, `install.ps1`, `src/status/install.ts`,
   `rust/npm/browse.mjs`) point at upstream's `anoma.ly/release` / `opencode.ai/browse/install`. Auto-update is off by default here so a
   GRIM build cannot silently turn back into upstream; stand up our own release service (or GitHub Releases) before enabling it.
2. **Extension identity.** `public/manifest.json` carries upstream's signing `key` and `browsers.rs` hard-codes upstream's Chrome Web Store ID
   (`STORE_ID`). Sideloaded GRIM builds therefore share the official extension's ID and will clash with it. Generate our own key, update `STORE_ID`
   (or set `OPENCODE_BROWSER_STORE_ID`), and republish under a GRIMSTAC developer account.
3. Rust changes here were not compiled or tested (no `cargo` on this machine).

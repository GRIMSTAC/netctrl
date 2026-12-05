#!/usr/bin/env bash
# Fails if an upstream merge silently undid the NETCTRL layer (branding, own extension identity, no-upstream-update-channel safety).
set -u; cd "$(git rev-parse --show-toplevel)"; fail=0
chk(){ if ! grep -q -- "$2" "$1" 2>/dev/null; then echo "BRAND CHECK FAILED: $1 lacks '$2'"; fail=1; fi; }
chk public/manifest.json '"name": "NETCTRL"'
chk src/background/index.ts 'NETCTRL'
chk rust/crates/browse/src/update.rs 'unwrap_or(Mode::Off)'
chk rust/crates/browse/src/update.rs 'const RELEASE_SERVICE: &str = ""'
chk cli/src/paths.ts 'releases.netctrl.invalid'
chk public/manifest.json 'wnB/CzRHdEpISDPPgFMK8Y3kO3Y7YPgO5U1uw+dNlg5Xc9/nGKtHvbtzNhCC'
if grep -q 'afeafocngkodbmaipcngoamamfmekgfo\|mfnicocicmmlkpjnaffgihfjhdgjkdjg' cli/src/protocol.ts rust/crates/browse/src/browsers.rs 2>/dev/null; then echo "BRAND CHECK FAILED: upstream extension ID is back"; fail=1; fi
chk README.md 'NETCTRL'
[ -f public/icons/icon-128.png ] && cmp -s public/icons/icon-128.png brand/out/mark-128.png || { echo "BRAND CHECK FAILED: extension icons are not the GRIMSTAC mark"; fail=1; }
[ $fail = 0 ] && echo "brand check ok"; exit $fail

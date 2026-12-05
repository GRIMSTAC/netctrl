#!/usr/bin/env bash
# Fails if an upstream merge silently undid the GRIM layer (branding + auto-update-off safety default).
set -u; cd "$(git rev-parse --show-toplevel)"; fail=0
chk(){ if ! grep -q -- "$2" "$1" 2>/dev/null; then echo "BRAND CHECK FAILED: $1 lacks '$2'"; fail=1; fi; }
chk public/manifest.json '"name": "GRIM Browse"'
chk src/background/index.ts 'GRIM Browse'
chk rust/crates/browse/src/update.rs 'unwrap_or(Mode::Off)'
chk README.md 'GRIM Browse'
[ -f public/icons/icon-128.png ] && cmp -s public/icons/icon-128.png brand/out/mark-128.png || { echo "BRAND CHECK FAILED: extension icons are not the GRIMSTAC mark"; fail=1; }
[ $fail = 0 ] && echo "brand check ok"; exit $fail

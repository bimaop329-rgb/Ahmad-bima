#!/usr/bin/env bash
# Prepares the animation kit in a Claude Code cloud session. Safe to re-run.
# (animation-skills/kit/setup.sh is for your own Mac/Linux computer: it downloads its
# own browser and GSAP from hosts the cloud network blocks.)
set -euo pipefail
KIT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/animation-skills/kit"
cd "$KIT"
mkdir -p vendor models
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT

if [ ! -d node_modules/three ]; then
  PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1 npm install --silent --no-audit --no-fund
fi
# use the preinstalled Playwright: it matches the preinstalled Chromium, the pinned one does not
G="$(readlink -f "$(npm root -g)/playwright")"
for p in playwright playwright-core; do
  rm -rf "node_modules/$p"; ln -s "$(dirname "$G")/$p" "node_modules/$p"
done

if [ ! -s vendor/gsap.min.js ]; then
  (cd "$TMP" && npm pack gsap@3.12.5 --silent >/dev/null && tar xzf gsap-3.12.5.tgz)
  cp "$TMP/package/dist/gsap.min.js" vendor/
fi

pids=()
get() { [ -s "models/$1" ] || { curl -fsSL --retry 3 -o "models/$1.part" "$2" && mv "models/$1.part" "models/$1"; }; }
K=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
P=sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8
get kokoro-v1.0.onnx "$K/kokoro-v1.0.onnx" & pids+=($!)
get voices-v1.0.bin "$K/voices-v1.0.bin" & pids+=($!)
{ [ -s "models/$P/tokens.txt" ] || { mkdir "$TMP/p" &&
  curl -fsSL --retry 3 "https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/$P.tar.bz2" | tar xj -C "$TMP/p" &&
  rm -rf "models/$P" && mv "$TMP/p/$P" "models/$P"; }; } & pids+=($!)
{ .venv/bin/python -c 'import kokoro_onnx, sherpa_onnx, soundfile, scipy' 2>/dev/null || {
  python3 -m venv .venv && .venv/bin/python -m pip install -q numpy scipy soundfile kokoro-onnx sherpa-onnx; }; } & pids+=($!)
for p in "${pids[@]}"; do wait "$p"; done
echo ready

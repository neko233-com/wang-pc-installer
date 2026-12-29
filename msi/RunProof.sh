#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
compiler="${WANG_GATE_COMPILER:-wang}"
work=$(mktemp -d /tmp/wang-msi-proof.XXXXXX)
trap 'rm -rf -- "$work"' EXIT
export CWANG=0
unset WANG_TLS_STATIC_ARCHIVE WANG_TLS_UNWIND_ARCHIVE
"$compiler" check tests/Plan.test.wang --ownership
"$compiler" test tests/Plan.test.wang --strict -j 1
"$compiler" test tests/Plan.test.wang --strict --wbc -j 1
"$compiler" run integration/Cabinet.wang > "$work/vm.txt"
python3 -B integration/VerifyCabinet.py "$work/vm.txt"
"$compiler" check tests/ProviderEnvelope.test.wang --ownership
"$compiler" test tests/ProviderEnvelope.test.wang --strict -j 1
"$compiler" test tests/ProviderEnvelope.test.wang --strict --wbc -j 1
"$compiler" run integration/ProviderEnvelope.wang > "$work/request.txt"
python3 -B integration/VerifyProviderEnvelope.py "$work/request.txt"
"$compiler" check tests/LocalizedPlan.test.wang --ownership
"$compiler" test tests/LocalizedPlan.test.wang --strict -j 1
"$compiler" test tests/LocalizedPlan.test.wang --strict --wbc -j 1
"$compiler" check tests/LocalizedEnvelope.test.wang --ownership
"$compiler" test tests/LocalizedEnvelope.test.wang --strict -j 1
"$compiler" test tests/LocalizedEnvelope.test.wang --strict --wbc -j 1
"$compiler" run integration/LocalizedEnvelope.wang > "$work/localized.txt"
python3 -B integration/VerifyLocalizedEnvelope.py "$work/localized.txt"
"$compiler" check tests/ManagedSequence.test.wang --ownership
"$compiler" test tests/ManagedSequence.test.wang --strict -j 1
"$compiler" test tests/ManagedSequence.test.wang --strict --wbc -j 1
if [[ -n "${WANG_GATE_NATIVE_DIR:-}" ]]; then
  mkdir "$work/empty-path"
  compiler=$(command -v "$compiler")
  mkdir -p "$WANG_GATE_NATIVE_DIR"
  env PATH="$work/empty-path" CWANG=0 "$compiler" build-bin integration/Cabinet.wang --backend native --target linux --no-plugins -o "$WANG_GATE_NATIVE_DIR"
fi

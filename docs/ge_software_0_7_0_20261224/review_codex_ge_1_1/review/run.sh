#!/usr/bin/env bash
# Execute from the directory containing the nine original files and review/.
set -euo pipefail
cd "$(dirname "$0")/.."
export LC_ALL=C.UTF-8
primary=$(command -v "${PYTHON:-python}")
secondary=$(command -v "${PYTHON_ALT:-python3.13}" || true)
work=$(mktemp -d "$PWD/ge_review_XXXXXXXX")
echo "Work and results: $work"
mkdir -p "$work/review/logs" "$work/isolated"
cp -- review/*.py "$work/review/"
cp -- SHA256SUMS.txt "$work/"
expected=84391e467bd598d2dc7e27958c6191700102e090dc24fee93e9caaa998d8479e
printf '%s  %s\n' "$expected" "$work/SHA256SUMS.txt" | sha256sum --check
while read -r digest fname; do
    cp -- "$fname" "$work/"
done < "$work/SHA256SUMS.txt"
cd "$work"
sha256sum --check SHA256SUMS.txt
unzip -q geoenclosure-0.6.0.zip -d v060
unzip -q geoenclosure-1.1.0.zip -d v110
out=review/logs
"$primary" -I -S review/snapshot.py > "$out/snapshot.txt" 2>&1
pair_tests () {
    local py="$1" s="$2" w="$3" ver id
    for ver in 0.6.0 1.1.0; do
        id=060
        if [[ $ver == 1.1.0 ]]; then id=110; fi
        echo "Testing $ver on $py"
        "$py" -I -S review/offline.py "geoenclosure-$ver.zip" -m geoenclosure.selftest --backend stdlib > "$out/self$id$s.txt" 2>&1
        "$py" -I -S review/offline.py "geoenclosure-$ver.zip" review/records.py "$w" > "$out/records$id$s.txt" 2>&1
    done
    "$py" -I -S review/offline.py geoenclosure-1.1.0.zip review/numeric.py > "$out/numeric$s.txt" 2>&1
}
pair_tests "$primary" '' isolated/r312
if [[ -n $secondary && $secondary != "$primary" ]]; then
    pair_tests "$secondary" _313 isolated/r313
fi
echo "Testing rounding, expressions, regression cases and the guide"
"$primary" -I -S review/offline.py geoenclosure-1.1.0.zip fuzz_ge_1_1_0.py stdlib 20261224 4000 > "$out/fuzz.txt" 2>&1
if "$primary" -I -c "import importlib.util, sys; sys.exit(importlib.util.find_spec('numpy') is None)"; then
    "$primary" -I review/offline.py geoenclosure-1.1.0.zip review/expr.py --numpy > "$out/expr.txt" 2>&1
else
    "$primary" -I -S review/offline.py geoenclosure-1.1.0.zip review/expr.py > "$out/expr.txt" 2>&1
    echo 'Skipped optional NumPy test' >> "$out/expr.txt"
fi
"$primary" -I -S review/offline.py geoenclosure-1.1.0.zip review/regression.py > "$out/regression.txt" 2>&1
for ver in 0.6.0 1.1.0; do
    "$primary" -I -S review/offline.py "geoenclosure-$ver.zip" review/legacy.py
done > "$out/legacy.txt" 2>&1
"$primary" -I -S review/cli_cases.py > "$out/cli_cases.txt" 2>&1
echo "Testing 12 disposable copies"
"$primary" -I -S review/mutations.py > "$out/mutations_full.txt" 2>&1
echo "Review finished. Inspect observed behavior in $work/$out"

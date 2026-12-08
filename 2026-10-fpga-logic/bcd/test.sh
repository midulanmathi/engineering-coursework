#!/bin/sh
set -eu
cd "$(dirname "$0")"
build=$(mktemp -d)
trap 'rm -rf "$build"' EXIT HUP INT TERM
for div in 1 2 7 16; do
    iverilog -g2012 -s tb -Ptb.DIV="$div" -o "$build/timer" timer.sv tb.sv
    vvp "$build/timer"
done
# Deliberately break decade carry; the same checker must reject it.
sed "s/4'd0 : tens + 4'd1/4'd0 : tens/" timer.sv > "$build/mutant.sv"
iverilog -g2012 -s tb -Ptb.DIV=7 -o "$build/mutant" "$build/mutant.sv" tb.sv
if vvp "$build/mutant" > "$build/log" 2>&1; then
    printf '%s\n' 'FAIL: the checker missed a broken carry' >&2
    exit 1
fi
grep -F 'expected 10' "$build/log"
printf '%s\n' 'PASS: broken decade carry detected'

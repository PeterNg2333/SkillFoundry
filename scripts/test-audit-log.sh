#!/usr/bin/env bash
set -euo pipefail

repository=$(CDPATH= cd -P -- "$(dirname -- "$0")/.." && pwd)
skill=${1:-"$repository/skills/mc-audit-trail"}
scratch=$(mktemp -d)
logfile="$scratch/decisions with spaces.tsv"
lockdir="$logfile.lock"
trap 'rm -f -- "$logfile"; if [ -d "$lockdir" ]; then rmdir -- "$lockdir"; fi; rmdir -- "$scratch"' EXIT

append() {
	bash "$skill/scripts/log.sh" "$logfile" "$@"
}

mkdir -- "$lockdir"
if append plan blocked scope evidence open 2>/dev/null; then
	printf 'Expected a busy log append to fail\n' >&2
	exit 1
fi
[[ ! -e "$logfile" ]]
rmdir -- "$lockdir"

append plan $'compare\tbaseline' $'line 1\nline 2' '  =example()' open
append verify 'run check' 'verify result' 'check.sh' passed

mapfile -t rows < "$logfile"
header=$(cat -- "$skill/references/decision-log-template.tsv")
[[ ${#rows[@]} -eq 3 && "${rows[0]}" == "$header" ]]
[[ "${rows[1]}" == *+09:00$'\tplan\tcompare baseline\tline 1 line 2\t\'  =example()\topen' ]]
[[ "${rows[2]}" == *+09:00$'\tverify\trun check\tverify result\tcheck.sh\tpassed' ]]
[[ ! -e "$lockdir" ]]

printf 'incomplete' >> "$logfile"
before=$(cat -- "$logfile")
if append verify 'unsafe append' reason evidence open 2>/dev/null; then
	printf 'Expected an append to an incomplete log to fail\n' >&2
	exit 1
fi
[[ "$(cat -- "$logfile")" == "$before" && ! -e "$lockdir" ]]
printf 'Audit log checks passed\n'

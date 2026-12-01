#!/usr/bin/env bash
# Append a well-formed row to a SkillFoundry decision log (TSV).
# Usage: log.sh <logfile> <phase> <decision> <why> <evidence> <result>
set -euo pipefail

if [ "$#" -ne 6 ]; then
	printf 'usage: log.sh <logfile> <phase> <decision> <why> <evidence> <result>\n' >&2
	exit 1
fi

logfile="$1"
shift

logdir="$(dirname -- "$logfile")"
if [ -n "$logdir" ] && [ "$logdir" != "." ] && [ ! -d "$logdir" ]; then
	mkdir -p -- "$logdir"
fi

lockdir="$logfile.lock"
if ! mkdir -- "$lockdir" 2>/dev/null; then
	printf 'Cannot lock decision log %s\n' "$logfile" >&2
	exit 1
fi
trap 'rmdir -- "$lockdir"' EXIT
trap 'exit 130' INT
trap 'exit 143' TERM

header=$'ts\tphase\tdecision\twhy\tevidence\tresult'
prefix=""
if [ -s "$logfile" ]; then
	IFS= read -r existing_header < "$logfile"
	if [ "${existing_header%$'\r'}" != "$header" ]; then
		printf 'Invalid decision log header in %s\n' "$logfile" >&2
		exit 1
	fi
	if [ -n "$(tail -c 1 -- "$logfile")" ]; then
		printf 'Incomplete final row in %s\n' "$logfile" >&2
		exit 1
	fi
else
	prefix="$header"$'\n'
fi

ts="$(TZ=JST-9 date +%Y-%m-%dT%H:%M:%S+09:00)"
# Strip tabs/newlines/CR so cells stay on one line, and prefix any cell
# whose first char a spreadsheet would parse as a formula (=, +, -, @)
# with a single quote. The skill expects this log to be read in
# spreadsheets, so attacker-controlled evidence (PR titles, filenames,
# generated text) must not become formula execution when a reviewer
# opens the file.
clean() {
	local v
	v=$(printf '%s' "$1" | tr '\t\n\r' '   ')
	if [[ "$v" =~ ^[[:space:]]*[=+@-] ]]; then
		printf "'%s" "$v"
	else
		printf '%s' "$v"
	fi
}
printf '%s%s\t%s\t%s\t%s\t%s\t%s\n' \
	"$prefix" "$ts" "$(clean "$1")" "$(clean "$2")" "$(clean "$3")" "$(clean "$4")" "$(clean "$5")" \
	>> "$logfile"

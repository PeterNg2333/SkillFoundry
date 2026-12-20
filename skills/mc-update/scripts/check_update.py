"""Check locally installed SkillFoundry skills against GitHub versions."""

import argparse
import base64
from collections import Counter
import json
import os
from pathlib import Path
import re
import sys
import urllib.error
import urllib.request


DEFAULT_REPO = "PeterNg2333/SkillFoundry"
DEFAULT_BRANCH = "main"
REPO_PATTERN = re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+\Z")
BRANCH_PATTERN = re.compile(r"[A-Za-z0-9._/-]+\Z")

__all__ = [
    "DEFAULT_BRANCH",
    "DEFAULT_REPO",
    "classify_compare",
    "classify_skill",
    "default_roots",
    "discover_installed_skills",
    "fetch_comparisons",
    "fetch_github_state",
    "format_report",
    "github_get_json",
    "load_installed_skill",
    "read_json_file",
    "skill_touched_by_files",
]


def default_roots():
    home = Path.home()
    codex_home = Path(os.environ.get("CODEX_HOME", home / ".codex"))
    candidates = [
        codex_home / "skills",
        home / ".agents" / "skills",
        home / ".gemini" / "config" / "skills",
    ]
    roots = []
    seen = set()
    for candidate in candidates:
        resolved = candidate.expanduser().resolve()
        if resolved not in seen:
            seen.add(resolved)
            roots.append(resolved)
    return roots


def read_json_file(path):
    if not path.is_file():
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None


def load_installed_skill(entry, root_path, selected=None):
    if not entry.is_dir():
        return None
    manifest = read_json_file(entry / "distribution.json")
    if not isinstance(manifest, dict):
        return None
    name = manifest.get("name")
    source_path = manifest.get("sourcePath", "")
    if not name or not str(source_path).startswith("skills/"):
        return None
    if selected is not None and name not in selected:
        return None
    receipt = read_json_file(entry / ".installation.json") or {}
    return {
        "root": str(root_path),
        "path": str(entry),
        "name": name,
        "version": manifest.get("version"),
        "platform": manifest.get("platform"),
        "sourcePath": source_path,
        "sourceRevision": manifest.get("sourceRevision"),
        "sourceDirty": bool(manifest.get("sourceDirty")),
        "installedAt": receipt.get("installedAt"),
        "sha256": receipt.get("sha256"),
    }


def discover_installed_skills(roots, only_skills=None):
    selected = set(only_skills) if only_skills else None
    found = []
    for root in roots:
        root_path = Path(root).expanduser().resolve()
        if not root_path.is_dir():
            continue
        entries = sorted(root_path.iterdir(), key=lambda item: item.name)
        loaded = [load_installed_skill(entry, root_path, selected) for entry in entries]
        found.extend(item for item in loaded if item is not None)
    return found


def github_get_json(url, token=None, allow_404=False):
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "SkillFoundry-update-check",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as error:
        if allow_404 and error.code == 404:
            return None
        raise


def fetch_github_state(repo, branch=DEFAULT_BRANCH, token=None, fetcher=github_get_json):
    base = f"https://api.github.com/repos/{repo}"
    commit = fetcher(f"{base}/commits/{branch}", token=token, allow_404=False)
    release = fetcher(f"{base}/releases/latest", token=token, allow_404=True)
    version_payload = fetcher(f"{base}/contents/VERSION?ref={branch}", token=token, allow_404=True)
    repo_version = None
    if version_payload and version_payload.get("content"):
        repo_version = base64.b64decode(version_payload["content"]).decode("utf-8").strip()
    release_info = None
    if release:
        tag = release.get("tag_name") or ""
        release_info = {
            "tag": tag,
            "version": tag.removeprefix("v"),
            "url": release.get("html_url"),
            "publishedAt": release.get("published_at"),
            "assets": [asset.get("name") for asset in release.get("assets", []) if asset.get("name")],
        }
    commit_details = commit.get("commit", {})
    message_lines = (commit_details.get("message") or "").splitlines()
    return {
        "repo": repo,
        "branch": branch,
        "repoVersion": repo_version,
        "headSha": commit.get("sha"),
        "headDate": (commit_details.get("committer") or {}).get("date"),
        "headMessage": message_lines[0] if message_lines else "",
        "latestRelease": release_info,
    }


def fetch_comparisons(repo, head_sha, installed, token=None, fetcher=github_get_json):
    if not head_sha:
        return {}
    base = f"https://api.github.com/repos/{repo}"
    revisions = sorted({
        item["sourceRevision"]
        for item in installed
        if item.get("sourceRevision") and item["sourceRevision"] != head_sha and not item.get("sourceDirty")
    })
    comparisons = {}
    for rev in revisions:
        try:
            comparisons[rev] = fetcher(f"{base}/compare/{rev}...{head_sha}", token=token, allow_404=True)
        except (urllib.error.URLError, urllib.error.HTTPError, OSError, json.JSONDecodeError):
            comparisons[rev] = None
    return comparisons


def skill_touched_by_files(skill_name, source_path, changed_files):
    prefixes = [source_path.rstrip("/") + "/"]
    if skill_name == "maintainable-code":
        prefixes.append("checker/")
    return any(
        any(filename.startswith(prefix) for prefix in prefixes)
        for filename in changed_files
    )


def classify_compare(installed, remote, compare):
    installed_rev = installed["sourceRevision"]
    if compare is None:
        return {
            "status": "local-ahead-or-unpushed",
            "reason": f"Installed revision {installed_rev[:7]} was not found on {remote['repo']}",
        }
    compare_status = compare.get("status")
    if compare_status == "behind":
        return {
            "status": "local-ahead-or-unpushed",
            "reason": f"Installed revision {installed_rev[:7]} is ahead of {remote['branch']}",
        }
    if compare_status not in {"ahead", "diverged"}:
        return {"status": "unknown", "reason": f"Unexpected compare state: {compare_status}"}

    changed_files = [item.get("filename", "") for item in compare.get("files", [])]
    ahead_by = compare.get("ahead_by", 0)
    if skill_touched_by_files(installed["name"], installed["sourcePath"], changed_files):
        return {
            "status": "update-available",
            "reason": f"{remote['branch']} is ahead by {ahead_by} commit(s) and changed {installed['sourcePath']}",
        }
    return {
        "status": "repo-ahead-skill-unchanged",
        "reason": f"{remote['branch']} is ahead by {ahead_by} commit(s); {installed['sourcePath']} is unchanged",
    }


def classify_skill(installed, remote, comparisons):
    release = remote.get("latestRelease")
    head_sha = remote.get("headSha")
    installed_rev = installed.get("sourceRevision")

    if installed.get("sourceDirty"):
        return {"status": "dirty-local", "reason": "Installed from an uncommitted working tree"}
    if release and release.get("version") and installed.get("version") != release["version"]:
        return {
            "status": "release-available",
            "reason": f"GitHub release {release['tag']} differs from installed {installed.get('version')}",
        }
    if not installed_rev or not head_sha:
        return {"status": "unknown", "reason": "Missing installed or remote source revision"}
    if installed_rev == head_sha:
        return {"status": "up-to-date", "reason": f"Matches {remote['branch']} at {head_sha[:7]}"}
    return classify_compare(installed, remote, comparisons.get(installed_rev))


def format_report(remote, results):
    release = remote.get("latestRelease")
    release_label = f"{release['tag']} ({release['url']})" if release else "none published"
    head_short = str(remote.get("headSha") or "unknown")[:7]
    lines = [
        f"GitHub: {remote['repo']} ({remote['branch']})",
        f"Remote VERSION: {remote.get('repoVersion', 'unknown')} | HEAD: {head_short} | Latest release: {release_label}",
    ]
    if remote.get("headMessage"):
        lines.append(f"HEAD commit: {remote['headMessage']}")
    if not results:
        lines.append("No installed SkillFoundry skills found in the scanned roots.")
        return "\n".join(lines)

    counts = Counter(item["status"] for item in results)
    summary = ", ".join(f"{status}={counts[status]}" for status in sorted(counts))
    lines.extend([
        f"Scanned {len(results)} installation(s): {summary}",
        "",
        "ROOT | SKILL | VERSION | REV | STATUS | DETAIL",
        "--- | --- | --- | --- | --- | ---",
    ])
    rows = [
        f"{item['root']} | {item['name']} | {item.get('version', 'unknown')} | "
        f"{str(item.get('sourceRevision') or 'none')[:7]} | {item['status']} | {item['reason']}"
        for item in results
    ]
    lines.extend(rows)
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", default=DEFAULT_REPO, help="GitHub OWNER/REPO to check")
    parser.add_argument("--branch", default=DEFAULT_BRANCH, help="GitHub branch to compare against")
    parser.add_argument("--roots", nargs="+", help="Skill installation directories to scan")
    parser.add_argument("--skill", action="append", dest="skills", help="Limit check to a specific skill name")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON report")
    options = parser.parse_args()

    if not REPO_PATTERN.fullmatch(options.repo):
        parser.error("Use --repo OWNER/REPOSITORY")
    if not BRANCH_PATTERN.fullmatch(options.branch):
        parser.error("Use a valid branch name for --branch")

    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    roots = [Path(item) for item in options.roots] if options.roots else default_roots()
    installed = discover_installed_skills(roots, only_skills=options.skills)

    try:
        remote = fetch_github_state(options.repo, options.branch, token=token)
    except (urllib.error.URLError, urllib.error.HTTPError, OSError, json.JSONDecodeError) as error:
        print(f"Error querying GitHub {options.repo}: {error}", file=sys.stderr)
        sys.exit(2)

    comparisons = fetch_comparisons(options.repo, remote.get("headSha"), installed, token=token)
    results = [{**item, **classify_skill(item, remote, comparisons)} for item in installed]

    if options.as_json:
        print(json.dumps({"remote": remote, "installed": results}, indent=2))
    else:
        print(format_report(remote, results))


if __name__ == "__main__":
    main()

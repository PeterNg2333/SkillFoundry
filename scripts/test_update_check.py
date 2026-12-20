"""Exercise GitHub version checking and installed-skill status classification."""

import base64
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest


SCRIPT_PATH = Path(__file__).resolve().parent.parent / "skills" / "mc-update" / "scripts" / "check_update.py"
SPEC = importlib.util.spec_from_file_location("check_update", SCRIPT_PATH)
CHECK_UPDATE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CHECK_UPDATE)


class UpdateCheckTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="skill-update-test-")
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name).resolve()

    def write_installed_skill(self, root, manifest, receipt=None):
        skill_dir = root / manifest["name"]
        skill_dir.mkdir(parents=True)
        (skill_dir / "SKILL.md").write_text(f"# {manifest['name']}\n", encoding="utf-8")
        (skill_dir / "distribution.json").write_text(json.dumps(manifest), encoding="utf-8")
        if receipt is not None:
            (skill_dir / ".installation.json").write_text(json.dumps(receipt), encoding="utf-8")
        return skill_dir

    def test_discover_installed_skills_filters_non_skillfoundry_and_by_name(self):
        skill_root = self.root / "skills"
        manifests = [
            {
                "schemaVersion": 1,
                "name": "mc-implement",
                "version": "0.3.1-workflow.16",
                "platform": "any",
                "sourcePath": "skills/mc-implement",
                "sourceRevision": "aaa1111",
                "sourceDirty": False,
            },
            {
                "schemaVersion": 1,
                "name": "maintainable-code",
                "version": "0.3.1-workflow.16",
                "platform": "windows-amd64",
                "sourcePath": "skills/maintainable-code",
                "sourceRevision": "bbb2222",
                "sourceDirty": False,
            },
        ]
        for item in manifests:
            self.write_installed_skill(skill_root, item, {"sha256": f"hash-{item['name']}"})
        other = skill_root / "third-party"
        other.mkdir(parents=True)
        (other / "SKILL.md").write_text("# external\n", encoding="utf-8")

        cases = [
            ("all", None, sorted(item["name"] for item in manifests)),
            ("filtered", [manifests[0]["name"]], [manifests[0]["name"]]),
        ]
        for label, only_skills, expected_names in cases:
            with self.subTest(case=label):
                found = CHECK_UPDATE.discover_installed_skills([skill_root], only_skills=only_skills)
                self.assertEqual([item["name"] for item in found], expected_names)

    def test_fetch_github_state_parses_commit_version_and_optional_release(self):
        repo = "Owner/SkillFoundry"
        branch = "main"
        version_text = "0.3.1"
        head_sha = "1234567890abcdef"
        commit_subject = "Add update check"
        release_tag = "v0.3.1"
        release_asset = f"mc-update-{version_text}-any.zip"

        cases = [
            (
                "with-release",
                {
                    "tag_name": release_tag,
                    "html_url": f"https://github.com/{repo}/releases/tag/{release_tag}",
                    "published_at": "2026-12-20T00:00:00Z",
                    "assets": [{"name": release_asset}],
                },
                version_text,
            ),
            ("no-release", None, None),
        ]
        for label, release_payload, expected_release_version in cases:
            with self.subTest(case=label):
                responses = {
                    f"https://api.github.com/repos/{repo}/commits/{branch}": {
                        "sha": head_sha,
                        "commit": {
                            "message": f"{commit_subject}\n\nDetails",
                            "committer": {"date": "2026-12-20T00:00:00Z"},
                        },
                    },
                    f"https://api.github.com/repos/{repo}/releases/latest": release_payload,
                    f"https://api.github.com/repos/{repo}/contents/VERSION?ref={branch}": {
                        "content": base64.b64encode(f"{version_text}\n".encode("utf-8")).decode("ascii"),
                    },
                }

                def fake_fetch(url, token=None, allow_404=False):
                    return responses[url]

                state = CHECK_UPDATE.fetch_github_state(repo, branch, fetcher=fake_fetch)
                self.assertEqual(state["repo"], repo)
                self.assertEqual(state["branch"], branch)
                self.assertEqual(state["repoVersion"], version_text)
                self.assertEqual(state["headSha"], head_sha)
                self.assertEqual(state["headMessage"], commit_subject)
                actual_release = state["latestRelease"]
                actual_version = actual_release["version"] if actual_release else None
                actual_assets = actual_release["assets"] if actual_release else None
                expected_assets = [release_asset] if expected_release_version else None
                self.assertEqual(actual_version, expected_release_version)
                self.assertEqual(actual_assets, expected_assets)

    def test_classify_skill_status_cases(self):
        head_sha = "fffffff1111111"
        old_sha = "aaaaaaa0000000"
        unpushed_sha = "bbbbbbb0000000"
        base_remote = {
            "repo": "Owner/SkillFoundry",
            "branch": "main",
            "headSha": head_sha,
            "latestRelease": None,
        }

        cases = [
            (
                "matches-head",
                {"name": "mc-review", "version": "0.3.1-workflow.16", "sourcePath": "skills/mc-review",
                 "sourceRevision": head_sha, "sourceDirty": False},
                base_remote,
                {},
                "up-to-date",
            ),
            (
                "dirty-local-build",
                {"name": "mc-review", "version": "0.3.1-workflow.16", "sourcePath": "skills/mc-review",
                 "sourceRevision": head_sha, "sourceDirty": True},
                base_remote,
                {},
                "dirty-local",
            ),
            (
                "newer-github-release",
                {"name": "mc-review", "version": "0.3.0", "sourcePath": "skills/mc-review",
                 "sourceRevision": old_sha, "sourceDirty": False},
                {**base_remote, "latestRelease": {"tag": "v0.3.1", "version": "0.3.1"}},
                {},
                "release-available",
            ),
            (
                "skill-files-changed-upstream",
                {"name": "mc-review", "version": "0.3.1-workflow.5", "sourcePath": "skills/mc-review",
                 "sourceRevision": old_sha, "sourceDirty": False},
                base_remote,
                {old_sha: {"status": "ahead", "ahead_by": 2, "files": [{"filename": "skills/mc-review/SKILL.md"}]}},
                "update-available",
            ),
            (
                "checker-changed-updates-maintainable-code",
                {"name": "maintainable-code", "version": "0.3.1-explicit.1",
                 "sourcePath": "skills/maintainable-code", "sourceRevision": old_sha, "sourceDirty": False},
                base_remote,
                {old_sha: {"status": "ahead", "ahead_by": 1, "files": [{"filename": "checker/src/main.rs"}]}},
                "update-available",
            ),
            (
                "unrelated-files-changed-upstream",
                {"name": "mc-review", "version": "0.3.1-workflow.5", "sourcePath": "skills/mc-review",
                 "sourceRevision": old_sha, "sourceDirty": False},
                base_remote,
                {old_sha: {"status": "ahead", "ahead_by": 3, "files": [{"filename": "skills/mc-ship/SKILL.md"}]}},
                "repo-ahead-skill-unchanged",
            ),
            (
                "unpushed-local-commit",
                {"name": "mc-review", "version": "0.3.1-workflow.16", "sourcePath": "skills/mc-review",
                 "sourceRevision": unpushed_sha, "sourceDirty": False},
                base_remote,
                {unpushed_sha: None},
                "local-ahead-or-unpushed",
            ),
            (
                "missing-revision",
                {"name": "mc-review", "version": "0.3.1-workflow.16", "sourcePath": "skills/mc-review",
                 "sourceRevision": None, "sourceDirty": False},
                base_remote,
                {},
                "unknown",
            ),
        ]
        for label, installed, remote, comparisons, expected_status in cases:
            with self.subTest(case=label):
                verdict = CHECK_UPDATE.classify_skill(installed, remote, comparisons)
                self.assertEqual(verdict["status"], expected_status)


if __name__ == "__main__":
    unittest.main()

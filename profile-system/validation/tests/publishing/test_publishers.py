"""Exercise the real shared publisher against an isolated local Git remote."""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[4]
PUBLISHER = ROOT / "scripts/publish-profile-files.sh"
SKYLINE = "profile-system/generated/contribution-universe/skyline/skyline.svg"
CITY = "profile-system/generated/contribution-universe/city/contribution-city.svg"
SVG = '<svg xmlns="http://www.w3.org/2000/svg"><title>Test fixture</title></svg>\n'
IDENTITY = "Brajesh Kumar|brajesh31.work@gmail.com|Brajesh Kumar|brajesh31.work@gmail.com"


class PublisherTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.remote = self.root / "remote.git"
        self.work = self.root / "work"
        self.env = os.environ.copy()
        self.env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull)
        for key in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE"):
            self.env.pop(key, None)
        self.run_cmd(["git", "init", "--bare", "--initial-branch=main", str(self.remote)], self.root)
        self.run_cmd(["git", "clone", str(self.remote), str(self.work)], self.root)
        self.git("config", "user.name", "Fixture")
        self.git("config", "user.email", "fixture@example.invalid")
        (self.work / "scripts").mkdir()
        shutil.copyfile(PUBLISHER, self.work / "scripts/publish-profile-files.sh")
        self.write(SKYLINE, SVG)
        self.write(CITY, SVG)
        self.git("add", ".")
        self.git("commit", "-m", "fixture")
        self.git("push", "origin", "main")
        self.base = self.head()

    def run_cmd(self, args, cwd=None, check=True):
        result = subprocess.run(args, cwd=cwd or self.work, env=self.env,
                                text=True, capture_output=True, timeout=60)
        if check and result.returncode:
            self.fail(f"{args}: {result.stdout}\n{result.stderr}")
        return result

    def git(self, *args):
        return self.run_cmd(["git", *args]).stdout.strip()

    def head(self):
        return self.git("rev-parse", "HEAD")

    def remote_head(self):
        return self.run_cmd(["git", "--git-dir", str(self.remote),
                             "rev-parse", "refs/heads/main"], self.root).stdout.strip()

    def write(self, path, content):
        target = self.work / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")

    def publish(self, *paths, success=True):
        result = self.run_cmd(["bash", "scripts/publish-profile-files.sh", *paths],
                              check=False)
        self.assertEqual(result.returncode == 0, success,
                         result.stdout + result.stderr)
        return result

    def test_no_change(self):
        result = self.publish(SKYLINE, CITY)
        self.assertIn("Generated files unchanged", result.stdout)
        self.assertEqual(self.head(), self.base)
        self.assertEqual(self.remote_head(), self.base)

    def test_changes_one_file_per_commit_and_identity(self):
        for path in (SKYLINE, CITY):
            self.write(path, SVG.replace("fixture", path))
        self.publish(SKYLINE, CITY)
        commits = self.git("rev-list", "--reverse", f"{self.base}..HEAD").splitlines()
        self.assertEqual(len(commits), 2)
        self.assertEqual(self.remote_head(), self.head())
        for sha, path in zip(commits, (SKYLINE, CITY)):
            self.assertEqual(self.git("show", "--format=", "--name-only", sha), path)
            self.assertEqual(self.git("show", "-s", "--format=%an|%ae|%cn|%ce", sha), IDENTITY)
        self.publish(SKYLINE, CITY)
        self.assertEqual(self.head(), commits[-1])

    def test_rejects_retired_and_unknown_destinations(self):
        for path in ("output/obsolete.svg", "profile-system/generated/github-insights/metrics/metrics-core.svg",
                     "profile-system/generated/coding-activity/productive-time/productive-time.svg",
                     "profile-system/generated/achievement-milestones/old/dark/visual.svg"):
            self.write(path, SVG)
            self.publish(path, success=False)
            self.assertEqual(self.remote_head(), self.base)

    def test_rejects_invalid_svg(self):
        self.write(SKYLINE, "<html>not an svg</html>")
        self.publish(SKYLINE, success=False)
        self.assertEqual(self.remote_head(), self.base)

    def test_rejects_symlink_and_staged_changes(self):
        (self.work / SKYLINE).unlink()
        (self.work / SKYLINE).symlink_to(self.work / CITY)
        self.publish(SKYLINE, success=False)
        self.git("restore", SKYLINE)
        self.write("unrelated.txt", "staged")
        self.git("add", "unrelated.txt")
        self.publish(CITY, success=False)
        self.assertEqual(self.remote_head(), self.base)


if __name__ == "__main__":
    unittest.main()

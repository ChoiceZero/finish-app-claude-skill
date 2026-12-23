import datetime
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / "skills/finish-app/scripts"))
import release


def tag(tags, channel, bump="patch", head=(), **kw):
    return release.plan(tags, head, channel, bump, **kw)


class Plan(unittest.TestCase):
    def setUp(self):
        release.PREFIX = "v"
        self.addCleanup(setattr, release, "PREFIX", "")

    def test_no_prefix(self):
        release.PREFIX = ""
        self.check(["0.0.1", "v0.0.9"], "beta", "0.0.2-beta.1", "0.0.1")

    def check(self, tags, channel, version, previous, bump="patch"):
        got = tag(tags, channel, bump)
        self.assertEqual((got["tag"], got["previous"]), (version, previous))

    def test_first(self):
        self.check([], "stable", "v0.0.1", "")
        self.check([], "beta", "v0.0.1-beta.1", "")

    def test_stable_notes_skip_prereleases(self):
        self.check(["v0.0.1", "v0.0.2-beta.1", "v0.0.2-beta.2"], "stable", "v0.0.2", "v0.0.1")
        self.check(["v0.0.1-beta.1"], "stable", "v0.0.1", "")

    def test_prerelease_counts_from_last_prerelease(self):
        self.check(["v0.0.1", "v0.0.2-beta.1"], "beta", "v0.0.2-beta.2", "v0.0.2-beta.1")
        self.check(["v0.0.1", "v0.0.1-beta.3"], "beta", "v0.0.2-beta.1", "v0.0.1-beta.3")
        self.check(["v0.0.1"], "nightly", "v0.0.2-nightly.1", "v0.0.1")

    def test_numeric_order(self):
        self.check(["v0.0.9", "v0.0.10"], "stable", "v0.0.11", "v0.0.10")
        self.check(["v0.0.1-beta.9", "v0.0.1-beta.10"], "beta", "v0.0.1-beta.11", "v0.0.1-beta.10")

    def test_bumps_and_pending(self):
        self.check(["v0.3.4"], "stable", "v1.0.0", "v0.3.4", "major")
        self.check(["v0.0.1", "v0.1.0-beta.1"], "beta", "v0.1.0-beta.2", "v0.1.0-beta.1")
        self.check(["v0.0.1", "v0.1.0-beta.1"], "stable", "v0.1.0", "v0.0.1")

    def test_channels_and_junk_tags(self):
        self.check(["latest", "v1", "v0.0.1", "v0.0.2-beta.4"], "nightly", "v0.0.2-nightly.1", "v0.0.1")

    def test_skip(self):
        self.assertEqual(tag(["v0.0.1"], "stable", head=["v0.0.1"])["skip"], "true")
        self.assertEqual(tag(["v0.0.1"], "nightly", head=["v0.0.1"])["skip"], "true")
        self.assertEqual(tag(["v0.0.1-beta.1"], "stable", head=["v0.0.1-beta.1"])["skip"], "false")
        self.assertEqual(tag(["v0.0.1-beta.1"], "beta", "minor", ["v0.0.1-beta.1"])["skip"], "false")

    def test_calver(self):
        release.SCHEME = "calver"
        self.addCleanup(setattr, release, "SCHEME", "semver")
        day = datetime.date(2026, 2, 1)
        self.assertEqual(tag(["v2026.1.7"], "stable", today=day)["tag"], "v2026.2.1")
        self.assertEqual(tag(["v2026.2.1"], "stable", today=day)["tag"], "v2026.2.2")


class Notes(unittest.TestCase):
    prs = [{"number": n, "title": f"T{n}", "url": f"u/{n}", "author": {"login": "a"},
            "mergeCommit": {"oid": f"s{n}"}, "headRefName": "topic", "isCrossRepository": False} for n in (1, 2)]

    def test_only_prs_in_range(self):
        text = release.render(self.prs, {"s2"}, ["T2 (s2)"], "v2", "v1", "R")
        self.assertIn("- T2 by @a in u/2", text)
        self.assertNotIn("T1", text)
        self.assertIn("R/compare/v1...v2", text)

    def test_promotion_pr_is_not_a_change(self):
        promotion = {**self.prs[0], "headRefName": "main"}
        fork = {**self.prs[1], "headRefName": "main", "isCrossRepository": True}
        text = release.render([promotion, fork], {"s1", "s2"}, [], "v2", "v1", "R")
        self.assertNotIn("T1", text)
        self.assertIn("T2", text)

    def test_commits_without_prs(self):
        self.assertIn("- direct (abc)", release.render(self.prs, set(), ["direct (abc)"], "v2", "", "R"))


if __name__ == "__main__":
    unittest.main()

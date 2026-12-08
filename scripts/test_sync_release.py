import unittest
from sync_release import PACKAGES, ROOT, plan


def release_for(package, version="9.0.0"):
    tag = f"v{version}"
    assets = []
    for i, pattern in enumerate(PACKAGES[package][1], 1):
        name = pattern.format(version=version)
        assets.append({
            "name": name, "state": "uploaded", "digest": f"sha256:{i:064x}",
            "browser_download_url": f"https://github.com/gerardsoftware/{package}/releases/download/{tag}/{name}",
        })
    return {"tag_name": tag, "draft": False, "prerelease": False, "assets": assets}


class SyncReleaseTest(unittest.TestCase):
    def recipe(self, package):
        return (ROOT / PACKAGES[package][0]).read_text()

    def test_cask(self):
        recipe = self.recipe("gcode")
        version, updated = plan("gcode", recipe, release_for("gcode"))
        self.assertEqual(version, "9.0.0")
        self.assertIn('version "9.0.0"', updated)
        self.assertIn(f'sha256 "{1:064x}"', updated)
        self.assertIn('G-Code-#{version}-arm64.dmg', updated)

    def test_formula_all_platforms(self):
        recipe = self.recipe("agentsrc")
        release = release_for("agentsrc")
        version, updated = plan("agentsrc", recipe, release)
        self.assertEqual(version, "9.0.0")
        for asset in release["assets"]:
            self.assertIn(asset["browser_download_url"], updated)
            self.assertIn(asset["digest"][7:], updated)
        self.assertEqual(plan("agentsrc", updated, release), (version, updated))

    def test_no_downgrade(self):
        recipe = self.recipe("gcode")
        self.assertEqual(plan("gcode", recipe, release_for("gcode", "0.0.0"))[1], recipe)

    def test_incomplete_or_untrusted_release(self):
        for mutation in (
            lambda release: release["assets"].pop(),
            lambda release: release["assets"][0].update(digest=None),
            lambda release: release["assets"][0].update(browser_download_url="https://example.com/a"),
            lambda release: release["assets"][0].update(state="new"),
            lambda release: release.update(prerelease=True),
            lambda release: release.update(tag_name="v9.0.0-beta"),
        ):
            release = release_for("agentsrc")
            mutation(release)
            with self.subTest(release=release), self.assertRaises(ValueError):
                plan("agentsrc", self.recipe("agentsrc"), release)


if __name__ == "__main__":
    unittest.main()

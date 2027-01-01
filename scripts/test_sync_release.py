import unittest
from sync_release import discover, ROOT, plan, request_for

ASSETS = {
    "gcode": {"macos-arm64": "G-Code-{version}-arm64.dmg"},
    "agentsrc": {platform: "agentsrc-v{version}-" + platform + ".tar.gz"
                 for platform in ("macos-arm64", "macos-x64", "linux-arm64", "linux-x64")},
}


def request_for_release(package, version="9.0.0", mapping=None):
    return {"schema": 2, "package": package, "repository": f"gerardsoftware/{package}",
            "version": version, "assets": {p: name.format(version=version)
                                           for p, name in (mapping or ASSETS[package]).items()}}


def release_for(request):
    tag = "v" + request["version"]
    return {"tag_name": tag, "draft": False, "prerelease": False,
            "assets": [{"name": name, "state": "uploaded", "digest": f"sha256:{i:064x}",
                        "browser_download_url": f"https://github.com/{request['repository']}/releases/download/{tag}/{name}"}
                       for i, name in enumerate(request["assets"].values(), 1)]}


class SyncReleaseTest(unittest.TestCase):
    def recipe(self, package):
        return (ROOT / discover()[package]).read_text()

    def test_discovery_and_legacy_dispatch(self):
        packages = discover()
        self.assertEqual(packages["gcode"], "Casks/gcode.rb")
        self.assertEqual(packages["agentsrc"], "Formula/agentsrc.rb")
        self.assertEqual(request_for({"package": "gcode"}, packages), ("gcode", None))

    def test_cask_and_formula_explicit_and_fallback(self):
        for package in ASSETS:
            request = request_for_release(package)
            release = release_for(request)
            recipe = self.recipe(package)
            with self.subTest(package=package):
                version, updated = plan(package, recipe, release, request)
                self.assertEqual(version, "9.0.0")
                self.assertIn('version "9.0.0"', updated)
                for asset in release["assets"]:
                    self.assertIn(asset["digest"][7:], updated)
                    expected = asset["browser_download_url"].replace("9.0.0", "#{version}") if package == "gcode" else asset["browser_download_url"]
                    self.assertIn(expected, updated)
                self.assertEqual(plan(package, recipe, release), (version, updated))
                self.assertEqual(plan(package, updated, release, request), (version, updated))

    def test_explicit_filenames_replace_existing_names(self):
        request = request_for_release("gcode", mapping={"macos-arm64": "Desktop-{version}.dmg"})
        version, updated = plan("gcode", self.recipe("gcode"), release_for(request), request)
        self.assertEqual(version, "9.0.0")
        self.assertIn("Desktop-#{version}.dmg", updated)
        next_request = request_for_release("gcode", "9.1.0", {"macos-arm64": "Desktop-{version}.dmg"})
        self.assertEqual(plan("gcode", updated, release_for(next_request))[0], "9.1.0")

    def test_no_downgrade_or_stale_event(self):
        recipe = self.recipe("gcode")
        request = request_for_release("gcode", "0.0.0")
        self.assertEqual(plan("gcode", recipe, release_for(request), request)[1], recipe)
        self.assertEqual(plan("gcode", recipe, release_for(request_for_release("gcode")), request)[1], recipe)

    def test_mismatched_request(self):
        for mutate in (
            lambda r: r.update(repository="gerardsoftware/agentsrc"),
            lambda r: r.update(package="agentsrc"),
            lambda r: r.update(version="99.0.0"),
            lambda r: r.update(assets={"macos-x64": "other.dmg"}),
        ):
            request = request_for_release("gcode")
            release = release_for(request)
            mutate(request)
            with self.subTest(request=request), self.assertRaises(ValueError):
                plan("gcode", self.recipe("gcode"), release, request)

    def test_invalid_payload(self):
        for mutate in (
            lambda r: r.update(package="../gcode"),
            lambda r: r.update(version="1.2.3-beta"),
            lambda r: r.update(assets={"macos-arm64": "../bad"}),
            lambda r: r.update(assets={"macos-arm64": 'x"#{evil}'}),
            lambda r: r.update(assets={"macos-arm64": "x", "macos-x64": "x"}),
            lambda r: r.update(assets={"windows": "x"}),
        ):
            request = request_for_release("gcode")
            mutate(request)
            with self.subTest(request=request), self.assertRaises(ValueError):
                request_for(request, discover())

    def test_incomplete_or_untrusted_release(self):
        for mutation in (
            lambda release: release["assets"].pop(),
            lambda release: release["assets"].append(release["assets"][0]),
            lambda release: release["assets"][0].update(digest=None),
            lambda release: release["assets"][0].update(browser_download_url="https://example.com/a"),
            lambda release: release["assets"][0].update(state="new"),
            lambda release: release.update(prerelease=True),
            lambda release: release.update(tag_name="v9.0.0-beta"),
        ):
            request = request_for_release("agentsrc")
            release = release_for(request)
            mutation(release)
            with self.subTest(release=release), self.assertRaises(ValueError):
                plan("agentsrc", self.recipe("agentsrc"), release, request)


if __name__ == "__main__":
    unittest.main()

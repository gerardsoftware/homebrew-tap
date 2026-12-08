"""Update a single Homebrew recipe from its project's GitHub release metadata."""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
VERSION = re.compile(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)")
PACKAGES = {
    "gcode": ("Casks/gcode.rb", ("G-Code-{version}-arm64.dmg",)),
    "agentsrc": ("Formula/agentsrc.rb", tuple(
        "agentsrc-v{version}-" + platform + ".tar.gz"
        for platform in ("macos-arm64", "macos-x64", "linux-arm64", "linux-x64")
    )),
}


def plan(package, recipe, release):
    if release.get("draft") is not False or release.get("prerelease") is not False:
        raise ValueError("not a published stable release")
    tag = release.get("tag_name", "")
    if not tag.startswith("v") or not VERSION.fullmatch(tag[1:]):
        raise ValueError("expected a stable vMAJOR.MINOR.PATCH tag")
    version = tag[1:]
    current, = re.findall(r'^  version "([0-9.]+)"$', recipe, re.MULTILINE)
    if not VERSION.fullmatch(current):
        raise ValueError("invalid recipe version")
    if tuple(map(int, version.split("."))) <= tuple(map(int, current.split("."))):
        return current, recipe

    base = f"https://github.com/gerardsoftware/{package}/releases/download/"
    updated = recipe.replace(f'  version "{current}"\n', f'  version "{version}"\n', 1)
    for pattern in PACKAGES[package][1]:
        name = pattern.format(version=version)
        latest_url = f"{base}{tag}/{name}"
        matches = [asset for asset in release.get("assets", []) if asset.get("name") == name]
        if len(matches) != 1:
            raise ValueError(f"expected exactly one release asset: {name}")
        asset, = matches
        digest = asset.get("digest") or ""
        if (asset.get("state") != "uploaded" or asset.get("browser_download_url") != latest_url
                or not re.fullmatch(r"sha256:[0-9a-f]{64}", digest)):
            raise ValueError(f"release asset has no verified checksum or URL: {name}")

        if package == "gcode":
            expected_url = base + "v#{version}/" + pattern.format(version="#{version}")
            if f'url "{expected_url}"' not in updated:
                raise ValueError("unexpected cask download URL")
            updated, count = re.subn(r'^  sha256 "[0-9a-f]{64}"$', f'  sha256 "{digest[7:]}"',
                                     updated, flags=re.MULTILINE)
        else:
            old_url = f"{base}v{current}/" + pattern.format(version=current)
            stanza = re.escape(f'url "{old_url}"') + r'(\n[ \t]+sha256 )"[0-9a-f]{64}"'
            updated, count = re.subn(stanza, lambda m: f'url "{latest_url}"{m[1]}"{digest[7:]}"', updated)
        if count != 1:
            raise ValueError(f"unexpected recipe stanza for {name}")
    return version, updated


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("package", choices=PACKAGES)
    parser.add_argument("--write", action="store_true", help="write the planned update to the recipe")
    args = parser.parse_args()
    path = ROOT / PACKAGES[args.package][0]
    recipe = path.read_text()
    release = json.loads(subprocess.check_output(
        ["gh", "api", f"repos/gerardsoftware/{args.package}/releases/latest"]
    ))
    version, updated = plan(args.package, recipe, release)
    changed = updated != recipe
    print(f"{args.package}: {'update to' if changed else 'already at'} {version}")
    if changed and args.write:
        path.write_text(updated)
    if output := os.environ.get("GITHUB_OUTPUT"):
        with open(output, "a") as result:
            print(f"changed={str(changed).lower()}\nversion={version}", file=result)


if __name__ == "__main__":
    main()

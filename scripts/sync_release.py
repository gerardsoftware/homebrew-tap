"""Update registered Homebrew recipes from verified stable GitHub releases."""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
OWNER = "gerardsoftware"
VERSION = re.compile(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)")
PACKAGE = re.compile(r"[a-z0-9][a-z0-9._-]*")
FILENAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")
DIGEST = re.compile(r"sha256:[0-9a-f]{64}")
PLATFORMS = {"any", "macos", "macos-arm64", "macos-x64", "linux-arm64", "linux-x64"}


def version_tuple(version):
    if not isinstance(version, str) or not VERSION.fullmatch(version):
        raise ValueError("expected stable MAJOR.MINOR.PATCH")
    return tuple(map(int, version.split(".")))


def discover(root=ROOT):
    packages = {}
    for directory in ("Formula", "Casks"):
        for path in sorted((root / directory).glob("*.rb")):
            name = path.stem
            if not PACKAGE.fullmatch(name) or name in packages or path.is_symlink():
                raise ValueError(f"invalid or duplicate recipe: {path}")
            packages[name] = path.relative_to(root).as_posix()
    return packages


def source_repo(recipe):
    match, = re.findall(r'^  homepage "https://github\.com/(gerardsoftware/[a-z0-9][a-z0-9._-]*)"$',
                        recipe, re.MULTILINE)
    return match


def request_for(payload, packages):
    if not isinstance(payload, dict):
        raise ValueError("invalid dispatch payload")
    name = payload.get("package")
    if not isinstance(name, str) or name not in packages:
        raise ValueError("unknown Homebrew package")
    if set(payload) == {"package"}:  # Compatibility with the original notifier.
        return name, None
    if set(payload) != {"schema", "package", "repository", "version", "assets"} or payload["schema"] != 2:
        raise ValueError("invalid v2 dispatch payload")
    version_tuple(payload["version"])
    assets = payload["assets"]
    if (not isinstance(assets, dict) or not assets or not set(assets) <= PLATFORMS
            or any(not isinstance(name, str) or not FILENAME.fullmatch(name) for name in assets.values())
            or len(set(assets.values())) != len(assets)):
        raise ValueError("invalid platform-to-asset mapping")
    return name, payload


def slots(recipe, repository, current):
    """Recognize the URL/checksum stanzas; never rewrite arbitrary Ruby."""
    base = f"https://github.com/{repository}/releases/download/"
    cask = recipe.startswith('cask "')
    lines = recipe.splitlines(keepends=True)
    result = {}
    scopes = []
    cask_checksum = [i for i, line in enumerate(lines) if re.fullmatch(r'  sha256 "[0-9a-f]{64}"\n?', line)]
    for i, line in enumerate(lines):
        if not line.strip():
            continue
        indent = len(line) - len(line.lstrip())
        while scopes and scopes[-1][0] >= indent:
            scopes.pop()
        block = re.fullmatch(r'\s*(on_macos|on_linux|on_arm|on_intel) do\n?', line)
        if block:
            scopes.append((indent, block[1]))
        match = re.fullmatch(r'(\s*)url "([^"]+)"\n?', line)
        if not match:
            continue
        url = match[2]
        tag = "v#{version}" if cask else f"v{current}"
        prefix = f"{base}{tag}/"
        if not url.startswith(prefix):
            raise ValueError("recipe URL is not a versioned release from its registered repository")
        filename = url[len(prefix):]
        actual_filename = filename.replace("#{version}", current)
        if not FILENAME.fullmatch(actual_filename):
            raise ValueError("unsupported recipe asset filename")
        if cask:
            if len(cask_checksum) != 1 or indent != 2:
                raise ValueError("unsupported cask checksum layout")
            arch = re.findall(r'^  depends_on arch: :(arm64|x86_64)$', recipe, re.MULTILINE)
            if len(arch) > 1:
                raise ValueError("ambiguous cask architecture")
            platform = {"arm64": "macos-arm64", "x86_64": "macos-x64"}.get(arch[0], "macos") if arch else "macos"
            checksum_line = cask_checksum[0]
        else:
            ancestors = [scope for _, scope in scopes]
            os_names = [x[3:] for x in ancestors if x in ("on_macos", "on_linux")]
            arches = [{"on_arm": "arm64", "on_intel": "x64"}[x] for x in ancestors if x in ("on_arm", "on_intel")]
            if not ancestors and indent == 2:
                platform = "any"
            elif len(os_names) == len(arches) == 1 and indent == 6:
                platform = f"{os_names[0]}-{arches[0]}"
            else:
                raise ValueError("unsupported formula platform layout")
            checksum_line = i + 1
            if checksum_line >= len(lines) or not re.fullmatch(
                    r' ' * indent + r'sha256 "[0-9a-f]{64}"\n?', lines[checksum_line]):
                raise ValueError("URL must have an adjacent checksum")
        if platform in result:
            raise ValueError(f"duplicate platform: {platform}")
        result[platform] = (i, checksum_line, filename)
    if not result:
        raise ValueError("no supported asset URLs")
    return cask, lines, result


def plan(package, recipe, release, request=None):
    repository = source_repo(recipe)
    current, = re.findall(r'^  version "([0-9.]+)"$', recipe, re.MULTILINE)
    current_tuple = version_tuple(current)
    if release.get("draft") is not False or release.get("prerelease") is not False:
        raise ValueError("not a published stable release")
    tag = release.get("tag_name", "")
    if not isinstance(tag, str) or not tag.startswith("v"):
        raise ValueError("expected stable release tag")
    version = tag[1:]
    latest = version_tuple(version)
    cask, lines, targets = slots(recipe, repository, current)
    if request is not None:
        if request["repository"] != repository or request["package"] != package:
            raise ValueError("dispatch does not match the registered recipe")
        if set(request["assets"]) != set(targets):
            raise ValueError("asset mapping must match the recipe's platforms")
        requested = version_tuple(request["version"])
        if requested < latest:
            return current, recipe  # Out-of-order event; scheduled reconciliation finds latest.
        if requested != latest:
            raise ValueError("announced version is not the latest stable release")
    if latest <= current_tuple:
        return current, recipe
    for platform, (url_line, digest_line, old_filename) in targets.items():
        # Scheduled recovery derives names from the installed recipe, not a second package registry.
        name = request["assets"][platform] if request else (
            old_filename.replace("#{version}", version) if cask else old_filename.replace(current, version)
        )
        if not FILENAME.fullmatch(name):
            raise ValueError("invalid filename")
        url = f"https://github.com/{repository}/releases/download/{tag}/{name}"
        matches = [asset for asset in release.get("assets", []) if asset.get("name") == name]
        if len(matches) != 1:
            raise ValueError(f"expected exactly one release asset: {name}")
        asset, = matches
        digest = asset.get("digest") or ""
        if (asset.get("state") != "uploaded" or asset.get("browser_download_url") != url
                or not DIGEST.fullmatch(digest)):
            raise ValueError(f"release asset has no verified checksum or URL: {name}")
        recipe_url = (f"https://github.com/{repository}/releases/download/v#{{version}}/"
                      + name.replace(version, "#{version}")) if cask else url
        lines[url_line] = re.sub(r'url "[^"]+"', lambda _: f'url "{recipe_url}"', lines[url_line])
        lines[digest_line] = re.sub(r'sha256 "[0-9a-f]{64}"', f'sha256 "{digest[7:]}"', lines[digest_line])
    updated = "".join(lines).replace(f'  version "{current}"\n', f'  version "{version}"\n', 1)
    if updated == recipe or f'  version "{version}"\n' not in updated:
        raise ValueError("failed to update version")
    return version, updated


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("package", nargs="?")
    parser.add_argument("--matrix", action="store_true")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    packages = discover()
    payload = json.loads(os.environ.get("RELEASE_REQUEST", "null"))
    request = None
    if payload is not None:
        package, request = request_for(payload, packages)
    else:
        package = args.package
    if args.matrix:
        names = [package] if package else sorted(packages)
        print(json.dumps({"include": [{"package": name, "path": packages[name]} for name in names]}))
        return
    if not package or package not in packages or args.package not in (None, package):
        raise ValueError("unknown or mismatched package")
    path = ROOT / packages[package]
    recipe = path.read_text()
    repository = source_repo(recipe)
    if request is not None and request["repository"] != repository:
        raise ValueError("dispatch repository does not match recipe")
    release = json.loads(subprocess.check_output(["gh", "api", f"repos/{repository}/releases/latest"]))
    version, updated = plan(package, recipe, release, request)
    changed = updated != recipe
    print(f"{package}: {'update to' if changed else 'already at'} {version}")
    if changed and args.write:
        path.write_text(updated)
    if output := os.environ.get("GITHUB_OUTPUT"):
        with open(output, "a") as result:
            print(f"changed={str(changed).lower()}\nversion={version}", file=result)


if __name__ == "__main__":
    main()

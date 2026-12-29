# Gerard Software Homebrew Tap

Homebrew packages for [Gerard Software](https://github.com/gerardsoftware). Desktop apps use casks; command-line tools use formulae.

## Packages

### agentsrc

Sync agent skills and MCP servers across coding tools. Available on macOS and Linux, on ARM64 and x86-64.

```sh
brew install gerardsoftware/tap/agentsrc
arc --version
```

### G Code

A desktop workspace for coding agents, available on Apple Silicon Macs.

```sh
brew install --cask gerardsoftware/tap/gcode
```

The current [G Code](https://github.com/gerardsoftware/gcode) macOS build is unsigned; macOS may block it on first launch. The G Code project lists other installers and the standalone CLI.

## Maintenance

Keep formulae in `Formula/` and casks in `Casks/`. Pin each official stable release asset and its SHA-256. For a version bump, verify the download, then test installation on the supported platforms. `brew livecheck` can check for new versions; it does not edit the tap.

The [update workflow](.github/workflows/sync-releases.yml) discovers existing recipes, verifies the latest stable release assets and GitHub SHA-256 digests, checks recipe syntax, and commits only the verified recipe update directly to the default branch. It never force-pushes or downgrades. Use **Run workflow** with dry run enabled to check without changing the tap.

Release workflows call the [shared notifier](https://github.com/gerardsoftware/actions) after uploading all assets, supplying package name, release version, and an exact platform-to-asset filename map. The source repository must match the registered recipe's GitHub homepage. The initial recipe must be reviewed and added manually; the notifier cannot create recipes or edit install logic. Supported layouts are a single macOS cask, a formula with one universal binary, or formula stanzas under macOS/Linux and ARM/Intel blocks.

Every six hours, the tap checks the latest stable release independently of notifications. It derives filenames from each recipe's existing versioned URLs; an asset naming change needs a successful explicit notification (or a reviewed recipe update). Legacy package-only notifications remain supported during migration.

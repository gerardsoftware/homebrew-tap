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

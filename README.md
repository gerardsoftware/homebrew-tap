# Gerard Software Homebrew Tap

Install [G Code](https://github.com/gerardsoftware/gcode) on an Apple Silicon Mac:

```sh
brew install --cask gerardsoftware/tap/gcode
```

This installs the desktop app from the official release. The current macOS build is unsigned; macOS may block it on first launch. See the [G Code install instructions](https://github.com/gerardsoftware/gcode#install) for other platforms and the standalone CLI.

## Maintenance

For a new stable G Code release, update the version and SHA-256 in `Casks/gcode.rb` using the published Apple Silicon DMG. On an Apple Silicon Mac, run `brew fetch --cask gerardsoftware/tap/gcode` to check the asset and checksum, then test installation and first launch.

`brew livecheck --cask gerardsoftware/tap/gcode` checks the release feed; it does not edit the cask.
